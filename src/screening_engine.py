"""
screening_engine.py
Core logic for scoring resumes against a job description using
TF-IDF vectorization and cosine similarity.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import clean_text


def compute_match_scores(job_description: str, resumes: dict) -> list:
    """
    Compares a job description against multiple resumes.

    Args:
        job_description: Raw text of the job posting.
        resumes: dict mapping {resume_name: resume_text}

    Returns:
        List of tuples (resume_name, score) sorted by score descending.
    """
    jd_clean = clean_text(job_description)
    names = list(resumes.keys())
    texts = [clean_text(resumes[name]) for name in names]

    corpus = [jd_clean] + texts
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(corpus)

    jd_vector = tfidf_matrix[0:1]
    resume_vectors = tfidf_matrix[1:]

    scores = cosine_similarity(jd_vector, resume_vectors)[0]

    results = list(zip(names, scores))
    results.sort(key=lambda x: x[1], reverse=True)

    return results


def extract_keyword_matches(job_description: str, resume_text: str, top_n: int = 15) -> list:
    """
    Returns keywords from the job description that also appear in the resume.
    Useful for showing *why* a resume scored the way it did.
    """
    jd_words = set(clean_text(job_description).split())
    resume_words = set(clean_text(resume_text).split())
    matched = jd_words.intersection(resume_words)
    return sorted(matched)[:top_n]


if __name__ == "__main__":
    jd = "Looking for a Python developer with experience in machine learning and NLP."
    resumes = {
        "candidate_a.txt": "Experienced Python developer skilled in NLP and machine learning projects.",
        "candidate_b.txt": "Java backend developer with database and API experience.",
    }
    ranked = compute_match_scores(jd, resumes)
    for name, score in ranked:
        print(f"{name}: {score:.4f}")
