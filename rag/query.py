"""
RAG query pipeline: question → embed → search → context assembly → LLM → response

Now supports multi-source search (Tavily, Indian Kanoon, Wikipedia, Brave)
alongside the existing local vector store.
"""
import re
from openai import OpenAI

from rag.config import GROQ_API_KEY, GROQ_BASE_URL, LLM_MODEL, TOP_K
from rag.embeddings import embed_query
from rag.vector_store import query as vector_query
from rag.prompts import (
    LAWYER_SYSTEM_PROMPT,
    CITIZEN_SYSTEM_PROMPT,
    QUERY_TEMPLATE,
    QUERY_TEMPLATE_LOCAL_ONLY,
)
from rag.web_search import aggregate_sources, build_external_context


def _build_context(results: dict) -> str:
    """Format retrieved chunks into a context string for the LLM."""
    context_parts = []

    if not results["documents"] or not results["documents"][0]:
        return "No relevant documents found in the database."

    for i, (doc, meta, dist) in enumerate(
        zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        )
    ):
        source = meta.get("source", "unknown")
        page = meta.get("page", "?")
        similarity = round(1 - dist, 3)  # cosine distance → similarity
        context_parts.append(
            f"[Local-{i+1}] Source: {source}, Page: {page}, Relevance: {similarity}\n{doc}"
        )

    return "\n\n---\n\n".join(context_parts)


def _get_sources(results: dict) -> list[dict]:
    """Extract source references from results."""
    sources = []
    if not results["documents"] or not results["documents"][0]:
        return sources

    for meta, dist in zip(results["metadatas"][0], results["distances"][0]):
        sources.append({
            "source": meta.get("source", "unknown"),
            "page": meta.get("page", "?"),
            "relevance": round(1 - dist, 3),
        })
    return sources


def _parse_citations_from_answer(answer: str) -> tuple[str, list[dict]]:
    """
    Parse the CITATIONS: block from the LLM answer.
    Returns (clean_answer, citations_list).
    """
    citations = []

    # Try to find CITATIONS: block at the end
    citations_match = re.search(
        r"(?:^|\n)\s*CITATIONS?\s*:\s*\n(.*)",
        answer,
        re.IGNORECASE | re.DOTALL,
    )

    if citations_match:
        citations_text = citations_match.group(1).strip()
        # Remove the CITATIONS block from the answer
        clean_answer = answer[: citations_match.start()].strip()

        # Parse individual citations: [1] Source name
        for line in citations_text.split("\n"):
            line = line.strip()
            if not line:
                continue
            cite_match = re.match(r"\[(\d+)\]\s*(.*)", line)
            if cite_match:
                num = int(cite_match.group(1))
                label = cite_match.group(2).strip()
                citations.append({
                    "number": num,
                    "label": label,
                })
    else:
        clean_answer = answer

    return clean_answer, citations


def rag_query(question: str, mode: str = "lawyer", web_search: bool = True) -> dict:
    """
    Full RAG pipeline with optional multi-source web search.

    Args:
        question: User's legal question
        mode: "lawyer" for technical analysis, "citizen" for plain-language guidance
        web_search: If True, also search external sources (Tavily, Indian Kanoon, etc.)

    Returns:
        {
            answer: str,
            sources: list,
            web_references: list,
            similar_cases: list,
            legal_concepts: list,
            citations: list,
            mode: str,
            model: str,
        }
    """
    # 1. Embed the question
    query_embedding = embed_query(question)

    # 2. Retrieve relevant chunks from local vector store
    results = vector_query(query_embedding, top_k=TOP_K)

    # 3. Build local context
    context = _build_context(results)

    # 4. Optionally search external sources
    external_results = {"web_references": [], "similar_cases": [], "legal_concepts": [], "all_external": []}
    external_context_str = ""

    if web_search:
        external_results = aggregate_sources(question)
        external_context_str = build_external_context(external_results)

    # 5. Select system prompt
    system_prompt = LAWYER_SYSTEM_PROMPT if mode == "lawyer" else CITIZEN_SYSTEM_PROMPT

    # 6. Assemble the user message
    if external_context_str:
        user_message = QUERY_TEMPLATE.format(
            context=context,
            external_context=f"Additional context from external sources:\n---\n{external_context_str}\n---",
            question=question,
        )
    else:
        user_message = QUERY_TEMPLATE_LOCAL_ONLY.format(
            context=context,
            question=question,
        )

    # 7. Call LLM
    client = OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        temperature=0.3,
        max_tokens=2500,
    )

    raw_answer = response.choices[0].message.content

    # 8. Parse citations from the answer
    clean_answer, parsed_citations = _parse_citations_from_answer(raw_answer)

    # 9. Return structured result
    return {
        "answer": clean_answer,
        "sources": _get_sources(results),
        "web_references": external_results.get("web_references", []),
        "similar_cases": external_results.get("similar_cases", []),
        "legal_concepts": external_results.get("legal_concepts", []),
        "citations": parsed_citations,
        "mode": mode,
        "model": LLM_MODEL,
    }
