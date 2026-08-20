"""
main.py
Entry point for the AI-Powered Resume Screening System.

Usage:
    python main.py --jd job_description.txt --resumes_dir data/resumes
"""

import argparse
import os
import csv

from resume_parser import parse_resume
from screening_engine import compute_match_scores, extract_keyword_matches


def load_resumes(resumes_dir: str) -> dict:
    """Loads all resumes from a directory into a dict of {filename: text}."""
    resumes = {}
    for filename in os.listdir(resumes_dir):
        filepath = os.path.join(resumes_dir, filename)
        if os.path.isfile(filepath):
            try:
                resumes[filename] = parse_resume(filepath)
            except Exception as e:
                print(f"Skipping {filename}: {e}")
    return resumes


def save_results(results: list, resumes: dict, job_description: str, output_path: str):
    """Writes ranked results with keyword matches to a CSV file."""
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Rank", "Resume", "Match Score (%)", "Matched Keywords"])
        for rank, (name, score) in enumerate(results, start=1):
            keywords = extract_keyword_matches(job_description, resumes[name])
            writer.writerow([rank, name, f"{score * 100:.2f}", ", ".join(keywords)])
    print(f"Results saved to {output_path}")


def main():
    parser = argparse.ArgumentParser(description="AI-Powered Resume Screening System")
    parser.add_argument("--jd", required=True, help="Path to job description text file")
    parser.add_argument("--resumes_dir", required=True, help="Directory containing resume files")
    parser.add_argument("--output", default="../output/screening_results.csv", help="Output CSV path")
    args = parser.parse_args()

    with open(args.jd, "r", encoding="utf-8") as f:
        job_description = f.read()

    print("Loading resumes...")
    resumes = load_resumes(args.resumes_dir)
    print(f"Loaded {len(resumes)} resumes.")

    print("Scoring resumes against job description...")
    results = compute_match_scores(job_description, resumes)

    print("\nTop candidates:")
    for rank, (name, score) in enumerate(results, start=1):
        print(f"{rank}. {name} - {score * 100:.2f}% match")

    save_results(results, resumes, job_description, args.output)


if __name__ == "__main__":
    main()
