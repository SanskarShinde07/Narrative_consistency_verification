# KDSH 2026 – Track A Submission
## Narrative Consistency Verification for Long-Form Texts

---

## Overview

This project addresses the task of verifying whether a hypothetical character backstory is consistent or contradictory with respect to a given novel. The solution is designed to handle very long narrative texts using a structured, explainable, and reproducible pipeline.

The approach follows a retrieve-then-reason methodology and focuses on evidence-based reasoning over relevant narrative segments without relying on external large language models.

---

## Submission Track

Track: A (Pathway / Non-LLM / Traditional ML)

- No external LLM APIs used
- No chatbot or application interface
- No API keys required

---

## Approach Summary

The system operates through the following stages:

1. Data Loading and Normalization  
2. Long-Context Handling through overlapping chunking  
3. Evidence Retrieval using TF-IDF and cosine similarity  
4. Scoring and Rule-Based Decision Logic  
5. Output Generation in CSV format  

---

## Project Structure

project_root/
├── data/
│   ├── novels/
│   └── test.csv
├── src/
│   ├── data_loader.py
│   ├── chunking.py
│   ├── retrieval.py
│   ├── scoring.py
│   └── main.py
├── results/
│   └── results.csv
├── Report_KDSH_TrackA.pdf
├── requirements.txt
└── README.md

---

## How to Run

1. Install dependencies

pip install -r requirements.txt

2. Run the pipeline

python src/main.py

---

## Output

The final predictions are saved in:

results/results.csv

Output format:

- story_id: Unique test case identifier  
- prediction: 1 = Consistent, 0 = Contradictory  
- rationale: Short explanation for the prediction  

---

## Report

A detailed project report is provided in:

Report_KDSH_TrackA.pdf

---

## Key Features

- Supports full-length novels
- Efficient long-context handling
- Evidence-based and explainable reasoning
- Modular and reproducible implementation
- No dependency on external APIs or LLMs

---

## Notes

- No supervised learning is used due to the absence of labeled data.
- Evaluation is based on qualitative validation and pipeline consistency.
- The system is designed to be stable and easy to execute.

---

## Authors

Team Submission  
Kharagpur Data Science Hackathon 2026  
Track A