"""
preprocess.py
Handles text cleaning and preprocessing for resumes and job descriptions.
"""

import re
import string


def clean_text(text: str) -> str:
    """
    Clean raw text by lowercasing, removing punctuation,
    numbers, and extra whitespace.
    """
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)          # remove URLs
    text = re.sub(r"\S+@\S+", " ", text)                  # remove emails
    text = re.sub(r"\d+", " ", text)                      # remove numbers
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()              # collapse whitespace
    return text


def extract_sections(text: str) -> dict:
    """
    Naively splits a resume into common sections based on keyword headers.
    Returns a dictionary of section_name -> section_text.
    """
    sections = {
        "education": "",
        "experience": "",
        "skills": "",
        "projects": "",
        "other": "",
    }

    headers = {
        "education": ["education", "academic background"],
        "experience": ["experience", "work history", "employment"],
        "skills": ["skills", "technical skills", "core competencies"],
        "projects": ["projects", "personal projects"],
    }

    lines = text.split("\n")
    current_section = "other"

    for line in lines:
        stripped = line.strip().lower()
        matched = False
        for section, keywords in headers.items():
            if any(stripped.startswith(k) for k in keywords):
                current_section = section
                matched = True
                break
        if not matched:
            sections[current_section] += line + " "

    return {k: v.strip() for k, v in sections.items()}


if __name__ == "__main__":
    sample = "Experience\nBuilt an AI resume screener using Python.\nSkills\nPython, NLP, Machine Learning"
    print(extract_sections(sample))
