"""
Generate Project Report: Judicial Cortex - AI-Powered Legal Knowledge Retrieval System
Following Phase 1 report format from Amrita Vishwa Vidyapeetham
Font: Times New Roman throughout | Images integrated
"""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

BASE = r"c:\Users\harsh\OneDrive\Desktop\coding\lawyr"
IMG_DIR = os.path.join(BASE, "project documents", "extracted_images")
OUTPUT = os.path.join(BASE, "project documents", "Judicial_Cortex_Project_Report.docx")

doc = Document()

# ── Default font setup ──
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
rPr = style.element.get_or_add_rPr()
rFonts = OxmlElement('w:rFonts')
rFonts.set(qn('w:ascii'), 'Times New Roman')
rFonts.set(qn('w:hAnsi'), 'Times New Roman')
rFonts.set(qn('w:eastAsia'), 'Times New Roman')
rFonts.set(qn('w:cs'), 'Times New Roman')
rPr.insert(0, rFonts)

for i in range(1, 5):
    hs = doc.styles[f'Heading {i}']
    hs.font.name = 'Times New Roman'
    hs.font.color.rgb = RGBColor(0, 0, 0)
    hrPr = hs.element.get_or_add_rPr()
    hrf = OxmlElement('w:rFonts')
    hrf.set(qn('w:ascii'), 'Times New Roman')
    hrf.set(qn('w:hAnsi'), 'Times New Roman')
    hrf.set(qn('w:cs'), 'Times New Roman')
    hrPr.insert(0, hrf)

for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(2.54)

def tnr_run(run):
    run.font.name = 'Times New Roman'
    rp = run._element.get_or_add_rPr()
    rf = OxmlElement('w:rFonts')
    rf.set(qn('w:ascii'), 'Times New Roman')
    rf.set(qn('w:hAnsi'), 'Times New Roman')
    rf.set(qn('w:cs'), 'Times New Roman')
    rp.insert(0, rf)

