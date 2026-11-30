# AI Resume Analyzer

A Python AI project to analyze resumes and give a score using NLP.
Built during AI/ML training.

This project helps recruiters and students to check how good a resume is
for a particular job role - in seconds.

## What It Does

- Reads Resume PDF file
- Extracts Name, Skills, Experience, Education using NLP
- Compares Resume with Job Description
- Gives a Matching Score out of 100
- Suggests Missing Skills to add

Example:
If Job needs Python, AWS, SQL and your resume has only Python,
it will show Score: 45/100 and suggest to add AWS, SQL.

## Technologies Used

- Python
- NLP - NLTK / spaCy
- PDF Reading - PyPDF2
- Machine Learning - TF-IDF, Cosine Similarity
- GitHub

## How To Run

1. Clone this repo
git clone https://github.com/Usharaniwon/ai-resume-analyzer

2. Install libraries
pip install -r requirements.txt

3. Run the project
python app.py

4. Upload your Resume PDF and Job Description

## Sample Output

Resume Score: 78/100
Matched Skills: Python, Excel, Teaching
Missing Skills: AWS, Jenkins
Suggestion: Add AWS and DevOps projects to improve score

## Why I Built This

As a teacher, I saw many students struggling with resumes.
As an AI learner, I wanted to solve a real problem with NLP.
So I built this tool to help students improve their resume before applying.

## Future Improvements

- Add Streamlit Web UI
- Support for DOCX files
- Add AI suggestions using LLM

## Author

Usharani - Khammam
Python | AWS DevOps | AI/ML Learner

<img width="1536" height="1024" alt="sample output" src="https://github.com/user-attachments/assets/d0962952-59f1-488a-bcd9-a07029b73299" />

