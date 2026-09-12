
from PyPDF2 import PdfReader
from docx import Document
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ========================================
# PDF TEXT EXTRACTION
# ========================================

def extract_text_from_pdf(file_path):
    text = ""

    reader = PdfReader(file_path)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ========================================
# DOCX TEXT EXTRACTION
# ========================================

def extract_text_from_docx(file_path):
    text = ""

    document = Document(file_path)

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


# ========================================
# NLP TEXT PREPROCESSING
# ========================================

def preprocess_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove special characters
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text


# ========================================
# SKILL EXTRACTION
# ========================================

def extract_skills(text):

    skills_list = [
        "python",
        "java",
        "c",
        "c++",
        "c#",
        "javascript",
        "html",
        "css",
        "django",
        "flask",
        "react",
        "angular",
        "node.js",
        "mysql",
        "postgresql",
        "mongodb",
        "sql",
        "git",
        "github",
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "nlp",
        "pandas",
        "numpy",
        "scikit-learn",
        "tensorflow",
        "pytorch",
        "rest api",
        "docker",
        "aws"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# ========================================
# JOB SKILL EXTRACTION
# ========================================

def extract_job_skills(job_description, job_skills=""):

    # Combine job description and skills
    text = job_description + " " + job_skills

    # Clean the text
    cleaned_text = preprocess_text(text)

    # Extract technical skills
    skills = extract_skills(cleaned_text)

    return skills


# ========================================
# TF-IDF VECTORIZATION
# ========================================

def create_tfidf_vectors(resume_text, job_text):

    documents = [
        resume_text,
        job_text
    ]

    vectorizer = TfidfVectorizer(
    stop_words="english"
)

    vectors = vectorizer.fit_transform(documents)

    return vectorizer, vectors

# ========================================
# COSINE SIMILARITY
# ========================================

def calculate_match_score(resume_text, job_text):

    vectorizer, vectors = create_tfidf_vectors(
        resume_text,
        job_text
    )

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )

    score = similarity[0][0] * 100

    return round(score, 2)

# ========================================
# AI JOB RECOMMENDATION
# ========================================

def recommend_jobs(resume_text, jobs):

    recommendations = []

    for job in jobs:

        # Combine job description and required skills
        job_text = job["description"] + " " + job["skills"]

        # Preprocess both texts
        cleaned_resume = preprocess_text(resume_text)
        cleaned_job = preprocess_text(job_text)

        # Calculate match score
        score = calculate_match_score(
            cleaned_resume,
            cleaned_job
        )

        recommendations.append({
            "title": job["title"],
            "company": job["company"],
            "score": score
        })

    # Sort jobs by highest score
    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations

# ========================================
# RECOMMEND DATABASE JOBS
# ========================================


