# AI-Powered Resume Screening System

An AI-powered system that automatically screens and ranks resumes against a job description using TF-IDF vectorization and cosine similarity.

## Features

- Parses resumes in `.txt`, `.pdf`, and `.docx` formats
- Cleans and preprocesses resume/job description text
- Ranks candidates by relevance score against a job description
- Highlights matched keywords for each candidate
- Exports ranked results to a CSV file

## Project Structure

```
AI-Powered-Resume-Screening-System/
│
├── data/
│   └── resumes/            # Place candidate resume files here
├── models/                 # (Reserved for future ML models)
├── output/                 # Generated screening results (CSV)
├── src/
│   ├── preprocess.py       # Text cleaning and section extraction
│   ├── resume_parser.py    # Extracts text from PDF/DOCX/TXT files
│   ├── screening_engine.py # TF-IDF + cosine similarity matching
│   └── main.py             # CLI entry point
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd AI-Powered-Resume-Screening-System
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place a job description in a text file, e.g. `job_description.txt`.
2. Place candidate resumes inside `data/resumes/`.
3. Run the screening tool:
   ```bash
   cd src
   python main.py --jd ../job_description.txt --resumes_dir ../data/resumes
   ```
4. View ranked results printed in the terminal and saved to `output/screening_results.csv`.

## Example Output

```
Top candidates:
1. jane_doe.pdf - 82.34% match
2. john_smith.docx - 67.12% match
3. alex_lee.txt - 45.90% match
```

## Future Improvements

- Named Entity Recognition (NER) for skill/experience extraction
- Support for ranking against multiple job descriptions at once
- Web interface (Flask/Streamlit) for uploading resumes
- Bias mitigation checks in scoring

## License

MIT License
