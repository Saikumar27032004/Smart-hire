# SmartHire – AI/ML Based Job Matching & Recruitment Portal

SmartHire is a full-stack **AI/ML-based job matching and recruitment portal** built using **Python and Django**. It connects job seekers with recruiters and provides an AI-powered job matching system that analyzes resumes, compares them with job requirements, identifies skill gaps, and recommends relevant learning areas.

## 🚀 Features

### 👤 User Authentication

* User registration and login
* Logout functionality
* Role-based access
* Separate **Job Seeker** and **Recruiter** profiles

### 💼 Job Management

* Recruiters can create jobs
* Edit and delete job postings
* View recruiter-created jobs
* Job seekers can browse available jobs
* Search jobs by title, company, and skills
* Filter jobs by location and job type
* Pagination for job listings

### 📄 Job Applications

* Apply for jobs
* Upload resume while applying
* Add a cover letter
* Prevent duplicate applications
* Track application status

### 📊 Dashboards

**Job Seeker Dashboard**

* Total applications
* Shortlisted applications
* Selected applications
* Profile management
* AI Career Match

**Recruiter Dashboard**

* Total jobs
* Total applications
* Shortlisted candidates
* Selected candidates
* Application management

### 🤖 AI Career Match

The AI module analyzes a user's resume and compares it with available jobs.

It uses:

* **NLP (Natural Language Processing)**
* **TF-IDF Vectorization**
* **Cosine Similarity**
* Skill extraction
* Skill-gap analysis
* Learning recommendations

The system provides:

* AI Match Score
* Matched Skills
* Missing Skills
* Recommended Skills to Learn
* Jobs ranked according to resume similarity

## 🧠 AI/ML Workflow

```text
Resume Upload
      ↓
Resume Text Extraction
      ↓
NLP Text Preprocessing
      ↓
Skill Extraction
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
AI Match Score
      ↓
Skill Gap Analysis
      ↓
Learning Recommendations
```

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Django

### Database

* MySQL

### AI / ML

* Pandas
* NumPy
* Scikit-learn
* Machine Learning
* NLP
* TF-IDF
* Cosine Similarity

### Document Processing

* PyPDF2
* python-docx

### Development Tools

* Git
* GitHub
* VS Code

## 📁 Project Structure

```text
SmartHire/
│
├── SmartHire/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── accounts/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── jobs/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── applications/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── ai/
│   ├── __init__.py
│   └── nlp_utils.py
│
├── templates/
│   ├── accounts/
│   ├── jobs/
│   ├── applications/
│   └── ai/
│
├── static/
│   ├── css/
│   └── js/
│
├── media/
│   └── resumes/
│
├── manage.py
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/GDurgaprasad26/SmartHire.git
```

### 2. Open the project

```bash
cd SmartHire
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install django pandas numpy scikit-learn nltk spacy PyPDF2 python-docx
```

### 6. Configure the database

Update the database configuration in:

```text
SmartHire/settings.py
```

Configure your MySQL database credentials.

### 7. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create an admin user

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## 🔑 User Roles

### Job Seeker

A Job Seeker can:

* Create an account
* Update profile
* Upload resume
* Search jobs
* Apply for jobs
* Track applications
* Use AI Career Match
* View matched and missing skills

### Recruiter

A Recruiter can:

* Create an account
* Create job postings
* Edit jobs
* Delete jobs
* View applications
* Update application status
* Shortlist candidates
* Select candidates

## 🤖 AI Technologies

### TF-IDF

TF-IDF converts resume and job-description text into numerical vectors based on the importance of words.

### Cosine Similarity

Cosine similarity measures how similar the resume is to the job description.

The result is converted into an **AI Match Score**.

```text
Resume → TF-IDF Vector
Job    → TF-IDF Vector
             ↓
     Cosine Similarity
             ↓
       Match Score %
```

### Skill Gap Analysis

The system compares:

```text
Resume Skills
      ↓
Required Job Skills
      ↓
Matched Skills + Missing Skills
```

The missing skills are then used to generate learning recommendations.

## 📈 Example

```text
Job: Python Django Developer
Company: Tech Solutions

AI Match Score: 100%

Matched Skills:
✓ Python
✓ Django
✓ MySQL
✓ REST API
✓ HTML
✓ CSS
✓ JavaScript
✓ Pandas
✓ NumPy
✓ Machine Learning
✓ NLP
✓ Git
✓ GitHub

Missing Skills:
None

Recommended Skills:
No additional skills to learn!
```

## 🔮 Future Improvements

* Advanced ML-based recommendation model
* Resume ranking for recruiters
* Email notifications
* Job alerts
* Advanced candidate filtering
* Interview scheduling
* Real-time notifications
* Deployment with production database
* Cloud deployment
* Improved NLP skill extraction
* Personalized career recommendations

## 👨‍💻 Author

**Gadiparthi Durga Prasad**

Aspiring Software Developer

* GitHub: `github.com/GDurgaprasad26`
* LinkedIn: `linkedin.com/in/gadiparthi-durga-prasad-330411264`

## 📌 Project Highlights

```text
✓ Full-Stack Web Application
✓ Role-Based Authentication
✓ CRUD Operations
✓ MySQL Database
✓ Job Search & Filtering
✓ Resume Upload
✓ Job Application System
✓ AI/ML Integration
✓ NLP
✓ TF-IDF
✓ Cosine Similarity
✓ Skill Gap Analysis
✓ Learning Recommendations
✓ Git & GitHub
```

## 📄 License

This project is developed for educational, portfolio, and demonstration purposes.