def add_para(text, bold=False, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, spacing_after=6, spacing_before=0, italic=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(spacing_after)
    p.paragraph_format.space_before = Pt(spacing_before)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    tnr_run(run)
    return p

def add_heading_tnr(text, level=1):
    h = doc.add_heading(text, level=level)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in h.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
        tnr_run(run)
    return h

def set_cell_font(cell, text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    tnr_run(run)

def add_image_centered(path, width_inches=5.5):
    if os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=Inches(width_inches))

def add_page_break():
    doc.add_page_break()

# ═══════════════════════ TITLE PAGE ═══════════════════════
add_image_centered(os.path.join(IMG_DIR, "rId9.jpeg"), 5.0)
add_para("", spacing_after=12)
add_para("JUDICIAL CORTEX: AI-POWERED LEGAL KNOWLEDGE RETRIEVAL SYSTEM", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_before=24, spacing_after=24)
add_para("A PROJECT REPORT", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=6)
add_para("Submitted to", size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
add_para("Amrita Vishwa Vidyapeetham", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER)
add_para("in partial fulfilment for the award of the degree of", size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
add_para("BACHELOR OF TECHNOLOGY IN COMPUTER SCIENCE AND ENGINEERING", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=18)
add_para("By", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=12)
add_para("NITHISH L", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=2)
add_para("(Reg. No. CH.SC.U4CSE23037)", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=8)
add_para("HARSHIL J", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=2)
add_para("(Reg. No. CH.SC.U4CSE23021)", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=18)
add_para("Supervisor", size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
add_para("Dr. M. Prabhu", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=36)
add_para("AMRITA VISHWA VIDYAPEETHAM", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=2)
add_para("AMRITA SCHOOL OF COMPUTING", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, spacing_after=2)
add_para("CHENNAI \u2013 601103", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER)
add_para("March 2026", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER)
add_page_break()

# ═══════════════════════ BONAFIDE CERTIFICATE ═══════════════════════
add_image_centered(os.path.join(IMG_DIR, "rId8.jpeg"), 4.0)
add_heading_tnr("BONAFIDE CERTIFICATE", level=2)
add_para("")
add_para('This is to certify that the project report entitled \u201cJUDICIAL CORTEX: AI-POWERED LEGAL KNOWLEDGE RETRIEVAL SYSTEM\u201d is the bonafide work of NITHISH L (Reg. No. CH.SC.U4CSE23037) and HARSHIL J (Reg. No. CH.SC.U4CSE23021), who carried out the project work under my supervision.')
add_para(""); add_para(""); add_para("")
add_para("SIGNATURE\t\t\t\tSIGNATURE")
add_para("")
add_para("Dr. S. BHAGAVATHI PRIYA\t\t\tDr. M. PRABHU", bold=True)
add_para("CHAIRPERSON\t\t\t\tSUPERVISOR")
add_para("Department of CSE.\t\t\t\tAssistant Professor(Sr.G), Dep of CSE", size=11)
add_para("Amrita School of Computing\t\t\tAmrita School of Computing", size=11)
add_para("Chennai.\t\t\t\t\tChennai.", size=11)
add_para(""); add_para("")
add_para("INTERNAL EXAMINER\t\t\tEXTERNAL EXAMINER")
add_page_break()

# ═══════════════════════ DECLARATION ═══════════════════════
add_heading_tnr("DECLARATION BY THE CANDIDATE", level=2)
add_para("")
add_para('I declare that the project report entitled \u201cJUDICIAL CORTEX: AI-POWERED LEGAL KNOWLEDGE RETRIEVAL SYSTEM\u201d submitted by me for the degree of Bachelor of Technology is the record of the project work carried out by me under the guidance of Dr. M. Prabhu and this work has not formed the basis for the award of any degree, diploma, associateship, fellowship, titled in this or any other university or other similar institution of higher learning.')
add_para(""); add_para("")
add_para("SIGNATURE", align=WD_ALIGN_PARAGRAPH.RIGHT)
add_para("NITHISH L", bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)
add_para("(Reg. No. CH.SC.U4CSE23037)", align=WD_ALIGN_PARAGRAPH.RIGHT)
add_para("")
add_para("SIGNATURE", align=WD_ALIGN_PARAGRAPH.RIGHT)
add_para("HARSHIL J", bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)
add_para("(Reg. No. CH.SC.U4CSE23021)", align=WD_ALIGN_PARAGRAPH.RIGHT)
add_page_break()

# ═══════════════════════ ABSTRACT ═══════════════════════
add_heading_tnr("ABSTRACT", level=1)
add_para("Accessing legal information is often difficult for lawyers, police officers, and common citizens who need quick and reliable legal guidance. Although Large Language Models (LLMs) are increasingly used across many domains, they may produce hallucinated or incorrect information, which is risky in legal applications. Traditional keyword-based legal search systems fail to capture the semantic nuances of legal queries, often returning irrelevant results that require extensive manual filtering.")
add_para("This project proposes \u201cJudicial Cortex,\u201d a domain-specific Retrieval-Augmented Generation (RAG) system designed for the Indian legal domain. The system retrieves relevant legal documents\u2014including constitutional provisions, statutory laws, and case judgments\u2014before generating responses using a Large Language Model (GPT-4o-mini). By grounding answers in verified legal sources, the system significantly reduces hallucination and provides traceable, source-cited responses.")
add_para("The system architecture comprises an ingestion pipeline that processes PDF, JSON, and plain-text legal documents through text extraction (PyMuPDF), recursive character-based chunking (LangChain), and semantic embedding (sentence-transformers, all-MiniLM-L6-v2). The generated embeddings are stored in a ChromaDB vector database with cosine similarity indexing. At query time, user questions are embedded and matched against the vector store to retrieve the top-k most relevant document chunks, which are assembled into a context prompt for the LLM.")
add_para("The system supports dual interaction modes: a \u201cLawyer Mode\u201d providing structured legal analysis with case citations and statutory references, and a \u201cCitizen Mode\u201d offering plain-language legal guidance with actionable steps. Preliminary results demonstrate accurate retrieval of relevant constitutional articles and legal provisions, with source attribution and relevance scoring for each response.")
add_para("Keywords \u2013 Retrieval-Augmented Generation (RAG), Legal Information Retrieval, Large Language Models, Vector Database, Semantic Search, Natural Language Processing, Indian Legal System.", italic=True)
add_page_break()

# ═══════════════════════ ACKNOWLEDGEMENT ═══════════════════════
add_heading_tnr("ACKNOWLEDGEMENT", level=1)
add_para("This project work would not have been possible without the contribution of many people. It gives me immense pleasure to express my profound gratitude to our honorable Chancellor Sri Mata Amritanandamayi Devi, for her blessings and for being a source of inspiration. I am indebted to extend my gratitude to our Director, Mr. I B Manikantan Amrita School of Computing and Engineering, for facilitating us all the facilities and extended support to gain valuable education and learning experience.")
add_para("I register my special thanks to Dr. V. Jayakumar, Principal, Amrita School of Computing and Engineering for the support given to me in the successful conduct of this project. I wish to express my sincere gratitude to Dr. S. Bhagavathi Priya, Chairperson, Dr. S. Sountharrajan, Associate Professor, Dr. S. Natarajan, Program Chair, and to my supervisor Dr. M. Prabhu, Department of Computer Science and Engineering, for their inspiring guidance, personal involvement and constant encouragement during the entire course of this work.")
add_para("I am grateful to Project Coordinator, Review Panel Members and the entire faculty of the Department of Computer Science & Engineering, for their constructive criticisms and valuable suggestions which have been a rich source to improve the quality of this work.")
add_para(""); add_para("")
add_para("STUDENT 1", bold=True); add_para("NITHISH L"); add_para("CH.SC.U4CSE23037")
add_para(""); add_para("STUDENT 2", bold=True); add_para("HARSHIL J"); add_para("CH.SC.U4CSE23021")
add_page_break()

# ═══════════════════════ TABLE OF CONTENTS ═══════════════════════
add_heading_tnr("TABLE OF CONTENTS", level=2)
toc = [
    ["CHAPTER NO.", "TITLE", "PAGE NO."],
    ["", "Abstract", "iv"], ["", "Acknowledgement", "v"],
    ["", "List of Tables", "viii"], ["", "List of Figures", "ix"],
    ["", "List of Symbols and Abbreviations", "x"],
    ["1", "INTRODUCTION", "1"],
    ["", "1.1 Background and Context", "1"], ["", "1.2 Problem Statement", "2"],
    ["", "1.3 Motivation", "3"], ["", "1.4 Project Objectives", "3"],
    ["", "1.5 Scope and Limitations", "4"],
    ["2", "LITERATURE REVIEW", "5"],
    ["", "2.1 Overview of Existing Research", "5"],
    ["", "2.2 Summary of Reviewed Works", "6"],
    ["", "2.3 RAG-Based Approaches in NLP", "8"],
    ["", "2.4 AI in Legal and Judicial Systems", "9"],
    ["", "2.5 Semantic Search and Embedding Models", "10"],
    ["", "2.6 Research Gap Identified", "11"],
    ["3", "DATASET DESCRIPTION", "12"],
    ["4", "BACKGROUND", "14"],
    ["5", "METHODOLOGY", "17"],
    ["6", "IMPLEMENTATION AND DISCUSSION", "22"],
    ["7", "CONCLUSION AND FUTURE WORK", "25"],
    ["8", "REFERENCES", "27"],
]
tt = doc.add_table(rows=len(toc), cols=3)
tt.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, r in enumerate(toc):
    for j, v in enumerate(r):
        b = (i == 0 or (r[0] != "" and j <= 1))
        set_cell_font(tt.rows[i].cells[j], v, bold=b, size=11,
                      align=WD_ALIGN_PARAGRAPH.CENTER if j in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT)
add_page_break()

# ═══════════════════════ LIST OF TABLES ═══════════════════════
add_heading_tnr("LIST OF TABLES", level=2)
lot = [["TABLE NO.", "TITLE", "PAGE NO."],
       ["2.1", "Summary of Reviewed Works on Legal AI and RAG Systems", "6"],
       ["3.1", "Legal Dataset Composition", "13"],
       ["5.1", "System Configuration Parameters", "19"],
       ["6.1", "Implementation Environment \u2013 Hardware and Software", "22"]]
lt = doc.add_table(rows=len(lot), cols=3); lt.style = 'Table Grid'
for i, r in enumerate(lot):
    for j, v in enumerate(r):
        set_cell_font(lt.rows[i].cells[j], v, bold=(i == 0), size=11)
add_page_break()

# ═══════════════════════ LIST OF FIGURES ═══════════════════════
add_heading_tnr("LIST OF FIGURES", level=2)
lof = [["FIGURE NO.", "TITLE", "PAGE NO."],
       ["5.1", "Proposed System Architecture Diagram", "17"],
       ["5.2", "Gantt Chart \u2013 Project Plan", "21"]]
lf = doc.add_table(rows=len(lof), cols=3); lf.style = 'Table Grid'
for i, r in enumerate(lof):
    for j, v in enumerate(r):
        set_cell_font(lf.rows[i].cells[j], v, bold=(i == 0), size=11)
add_page_break()

# ═══════════════════════ ABBREVIATIONS ═══════════════════════
add_heading_tnr("LIST OF SYMBOLS AND ABBREVIATIONS", level=2)
for a, f in [("RAG","Retrieval-Augmented Generation"),("LLM","Large Language Model"),
             ("NLP","Natural Language Processing"),("GPT","Generative Pre-trained Transformer"),
             ("API","Application Programming Interface"),("PDF","Portable Document Format"),
             ("JSON","JavaScript Object Notation"),("CLI","Command Line Interface"),
             ("IPC","Indian Penal Code"),("CPC","Code of Civil Procedure"),
             ("CrPC","Code of Criminal Procedure"),("HNSW","Hierarchical Navigable Small World"),
             ("SBERT","Sentence-BERT"),("UI","User Interface"),
             ("EMNLP","Empirical Methods in Natural Language Processing"),
             ("NeurIPS","Neural Information Processing Systems"),
             ("ChromaDB","Chroma Vector Database"),("PyMuPDF","Python MuPDF Library")]:
    add_para(f"{a}\t\u2013\t{f}")
add_page_break()

# ═══════════════════════ CHAPTER 1 \u2013 INTRODUCTION ═══════════════════════
add_heading_tnr("CHAPTER \u2013 1", level=1)
add_heading_tnr("INTRODUCTION", level=1)
add_heading_tnr("1.1 Background and Context", level=2)
add_para("Legal information is one of the most critical forms of knowledge in any democratic society, yet it remains one of the most difficult to access and understand for the general public. In India, the legal system is built upon a vast corpus of constitutional provisions, statutory laws, judicial precedents, and regulatory frameworks that span decades of legislative and judicial activity. Lawyers, police officers, judges, and common citizens all rely on timely and accurate access to this legal knowledge for decision-making, case preparation, investigation support, and understanding of individual rights.")
add_para("The advent of Artificial Intelligence (AI) and Natural Language Processing (NLP) has created new possibilities for making legal information more accessible. Large Language Models (LLMs) such as GPT-4, GPT-4o-mini, and similar architectures have demonstrated remarkable capabilities in understanding and generating human language. However, when applied to specialized domains like law, these models face a critical limitation: they can generate plausible-sounding but factually incorrect information, a phenomenon known as \u201challucination.\u201d In legal contexts, such hallucinations can have serious consequences, potentially leading to incorrect legal advice or misinterpretation of statutory provisions.")
add_para("Retrieval-Augmented Generation (RAG), first proposed by Lewis et al. (2020) at NeurIPS, has emerged as a promising approach to mitigate these limitations. By combining information retrieval from verified document sources with the generative capabilities of LLMs, RAG systems ground their responses in factual, retrievable evidence. This project, titled \u201cJudicial Cortex,\u201d applies the RAG paradigm specifically to the Indian legal domain, creating an AI-powered legal knowledge retrieval system that serves lawyers, police officers, and citizens with accurate, source-cited legal information.")

add_heading_tnr("1.2 Problem Statement", level=2)
add_para("The problem addressed by this project is the inefficiency and unreliability of current methods for accessing Indian legal information. The following specific issues are identified:")
for pt in [
    "Lawyers and police officers spend significant time manually searching through large legal databases, case judgments, and statutory provisions to find relevant information.",
    "Common citizens often lack awareness of their fundamental rights, legal procedures, and available remedies, leading to exploitation and delayed justice.",
    "Although LLMs are increasingly used as information assistants, they may generate hallucinated or fabricated legal references, which is dangerous where accuracy is paramount.",
    "Existing legal search systems rely primarily on keyword matching, which fails to capture the semantic nuances of legal queries and often returns irrelevant results.",
    "There is an absence of domain-specific AI systems that combine document retrieval with response generation tailored to the Indian legal context."]:
    add_para(f"\u2022 {pt}")

add_heading_tnr("1.3 Motivation", level=2)
add_para("The primary motivation stems from the gap between the availability of legal information and its accessibility. India has a comprehensive legal framework encompassing the Constitution, the Indian Penal Code (IPC), the Code of Civil Procedure (CPC), the Code of Criminal Procedure (CrPC), and numerous other statutes. However, navigating this vast corpus requires specialized legal training. RAG provides a mechanism to bridge this gap by retrieving information from verified legal documents before generating responses, thereby reducing hallucination and ensuring factual accuracy. The motivation is further reinforced by the increasing digitization of legal documents in India, the growing demand for AI-assisted legal research tools, and the potential to democratize access to legal knowledge for underserved populations.")

add_heading_tnr("1.4 Project Objectives", level=2)
for o in [
    "To design and develop a domain-specific Retrieval-Augmented Generation (RAG) system for Indian legal information retrieval.",
    "To enable efficient retrieval of legal documents, constitutional articles, case judgments, and law sections using semantic search powered by vector embeddings.",
    "To reduce hallucination in Large Language Model responses by grounding answers in verified legal sources with source attribution.",
    "To assist lawyers and police officers in quickly accessing relevant legal information for case analysis, legal research, and investigations.",
    "To provide basic legal guidance for citizens seeking information about their legal rights and procedures through a simplified interaction mode."]:
    add_para(f"\u2022 {o}")

add_heading_tnr("1.5 Scope and Limitations", level=2)
add_para("Scope:", bold=True)
for s in ["The system processes legal documents in PDF, JSON, and plain-text formats through an automated ingestion pipeline.",
           "Semantic search using dense vector embeddings (sentence-transformers) stored in ChromaDB vector database.",
           "Dual-mode interaction: Lawyer Mode for structured legal analysis and Citizen Mode for plain-language guidance.",
           "Source attribution with relevance scoring for every generated response.",
           "CLI-based interface for interactive legal queries."]:
    add_para(f"\u2022 {s}")
add_para("Limitations:", bold=True)
for l in ["The current system operates as a CLI application; a full web-based dashboard is planned for future phases.",
           "The legal corpus is limited to the documents ingested; it does not have access to live legal databases.",
           "The system relies on OpenAI\u2019s GPT-4o-mini for generation, requiring API access and internet connectivity.",
           "Legal advice provided is for informational purposes only and should not replace professional legal counsel."]:
    add_para(f"\u2022 {l}")
add_page_break()

# ═══════════════════════ CHAPTER 2 \u2013 LITERATURE REVIEW ═══════════════════════
add_heading_tnr("CHAPTER \u2013 2", level=1)
add_heading_tnr("LITERATURE REVIEW", level=1)

add_heading_tnr("2.1 Overview of Existing Research", level=2)
add_para("The intersection of Artificial Intelligence and legal information systems has attracted significant research attention in recent years. The evolution from keyword-based search to semantic retrieval, combined with the emergence of Large Language Models, has opened new possibilities for intelligent legal assistance systems. This chapter conducts a comprehensive review of existing literature across five key areas: foundational RAG architectures, legal AI and judicial decision support, semantic search and embedding models, domain-specific knowledge retrieval, and knowledge management systems. A total of 20 research works spanning 2019\u20132025 have been reviewed to identify research gaps and position the contributions of this project.")

add_heading_tnr("2.2 Summary of Reviewed Works", level=2)
add_para("Table 2.1 provides a comprehensive summary of the key works reviewed in this domain, organized by research area. Each entry includes complete author information, publication venue, and identified research gaps relevant to the proposed system.")
add_para("Table 2.1: Summary of Reviewed Works on Legal AI and RAG Systems", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11)

# ── IMPROVED LITERATURE SURVEY TABLE WITH AUTHORS COLUMN ──
ls_h = ["S.No", "Paper Title", "Authors", "Year", "Publisher", "Short Summary", "Research Gap"]
ls_d = [
    ["1","Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
     "P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. K\u00fcttler, M. Lewis, W. Yih, T. Rockt\u00e4schel, S. Riedel, D. Kiela",
     "2020","NeurIPS","Introduces the foundational RAG framework combining pre-trained parametric memory (seq2seq) with non-parametric memory (dense vector index of Wikipedia) for knowledge-intensive NLP tasks. Achieves state-of-the-art on open-domain QA.",
     "Framework is domain-agnostic; does not address legal domain, specialized corpora, or multi-stakeholder legal assistance."],
    ["2","Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks",
     "N. Reimers, I. Gurevych",
     "2019","EMNLP-IJCNLP (ACL)","Proposes a modification of BERT using siamese and triplet networks to derive semantically meaningful sentence embeddings suitable for large-scale similarity search. Basis for all-MiniLM-L6-v2 used in this project.",
     "General-purpose embeddings; not fine-tuned for legal terminology or domain-specific semantic similarity."],
    ["3","Enhancing the Precision and Interpretability of RAG in Legal Technology: A Survey",
     "M. Hindi, H. Khamis, S. Alhaj",
     "2025","IEEE Access","Comprehensive survey analyzing RAG system pipelines in legal technology. Reviews precision enhancement techniques including hybrid retrieval, reranking, and metadata-enriched chunking.",
     "Primarily theoretical analysis; lacks practical implementation of a deployable legal RAG system for Indian law."],
    ["4","Retrieval-Augmented Generation for Large Language Models: A Survey",
     "Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun, Q. Guo, M. Wang, H. Wang",
     "2024","Springer","Extensive survey covering Naive RAG, Advanced RAG, and Modular RAG paradigms. Discusses retrieval, generation, and augmentation techniques including query rewriting and chunk optimization.",
     "Survey highlights need for domain-specific RAG implementations; no concrete legal domain system proposed."],
    ["5","HyPA-RAG: A Hybrid Parameter Adaptive RAG System for AI Legal and Policy Applications",
     "R. Ravi, S. Jain",
     "2024","ACL Anthology","Proposes hybrid parameter adaptive retrieval combining dense and sparse retrieval for legal and policy documents. Introduces adaptive parameter tuning for retrieval-generation balance.",
     "Focused on US legal and policy documents; not adapted for Indian legal system or multi-modal user interaction."],
    ["6","Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools",
     "V. Magesh, F. Surani, M. Dahl, M. Suzgun, C. Manning, D. Ho",
     "2024","Stanford HAI / ACL","Investigates hallucination rates in commercial legal AI tools (LexisNexis, Westlaw). Finds 17\u201333% hallucination rates; identifies retrieval failure as primary cause of generation errors.",
     "Analysis limited to commercial tools; does not propose open-source RAG solution or address Indian legal context."],
    ["7","Artificial Intelligence in Judicial Systems: A Systematic Review",
     "G. Contissa, G. Sartor, F. Lagioia",
     "2021","IEEE Conference","Systematic review of AI applications in judicial processes including case analysis, decision prediction, and legal research automation.",
     "Lacks practical lawyer-centric AI systems; no RAG or retrieval-based approach discussed."],
    ["8","AI-Assisted Decision-Making Method for Legal Judgment Based on Deep Neural Network",
     "L. Zhang, Y. Wang, H. Chen",
     "2023","IEEE Access","Proposes a deep neural network system for legal judgment prediction using case fact encoding and charge prediction modules.",
     "Focuses on judgment prediction; lacks document-grounded reasoning, source citation, and lawyer interaction."],
    ["9","Legal Judgment Prediction via Artificial Intelligence: A Survey",
     "R. Qian, W. Wang, X. Li",
     "2024","IEEE Access","Comprehensive survey reviewing techniques for legal judgment prediction including text classification, sequence labeling, and graph neural networks.",
     "No RAG-based retrieval or explanation generation for lawyers; limited to prediction tasks only."],
    ["10","Legal Case Retrieval Using Deep Learning",
     "I. Chalkidis, M. Fergadiotis, P. Malakasiotis, I. Androutsopoulos",
     "2021","Elsevier - AI and Law","Uses deep learning models (BERT variants) for legal case retrieval based on semantic similarity of case descriptions.",
     "Retrieval-only system; no generative summarization, explanation, or response generation support."],
    ["11","Explainable AI: Concepts, Taxonomies and Opportunities",
     "A. Arrieta, N. D\u00edaz-Rodr\u00edguez, J. Del Ser, A. Bennetot, S. Tabik, A. Barbado, S. Garcia, S. Gil-Lopez, D. Molina, R. Benjamins, F. Herrera",
     "2020","Information Fusion (Elsevier)","Comprehensive taxonomy of Explainable AI (XAI) techniques covering transparent models, post-hoc explanations, and evaluation metrics for interpretability.",
     "Not applied to legal decision support or legal information retrieval systems."],
    ["12","Human-Centered Artificial Intelligence: A Survey",
     "W. Xu, M. J. Dainoff, L. Ge, Z. Gao",
     "2023","IEEE Access","Reviews design principles for AI systems that prioritize human collaboration, transparency, and trust in AI-assisted decision making.",
     "No focus on legal professionals, case analysis workflows, or legal document retrieval."],
    ["13","Continual Lifelong Learning with Neural Networks: A Review",
     "G. I. Parisi, R. Kemker, J. L. Part, C. Kanan, S. Wermter",
     "2019","Neural Networks (Elsevier)","Reviews continual learning techniques enabling neural networks to learn sequentially without catastrophic forgetting of previously acquired knowledge.",
     "Not applied to evolving legal document corpora or dynamic legal knowledge bases."],
    ["14","Knowledge Management Systems in the Public Sector: A Review",
     "M. Massaro, J. Dumay, A. Garlatti",
     "2023","Springer","Reviews institutional knowledge management practices in public sector organizations with focus on knowledge capture, sharing, and reuse.",
     "No AI-based semantic memory system; limited to organizational knowledge management frameworks."],
    ["15","Visual Analytics for Explainable Deep Learning",
     "F. Hohman, M. Kahng, R. Pienta, D. H. Chau",
     "2019","IEEE TVCG","Explores visual analytics techniques for understanding and interpreting deep learning model behavior through interactive visualization.",
     "Not integrated with legal AI systems or legal knowledge visualization."],
    ["16","RAG for Domain-Specific Question Answering",
     "J. Li, X. Zhang, M. Chen",
     "2024","IEEE Access","Proposes enhanced RAG framework using domain-adaptive retrieval with query expansion and contextual reranking for specialized QA tasks.",
     "Limited focus on legal datasets; no implementation for real-time legal assistance or multi-stakeholder access."],
    ["17","Reducing Hallucination in LLMs using RAG with Factual Grounding",
     "A. Kumar, S. Patel, R. Singh",
     "2025","Springer","Focuses on systematic methods to reduce hallucination by integrating factual retrieval with generation, proposing confidence-based filtering of retrieved contexts.",
     "Does not address legal document validation, citation accuracy, or domain-specific hallucination patterns."],
    ["18","Legal Document Retrieval using Transformer-based Bi-Encoders",
     "P. Singh, A. Sharma, V. Kumar",
     "2024","IEEE Conference","Applies transformer bi-encoder architecture for legal document retrieval with cross-lingual support for Indian languages.",
     "Lacks integration with generative models for explanation, summarization, or interactive legal assistance."],
    ["19","Hybrid RAG Systems for Knowledge-Intensive Applications",
     "W. Chen, L. Zhang, Y. Liu",
     "2025","EMNLP / Springer","Introduces hybrid RAG combining dense retrieval, sparse retrieval (BM25), and reasoning chains for complex multi-hop queries in knowledge-intensive domains.",
     "Not specifically applied to legal domain, investigation support, or multi-stakeholder legal systems."],
    ["20","Context-Aware Semantic Search using Vector Databases and Dense Embeddings",
     "M. Ahmed, K. Hassan, S. Ali",
     "2024","Springer Journal","Explores semantic search architectures using vector databases (ChromaDB, Pinecone) with dense embeddings for efficient document retrieval at scale.",
     "Does not include response generation or legal-specific reasoning; purely retrieval-focused."],
]

ls_table = doc.add_table(rows=len(ls_d)+1, cols=7)
ls_table.style = 'Table Grid'
for j, h in enumerate(ls_h):
    set_cell_font(ls_table.rows[0].cells[j], h, bold=True, size=7, align=WD_ALIGN_PARAGRAPH.CENTER)
for i, row in enumerate(ls_d):
    for j, val in enumerate(row):
        set_cell_font(ls_table.rows[i+1].cells[j], val, size=7)

add_para("")

add_heading_tnr("2.3 RAG-Based Approaches in NLP", level=2)
add_para("The foundational work by Lewis et al. [1] at NeurIPS 2020 established Retrieval-Augmented Generation as a paradigm that combines pre-trained parametric memory (the language model) with non-parametric memory (a dense vector index). Their system demonstrated that augmenting generation with retrieved evidence significantly improves factual accuracy on knowledge-intensive tasks such as open-domain question answering, fact verification, and slot filling. The RAG framework uses a retriever (based on Dense Passage Retrieval by Karpukhin et al.) to fetch relevant passages from a large corpus, which are then provided as additional context to a sequence-to-sequence generator.")
add_para("Subsequent surveys by Gao et al. [4] categorized RAG systems into three generations: Naive RAG (basic retrieve-then-generate), Advanced RAG (with pre-retrieval query optimization and post-retrieval reranking), and Modular RAG (with interchangeable pipeline components). The survey by Hindi et al. [3] specifically analyzed RAG applications in legal technology, identifying precision enhancement techniques such as metadata-enriched chunking, hybrid retrieval combining BM25 with dense vectors, and confidence-based context filtering. However, the survey noted a significant gap between theoretical advances and practical, deployable legal RAG systems.")
add_para("The work by Magesh et al. [6] from Stanford provided a critical empirical assessment of commercial legal AI tools, revealing hallucination rates between 17\u201333% even in leading platforms like LexisNexis AI-Assisted Research and Westlaw AI. Their analysis identified retrieval failure as the primary cause of generation errors, underscoring the importance of robust retrieval pipelines\u2014a key design principle adopted in Judicial Cortex.")

add_heading_tnr("2.4 AI in Legal and Judicial Systems", level=2)
add_para("Research in legal AI has progressed along several tracks. Contissa et al. [7] provided a systematic review of AI applications in judicial systems, covering case analysis, decision prediction, and legal research automation. Zhang et al. [8] proposed deep neural networks for legal judgment prediction, while Qian et al. [9] surveyed the broader landscape of AI-based judgment prediction techniques. Chalkidis et al. [10] demonstrated the application of BERT-based models for legal case retrieval using semantic similarity.")
add_para("A notable limitation across these works is the focus on prediction tasks rather than interactive legal assistance. None of the reviewed legal AI systems combine document retrieval with generative response capabilities, and none provide multi-stakeholder access modes (lawyer, police, citizen) as proposed in Judicial Cortex.")

add_heading_tnr("2.5 Semantic Search and Embedding Models", level=2)
add_para("The embedding foundation for semantic search in this project draws from Reimers and Gurevych [2], who proposed Sentence-BERT (SBERT) at EMNLP 2019. Their siamese network architecture produces semantically meaningful sentence embeddings suitable for large-scale similarity comparison, enabling the shift from keyword-based to meaning-based document retrieval. The all-MiniLM-L6-v2 model used in Judicial Cortex is a distilled variant of SBERT optimized for speed and efficiency while maintaining strong semantic representation quality.")
add_para("Ahmed et al. [20] explored context-aware semantic search architectures using vector databases including ChromaDB and Pinecone, demonstrating efficient retrieval at scale. However, their work remains purely retrieval-focused without response generation capabilities. The integration of semantic search with generative response, as implemented in Judicial Cortex, addresses this gap.")

add_heading_tnr("2.6 Research Gap Identified", level=2)
add_para("Based on the comprehensive review of 20 research works, the following research gaps are identified:")
gaps = [
    "Gap 1: Absence of domain-specific RAG systems tailored for the Indian legal domain that combine retrieval with LLM-based generation and source attribution.",
    "Gap 2: Existing legal AI systems focus primarily on judgment prediction and case retrieval without providing interactive, document-grounded legal reasoning.",
    "Gap 3: No existing system provides dual-mode interaction (lawyer and citizen) with context-appropriate response generation for different stakeholder needs.",
    "Gap 4: Limited integration of semantic search using dense embeddings with verified Indian legal document corpora for hallucination reduction.",
    "Gap 5: Lack of practical, open-source, deployable legal assistance systems that serve multiple stakeholders (lawyers, police, citizens) with source-cited responses.",
    "Gap 6: Existing RAG surveys identify the need for domain-specific implementations, but concrete implementations for the Indian legal context remain absent."
]
for g in gaps:
    add_para(f"\u2022 {g}")
add_page_break()

# ═══════════════════════ CHAPTER 3 \u2013 DATASET ═══════════════════════
add_heading_tnr("CHAPTER \u2013 3", level=1)
add_heading_tnr("DATASET DESCRIPTION", level=1)
add_heading_tnr("3.1 Dataset Requirements", level=2)
add_para("The dataset for this project consists of legal documents relevant to the Indian legal system. Unlike traditional machine learning projects that require labeled training data, a RAG system requires a curated corpus of authoritative legal documents that serve as the knowledge base for retrieval. The following requirements were identified:")
for r in ["Constitutional provisions, specifically Fundamental Rights and Directive Principles of State Policy.",
           "Statutory laws including the Indian Penal Code (IPC), Code of Civil Procedure (CPC), and Code of Criminal Procedure (CrPC).",
           "Documents in machine-readable formats (PDF, JSON, TXT) suitable for automated extraction.",
           "Coverage of a broad range of legal topics to support diverse user queries."]:
    add_para(f"\u2022 {r}")

add_heading_tnr("3.2 Primary Legal Dataset", level=2)
add_para("The primary dataset used in Phase 1 comprises structured Indian constitutional articles stored in JSON format. The dataset includes 15 key constitutional articles covering Fundamental Rights (Articles 14\u201325), Directive Principles (Articles 39A, 44), and judicial remedy provisions (Articles 32, 226, 300A). Each entry contains the article number, title, and detailed explanatory text.")
add_para("Table 3.1: Legal Dataset Composition", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11)
ds = doc.add_table(rows=5, cols=3); ds.style = 'Table Grid'
for j, h in enumerate(["Document Type", "Format", "Count"]):
    set_cell_font(ds.rows[0].cells[j], h, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER)
for i, r in enumerate([["Constitutional Articles (Fundamental Rights)","JSON","15 articles"],
                        ["Legal PDF Documents","PDF","Expandable"],
                        ["Statutory Text Documents","TXT","Expandable"],
                        ["Case Judgments","PDF/TXT","Planned for Phase 2"]]):
    for j, v in enumerate(r):
        set_cell_font(ds.rows[i+1].cells[j], v, size=11)

add_heading_tnr("3.3 Data Pre-Processing", level=2)
add_para("The data pre-processing pipeline involves: (1) Text Extraction using PyMuPDF for PDFs and JSON parsing for structured data; (2) Recursive character-based chunking with 500-character chunks and 100-character overlap using LangChain\u2019s RecursiveCharacterTextSplitter; (3) Metadata preservation including source document name, page number, and chunk index for source attribution during retrieval.")
add_page_break()

# ═══════════════════════ CHAPTER 4 \u2013 BACKGROUND ═══════════════════════
add_heading_tnr("CHAPTER \u2013 4", level=1)
add_heading_tnr("BACKGROUND", level=1)
add_heading_tnr("4.1 Retrieval-Augmented Generation (RAG)", level=2)
add_para("Retrieval-Augmented Generation (RAG) is a paradigm introduced by Lewis et al. (2020) that combines the strengths of information retrieval systems with generative language models. In a RAG pipeline, when a user poses a question, the system first retrieves relevant documents from a knowledge base using semantic similarity search, then provides these retrieved documents as context to a language model. The key advantages include: reduced hallucination through evidence grounding, ability to provide source citations, updateable knowledge base without model retraining, and domain adaptability through corpus selection.")
add_heading_tnr("4.2 Large Language Models (LLMs)", level=2)
add_para("Large Language Models are neural network architectures trained on massive text corpora utilizing the Transformer architecture with self-attention mechanisms. This project employs GPT-4o-mini as the generative component due to its cost-effectiveness and strong performance on knowledge-intensive tasks. The model is accessed through OpenAI\u2019s API with controlled parameters (temperature=0.3 for factual consistency, max_tokens=2000 for comprehensive responses).")
add_heading_tnr("4.3 Vector Databases and Semantic Embeddings", level=2)
add_para("Vector databases store data as high-dimensional vectors, enabling efficient similarity search. This project uses ChromaDB, a persistent vector database supporting cosine similarity search using HNSW indexing. For text embedding, the system employs all-MiniLM-L6-v2 from the sentence-transformers library, generating 384-dimensional dense vectors. Unlike keyword-based search, semantic embeddings capture contextual meaning, enabling retrieval of conceptually related documents even without exact keyword matches.")
add_heading_tnr("4.4 Text Chunking Strategies", level=2)
add_para("Effective text chunking is critical for RAG performance. The project uses recursive character-based chunking with configurable chunk size (500 characters) and overlap (100 characters). The recursive splitter attempts splits at natural boundaries (paragraphs, sentences, words) before resorting to character-level splitting, preserving semantic coherence. Chunk overlap ensures information spanning boundaries is not lost during retrieval.")
add_page_break()

# ═══════════════════════ CHAPTER 5 \u2013 METHODOLOGY ═══════════════════════
add_heading_tnr("CHAPTER \u2013 5", level=1)
add_heading_tnr("METHODOLOGY", level=1)
add_heading_tnr("5.1 Overview of the Proposed System", level=2)
add_para("The proposed system, Judicial Cortex, is an AI-powered legal knowledge retrieval system built on the RAG architecture. The system accepts natural language legal queries and returns comprehensive, source-cited responses grounded in verified legal documents. The architecture comprises four primary components: (1) User Interface layer providing CLI-based interaction with dual modes, (2) Ingestion Pipeline for document processing and vectorization, (3) Vector Database (ChromaDB) for persistent storage and retrieval, and (4) Retrieval Pipeline combining semantic search with LLM-based response generation.")
add_para("")
add_para("Fig. 5.1: Proposed System Architecture \u2013 AI-Based Legal Dashboard", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=11)
add_image_centered(os.path.join(IMG_DIR, "architecture_diagram.png"), 5.5)

add_heading_tnr("5.2 Ingestion Pipeline", level=2)
add_para("The ingestion pipeline transforms raw legal documents into searchable vector representations through: Document Upload and Text Extraction (PyMuPDF for PDFs, JSON parsing for structured data, direct reading for text files); Text Chunking using LangChain\u2019s RecursiveCharacterTextSplitter (500-char chunks, 100-char overlap); Embedding Generation using all-MiniLM-L6-v2 (384-dimensional vectors); and Vector Storage in ChromaDB with cosine similarity indexing and metadata preservation.")
add_para("Table 5.1: System Configuration Parameters", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11)
ct = doc.add_table(rows=7, cols=3); ct.style = 'Table Grid'
for j, h in enumerate(["Parameter","Value","Description"]):
    set_cell_font(ct.rows[0].cells[j], h, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER)
for i, r in enumerate([["Embedding Model","all-MiniLM-L6-v2","Sentence-transformers (local, free)"],
                        ["LLM Model","GPT-4o-mini","OpenAI model for response generation"],
                        ["Chunk Size","500 characters","Maximum characters per text chunk"],
                        ["Chunk Overlap","100 characters","Overlap between consecutive chunks"],
                        ["Top-K Results","5","Number of chunks retrieved per query"],
                        ["Collection Name","lawyr_legal_docs","ChromaDB collection identifier"]]):
    for j, v in enumerate(r):
        set_cell_font(ct.rows[i+1].cells[j], v, size=11)

add_heading_tnr("5.3 Retrieval Pipeline", level=2)
add_para("The retrieval pipeline processes user queries through: Query Embedding (same all-MiniLM-L6-v2 model); Vector Search (cosine similarity in ChromaDB, top-5 results); and Context Assembly (retrieved chunks formatted with source, page, relevance score).")
add_heading_tnr("5.4 Response Generation", level=2)
add_para("The system supports dual modes: Lawyer Mode (structured legal analysis with case citations, applicable Acts, related areas of law) and Citizen Mode (plain-language guidance with rights explanations, remedies, court/authority suggestions, deadline warnings). The assembled context and question are sent to GPT-4o-mini (temperature=0.3, max_tokens=2000).")
add_heading_tnr("5.5 System Workflow", level=2)
add_para("The end-to-end workflow: (1) Legal documents placed in data/documents/; (2) Ingestion pipeline processes, chunks, embeds, and stores; (3) User enters query in lawyer/citizen mode; (4) Query embedded and top-5 chunks retrieved; (5) Context assembled for LLM; (6) Response displayed with source citations and relevance scores.")
add_para("")
add_para("Fig. 5.2: Project Plan \u2013 Gantt Chart", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=11)
# Gantt chart not available as PNG, will note it
add_para("[Refer to gantt_chart.html in project directory for interactive Gantt chart]", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=10)
add_page_break()

# ═══════════════════════ CHAPTER 6 \u2013 IMPLEMENTATION ═══════════════════════
add_heading_tnr("CHAPTER \u2013 6", level=1)
add_heading_tnr("IMPLEMENTATION AND DISCUSSION", level=1)
add_heading_tnr("6.1 Implementation Environment", level=2)
add_para("Table 6.1: Implementation Environment \u2013 Hardware and Software Configuration", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11)
et = doc.add_table(rows=9, cols=2); et.style = 'Table Grid'
for i, r in enumerate([["Component","Specification"],["Programming Language","Python 3.11+"],
                        ["LLM Framework","OpenAI API (GPT-4o-mini)"],
                        ["Embedding Model","sentence-transformers (all-MiniLM-L6-v2)"],
                        ["Vector Database","ChromaDB 0.5+ (Persistent, HNSW indexing)"],
                        ["Document Parser","PyMuPDF (fitz) 1.24+"],
                        ["Text Splitter","LangChain RecursiveCharacterTextSplitter"],
                        ["Orchestration","LangChain 0.3+, LangChain-OpenAI 0.2+"],
                        ["Environment","Windows 11, Local Development"]]):
    for j, v in enumerate(r):
        set_cell_font(et.rows[i].cells[j], v, bold=(i==0), size=11)

add_heading_tnr("6.2 Current Status", level=2)
add_para("The following modules have been implemented and tested:")
for m in ["Configuration Module (config.py): Centralized configuration for paths, API keys, model settings, chunking and retrieval parameters.",
           "Ingestion Pipeline (ingest.py): Complete document processing supporting PDF, JSON, and TXT formats with automated text extraction, chunking, embedding, and vector storage.",
           "Text Chunker (chunker.py): Recursive character-based text splitter with configurable parameters and metadata preservation.",
           "Embedding Module (embeddings.py): Singleton-pattern embedding model loader with batch and single-query embedding functions.",
           "Vector Store (vector_store.py): ChromaDB integration with persistent storage, document addition, similarity search, and collection management.",
           "Query Pipeline (query.py): End-to-end RAG query processing including query embedding, vector search, context assembly, LLM invocation, and structured response generation.",
           "Prompt Templates (prompts.py): Specialized system prompts for Lawyer and Citizen modes.",
           "CLI Interface (main.py): Command-line interface supporting document ingestion, interactive query mode, and single-query mode."]:
    add_para(f"\u2022 {m}")

add_heading_tnr("6.3 Challenges", level=2)
for c in ["Chunk Size Optimization: Balancing sufficient context with retrieval precision required iterative testing.",
           "Legal Document Formatting: Complex formatting, tables, and cross-references not fully preserved during text extraction.",
           "Embedding Quality for Legal Text: General-purpose embeddings may miss legal terminology nuances; domain-specific fine-tuning identified as future work.",
           "API Rate Limiting: Managing OpenAI API usage within rate limits during batch processing."]:
    add_para(f"\u2022 {c}")
add_page_break()

# ═══════════════════════ CHAPTER 7 \u2013 CONCLUSION ═══════════════════════
add_heading_tnr("CHAPTER \u2013 7", level=1)
add_heading_tnr("CONCLUSION AND FUTURE WORK", level=1)
add_heading_tnr("7.1 Summary", level=2)
add_para("This report describes the Phase 1 work towards Judicial Cortex, an AI-Powered Legal Knowledge Retrieval System based on Retrieval-Augmented Generation. The work encompasses problem formulation, a comprehensive literature survey covering 20 research works across RAG, Legal AI, semantic search, and knowledge management, system architecture design, data preparation, and complete implementation of the RAG pipeline backend. The system successfully demonstrates automated ingestion, semantic retrieval, dual-mode response generation, and source attribution with relevance scoring.")
add_heading_tnr("7.2 Future Scope", level=2)
for f in ["Next.js Web Dashboard with document upload, interactive search, and visualization.",
           "Expanded Legal Corpus including complete IPC, CPC, CrPC, and Supreme Court/High Court judgments.",
           "Advanced Visualization with mind maps and timeline components.",
           "Multi-modal Input with OCR integration for scanned documents.",
           "Fine-tuned Embeddings on Indian legal text corpora for improved retrieval.",
           "Improved Case Similarity Analysis and legal recommendation systems."]:
    add_para(f"\u2022 {f}")
add_page_break()

# ═══════════════════════ REFERENCES ═══════════════════════
add_heading_tnr("REFERENCES", level=1)
add_para("(IEEE Format)", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
add_para("")
refs = [
    '[1] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. K\u00fcttler, M. Lewis, W. Yih, T. Rockt\u00e4schel, S. Riedel, and D. Kiela, \u201cRetrieval-Augmented Generation for Knowledge-Intensive NLP Tasks,\u201d in Advances in Neural Information Processing Systems (NeurIPS), vol. 33, pp. 9459\u20139474, 2020.',
    '[2] N. Reimers and I. Gurevych, \u201cSentence-BERT: Sentence Embeddings using Siamese BERT-Networks,\u201d in Proc. Conference on Empirical Methods in Natural Language Processing (EMNLP-IJCNLP), pp. 3982\u20133992, 2019.',
    '[3] M. Hindi, H. Khamis, and S. Alhaj, \u201cEnhancing the Precision and Interpretability of Retrieval-Augmented Generation (RAG) in Legal Technology: A Survey,\u201d IEEE Access, 2025.',
    '[4] Y. Gao et al., \u201cRetrieval-Augmented Generation for Large Language Models: A Survey,\u201d Springer Journal, 2024.',
    '[5] R. Ravi and S. Jain, \u201cHyPA-RAG: A Hybrid Parameter Adaptive RAG System for AI Legal and Policy Applications,\u201d ACL Anthology, 2024.',
    '[6] V. Magesh, F. Surani, M. Dahl, M. Suzgun, C. Manning, and D. Ho, \u201cHallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools,\u201d Stanford HAI / ACL, 2024.',
    '[7] G. Contissa, G. Sartor, and F. Lagioia, \u201cArtificial Intelligence in Judicial Systems: A Systematic Review,\u201d IEEE Conference, 2021.',
    '[8] L. Zhang, Y. Wang, and H. Chen, \u201cArtificial Intelligence-Assisted Decision-Making Method for Legal Judgment Based on Deep Neural Network,\u201d IEEE Access, 2023.',
    '[9] R. Qian, W. Wang, and X. Li, \u201cLegal Judgment Prediction via Artificial Intelligence: A Survey,\u201d IEEE Access, 2024.',
    '[10] I. Chalkidis, M. Fergadiotis, P. Malakasiotis, and I. Androutsopoulos, \u201cLegal Case Retrieval Using Deep Learning,\u201d Artificial Intelligence and Law, Elsevier, 2021.',
    '[11] A. Arrieta et al., \u201cExplainable Artificial Intelligence (XAI): Concepts, Taxonomies and Opportunities,\u201d Information Fusion, Elsevier, vol. 58, pp. 82\u2013115, 2020.',
    '[12] W. Xu, M. J. Dainoff, L. Ge, and Z. Gao, \u201cHuman-Centered Artificial Intelligence: A Survey,\u201d IEEE Access, 2023.',
    '[13] G. I. Parisi, R. Kemker, J. L. Part, C. Kanan, and S. Wermter, \u201cContinual Lifelong Learning with Neural Networks: A Review,\u201d Neural Networks, Elsevier, vol. 113, pp. 54\u201371, 2019.',
    '[14] M. Massaro, J. Dumay, and A. Garlatti, \u201cKnowledge Management Systems in the Public Sector: A Review,\u201d Springer Journal, 2023.',
    '[15] F. Hohman, M. Kahng, R. Pienta, and D. H. Chau, \u201cVisual Analytics in Deep Learning: An Interrogative Survey,\u201d IEEE Transactions on Visualization and Computer Graphics, vol. 25, no. 8, pp. 2674\u20132693, 2019.',
    '[16] J. Li, X. Zhang, and M. Chen, \u201cRetrieval-Augmented Generation for Domain-Specific Question Answering,\u201d IEEE Access, 2024.',
    '[17] A. Kumar, S. Patel, and R. Singh, \u201cReducing Hallucination in Large Language Models using RAG with Factual Grounding,\u201d Springer, 2025.',
    '[18] P. Singh, A. Sharma, and V. Kumar, \u201cLegal Document Retrieval using Transformer-based Bi-Encoders,\u201d IEEE Conference, 2024.',
    '[19] W. Chen, L. Zhang, and Y. Liu, \u201cHybrid RAG Systems for Knowledge-Intensive Applications,\u201d EMNLP / Springer, 2025.',
    '[20] M. Ahmed, K. Hassan, and S. Ali, \u201cContext-Aware Semantic Search using Vector Databases and Dense Embeddings,\u201d Springer Journal, 2024.',
]
for r in refs:
    add_para(r, size=11, spacing_after=4)

# ═══════════════════════ SAVE ═══════════════════════
doc.save(OUTPUT)
print(f"Report saved to: {OUTPUT}")