def recommend_database_jobs(resume_text, jobs):
    recommendations = []

    cleaned_resume = preprocess_text(resume_text)

    for job in jobs:

        job_text = job.description + " " + job.skills

        cleaned_job = preprocess_text(job_text)

        score = calculate_match_score(
            cleaned_resume,
            cleaned_job
        )

        skill_gap = skill_gap_analysis(
            resume_text,
            job
        )

        learning_recommendations = get_learning_recommendations(
            skill_gap["missing_skills"]
        )

        recommendations.append({
            "job": job,
            "score": score,
            "matched_skills": skill_gap["matched_skills"],
            "missing_skills": skill_gap["missing_skills"],
            "learning_recommendations": learning_recommendations
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations



def skill_gap_analysis(resume_text, job):
    resume_skills = set(
        extract_skills(
            preprocess_text(resume_text)
        )
    )

    job_skills = set(
        extract_job_skills(
            job.description,
            job.skills
        )
    )

    matched_skills = sorted(
        resume_skills.intersection(job_skills)
    )

    missing_skills = sorted(
        job_skills.difference(resume_skills)
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }


def get_learning_recommendations(missing_skills):
    learning_resources = {
        "python": "Learn advanced Python programming",
        "django": "Learn Django web development",
        "mysql": "Learn MySQL and database management",
        "rest api": "Learn REST API development",
        "docker": "Learn Docker and containerization",
        "javascript": "Learn JavaScript",
        "html": "Learn HTML",
        "css": "Learn CSS",
        "react": "Learn React",
        "angular": "Learn Angular",
        "node.js": "Learn Node.js",
        "git": "Learn Git and version control",
        "github": "Learn GitHub",
        "pandas": "Learn Pandas for data analysis",
        "numpy": "Learn NumPy",
        "machine learning": "Learn Machine Learning",
        "deep learning": "Learn Deep Learning",
        "nlp": "Learn Natural Language Processing",
        "tensorflow": "Learn TensorFlow",
        "pytorch": "Learn PyTorch",
        "aws": "Learn AWS cloud services"
    }

    recommendations = []

    for skill in missing_skills:

        recommendation = learning_resources.get(
            skill.lower(),
            f"Learn {skill}"
        )

        recommendations.append(recommendation)

    return recommendations


# ========================================
# TESTING
# ========================================

if __name__ == "__main__":

    # -------------------------------
    # Resume
    # -------------------------------

    resume_text = extract_text_from_pdf("test_resume.pdf")

    cleaned_resume = preprocess_text(resume_text)

    resume_skills = extract_skills(cleaned_resume)

    print("----- RESUME SKILLS -----")

    for skill in resume_skills:
        print(skill)


    # -------------------------------
    # Job
    # -------------------------------

    job_description = """
    We are looking for a Python Django Developer.
    Candidate should have knowledge of Python, Django,
    MySQL, HTML, CSS, JavaScript and REST API.
    """

    job_skills = """
    Python, Django, MySQL, HTML, CSS, JavaScript, REST API
    """

    required_skills = extract_job_skills(
        job_description,
        job_skills
    )

    print("\n----- JOB REQUIRED SKILLS -----")

    for skill in required_skills:
        print(skill)


    # -------------------------------
    # TF-IDF Vectorization
    # -------------------------------

    job_text = preprocess_text(
        job_description + " " + job_skills
    )

    vectorizer, vectors = create_tfidf_vectors(
        cleaned_resume,
        job_text
    )

    print("\n----- TF-IDF FEATURES -----")
    print(vectorizer.get_feature_names_out())

    print("\n----- TF-IDF VECTORS -----")
    print(vectors.toarray())

    # -------------------------------
    # Match Score
    # -------------------------------

    match_score = calculate_match_score(
        cleaned_resume,
        job_text
    )

    print("\n----- JOB MATCH SCORE -----")
    print(f"Resume matches this job by {match_score}%")

    # -------------------------------
    # AI Job Recommendations
    # -------------------------------

    jobs = [
        {
            "title": "Python Django Developer",
            "company": "ABC Technologies",
            "description": """
            Looking for a Python Django developer
            with knowledge of MySQL, HTML, CSS and JavaScript.
            """,
            "skills": """
            Python, Django, MySQL, HTML, CSS, JavaScript
            """
        },

        {
            "title": "Java Developer",
            "company": "XYZ Solutions",
            "description": """
            Looking for a Java developer with Spring Boot,
            Java, MySQL and REST API knowledge.
            """,
            "skills": """
            Java, Spring Boot, MySQL, REST API
            """
        },

        {
            "title": "Data Analyst",
            "company": "DataTech",
            "description": """
            Looking for a Data Analyst with Python,
            Pandas, NumPy, SQL and Machine Learning knowledge.
            """,
            "skills": """
            Python, Pandas, NumPy, SQL, Machine Learning
            """
        }
    ]

    recommendations = recommend_jobs(
        resume_text,
        jobs
    )

    print("\n----- AI JOB RECOMMENDATIONS -----")

    for job in recommendations:
        print(
            f"{job['title']} - "
            f"{job['company']} - "
            f"{job['score']}% Match"
        )

