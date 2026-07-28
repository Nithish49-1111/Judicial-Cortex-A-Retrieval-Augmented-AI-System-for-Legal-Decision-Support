"""
CLI interface for the Lawyr RAG system.

Usage:
    python -m rag.main                  # Interactive query mode (lawyer)
    python -m rag.main --mode citizen   # Citizen guidance mode
    python -m rag.main --ingest         # Ingest documents first
"""
import argparse
import sys

from rag.vector_store import get_collection_count


def run_ingest():
    """Run the ingestion pipeline."""
    from rag.ingest import ingest_all
    print("=" * 60)
    print("  LAWYR — Document Ingestion")
    print("=" * 60)
    ingest_all()


def run_query(mode: str):
    """Interactive query loop."""
    from rag.query import rag_query

    count = get_collection_count()
    print("=" * 60)
    print(f"  LAWYR — Legal AI Assistant ({mode.upper()} mode)")
    print(f"  {count} document chunks in database")
    print("=" * 60)

    if count == 0:
        print("\n⚠️  No documents in the database!")
        print("   Run: python -m rag.main --ingest")
        print("   (Place PDFs in data/documents/ first)\n")
        return

    print("\nType your legal question (or 'quit' to exit):\n")

    while True:
        try:
            question = input(f"[{mode}] > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not question:
            continue
        if question.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        print("\n🔍 Searching legal database...\n")

        try:
            result = rag_query(question, mode=mode)

            # Print answer
            print("─" * 60)
            print("📋 RESPONSE:")
            print("─" * 60)
            print(result["answer"])

            # Print sources
            if result["sources"]:
                print("\n─" * 60)
                print("📄 SOURCES:")
                print("─" * 60)
                for i, src in enumerate(result["sources"], 1):
                    print(f"  {i}. {src['source']} (page {src['page']}, relevance: {src['relevance']})")

            print(f"\n  Model: {result['model']} | Mode: {result['mode']}")
            print()

        except Exception as e:
            print(f"\n❌ Error: {e}\n")


def main():
    parser = argparse.ArgumentParser(description="Lawyr RAG System")
    parser.add_argument("--ingest", action="store_true", help="Ingest documents into vector store")
    parser.add_argument("--mode", choices=["lawyer", "citizen"], default="lawyer", help="Query mode")
    parser.add_argument("--query", type=str, help="Single query (non-interactive)")

    args = parser.parse_args()

    if args.ingest:
        run_ingest()
        return

    if args.query:
        from rag.query import rag_query
        result = rag_query(args.query, mode=args.mode)
        print(result["answer"])
        return

    run_query(args.mode)


if __name__ == "__main__":
    main()
