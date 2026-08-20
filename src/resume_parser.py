"""
resume_parser.py
Extracts raw text from resume files (PDF, DOCX, TXT).
"""

import os


def parse_txt(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def parse_pdf(filepath: str) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        raise ImportError("Install pypdf: pip install pypdf")

    reader = PdfReader(filepath)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def parse_docx(filepath: str) -> str:
    try:
        import docx
    except ImportError:
        raise ImportError("Install python-docx: pip install python-docx")

    doc = docx.Document(filepath)
    return "\n".join(p.text for p in doc.paragraphs)


def parse_resume(filepath: str) -> str:
    """
    Detects file type by extension and extracts text accordingly.
    """
    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".txt":
        return parse_txt(filepath)
    elif ext == ".pdf":
        return parse_pdf(filepath)
    elif ext == ".docx":
        return parse_docx(filepath)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(parse_resume(sys.argv[1])[:500])
    else:
        print("Usage: python resume_parser.py <path_to_resume>")
