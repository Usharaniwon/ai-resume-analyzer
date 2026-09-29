import glob
from pypdf import PdfReader

# Find PDF files automatically
pdf_files = glob.glob("input/*.pdf")

if not pdf_files:
    print("ERROR: No PDF file found in input folder.")
    exit()

if len(pdf_files) > 1:
    print("ERROR: Multiple PDF files found.")
    print("Please keep only one PDF file.")
    exit()

pdf_file = pdf_files[0]

print("PDF file found:", pdf_file)

# Read PDF
reader = PdfReader(pdf_file)

print("Number of pages:", len(reader.pages))

# Extract text
# Extract complete resume text

resume_text = ""

for page in reader.pages:
    text = page.extract_text()

    if text:
        resume_text += text + "\n"

print("\n==============================")
print("COMPLETE RESUME TEXT")
print("==============================")
print(resume_text)

# Read Job Description

with open("job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

print("\n==============================")
print("JOB DESCRIPTION")
print("==============================")
print(job_description)

# Create AI prompt

prompt = f"""
You are an AI Resume Analyzer.

Analyze the following resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Provide the analysis in the following format:

1. Matching Skills
2. Missing Skills
3. Relevant Experience
4. Resume Improvement Suggestions
5. Overall Summary
"""

print("\n==============================")
print("AI PROMPT CREATED")
print("==============================")
print(prompt)



'''import os
from openai import OpenAI

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Send prompt to AI
response = client.responses.create(
    model="gpt-5.6-luna",
    input=prompt
)

# Get AI response
analysis = response.output_text

print("\n==============================")
print("AI RESUME ANALYSIS")
print("==============================")
print(analysis)'''




# ==========================================
# SKILL MATCHING
# ==========================================

skills = [
    "python",
    "java",
    "spring boot",
    "rest api",
    "microservices",
    "sql",
    "aws",
    "docker",
    "git",
    "jenkins",
    "kubernetes",
    "linux",
    "devops",
    "ci/cd",
    "mysql",
    "oracle",
    "machine learning",
    "artificial intelligence",
]

resume_lower = resume_text.lower()
job_lower = job_description.lower()

required_skills = []

for skill in skills:
    if skill in job_lower:
        required_skills.append(skill)

matching_skills = []
missing_skills = []

for skill in required_skills:
    if skill in resume_lower:
        matching_skills.append(skill)
    else:
        missing_skills.append(skill)

if required_skills:
    match_percentage = (
        len(matching_skills) / len(required_skills)
    ) * 100
else:
    match_percentage = 0

print("\n==============================")
print("RESUME MATCHING RESULT")
print("==============================")

print("\nRequired Skills:")
for skill in required_skills:
    print("-", skill)

print("\nMatching Skills:")
for skill in matching_skills:
    print("✓", skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print("✗", skill)

print("\nMatch Percentage:", round(match_percentage, 2), "%")

# ==========================================
# GENERATE REPORT
# ==========================================

report = f"""
========================================
       AI RESUME ANALYZER REPORT
========================================

MATCH PERCENTAGE: {round(match_percentage, 2)}%

----------------------------------------
REQUIRED SKILLS
----------------------------------------
"""

for skill in required_skills:
    report += f"- {skill}\n"

report += """
----------------------------------------
MATCHING SKILLS
----------------------------------------
"""

for skill in matching_skills:
    report += f"✓ {skill}\n"

report += """
----------------------------------------
MISSING SKILLS
----------------------------------------
"""

for skill in missing_skills:
    report += f"✗ {skill}\n"

report += """
----------------------------------------
SUMMARY
----------------------------------------
"""

if match_percentage >= 80:
    report += "The resume has strong keyword alignment with the job description.\n"
elif match_percentage >= 50:
    report += "The resume has moderate alignment with the job description.\n"
else:
    report += "The resume has limited keyword alignment with the job description.\n"

with open("output/resume_analysis_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("\n========================================")
print("REPORT GENERATED SUCCESSFULLY")
print("========================================")
print("File: output/resume_analysis_report.txt")