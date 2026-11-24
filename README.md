<<<<<<< HEAD
# SmartHire – AI/ML-Based Job Matching & Recruitment Portal

## 🚀 Project Overview

SmartHire is a full-stack **AI/ML-based job matching and recruitment portal** built using **Python and Django**. It connects job seekers with recruiters and provides an AI-powered job matching system that analyzes resumes, compares them with job requirements, identifies skill gaps, and recommends relevant learning areas.

## ✨ Features

### 👤 User Authentication
- User registration and login
- Logout functionality
- Role-based access
- Separate Job Seeker and Recruiter profiles

### 💼 Job Management
- Recruiters can create, edit, and delete job postings
- View recruiter-created jobs
- Job seekers can browse available jobs
- Search jobs by title, company, and skills
- Filter jobs by location and job type
- Pagination for job listings

### 📄 Job Applications
- Apply for jobs
- Upload resume while applying
- Add a cover letter
- Prevent duplicate applications
- Track application status

### 📊 Dashboards

**Job Seeker Dashboard**
- Total applications
- Shortlisted applications
- Selected applications
- Profile management
- AI Career Match

**Recruiter Dashboard**
- Total jobs
- Total applications
- Shortlisted candidates
- Selected candidates
- Application management

### 🤖 AI Career Match

The AI module analyzes a user's resume and compares it with available jobs.

**AI Technologies:**
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity
- Skill Extraction
- Skill Gap Analysis
- Learning Recommendations

**AI System Provides:**
- AI Match Score
- Matched Skills
- Missing Skills
- Recommended Skills to Learn
- Jobs ranked according to resume similarity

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
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Django

### Database
- MySQL

### AI / Machine Learning
- Pandas
- NumPy
- Scikit-learn
- Machine Learning
- Natural Language Processing (NLP)
- TF-IDF
- Cosine Similarity

### Document Processing
- PyPDF2
- python-docx

### Development Tools
- Git
- GitHub
- Visual Studio Code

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

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/selvam004/Smart_Hire.git
```

### 2. Navigate to Project Directory

```bash
cd Smart_Hire
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install django pandas numpy scikit-learn nltk spacy PyPDF2 python-docx
```

Install any additional packages required by the project.

### 6. Configure the Database

Open:

```text
SmartHire/settings.py
```

Configure your MySQL database credentials.

Make sure the MySQL database exists before running migrations.

### 7. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## 🔑 User Roles

### Job Seeker

A Job Seeker can:
- Create an account
- Update profile
- Upload resume
- Search jobs
- Apply for jobs
- Track applications
- Use AI Career Match
- View matched and missing skills

### Recruiter

A Recruiter can:
- Create an account
- Create job postings
- Edit jobs
- Delete jobs
- View applications
- Update application status
- Shortlist candidates
- Select candidates

## 🤖 AI Technologies Explained

### 1. TF-IDF Vectorization

TF-IDF converts resume and job-description text into numerical vectors based on the importance of words.

### 2. Cosine Similarity

Cosine Similarity measures how similar a resume is to a job description.

The result is converted into an AI Match Score.

```text
Resume → TF-IDF Vector
Job    → TF-IDF Vector
             ↓
      Cosine Similarity
             ↓
        Match Score %
```

### 3. Skill Gap Analysis

The system compares candidate skills with the skills required by a job.

```text
Resume Skills
      ↓
Required Job Skills
      ↓
Matched Skills + Missing Skills
      ↓
Learning Recommendations
```

## 📈 Example AI Match Result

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

*Note: This is an illustrative example of an AI matching result.*

## 🔮 Future Improvements

- Advanced ML-based recommendation model
- Resume ranking for recruiters
- Email notifications
- Job alerts
- Advanced candidate filtering
- Interview scheduling
- Real-time notifications
- Production database integration
- Cloud deployment
- Improved NLP skill extraction
- Personalized career recommendations

## 👨‍💻 Author

**Thonnati Damaraselvam**

Aspiring Software Developer

- GitHub: [selvam004](https://github.com/selvam004)
- LinkedIn: [Thonnati Damaraselvam](https://www.linkedin.com/in/thonnati-damaraselvam18/)

## 📌 Project Highlights

- Full-Stack Web Application
- Role-Based Authentication
- CRUD Operations
- MySQL Database
- Job Search & Filtering
- Resume Upload
- Job Application System
- AI/ML Integration
- Natural Language Processing
- TF-IDF Vectorization
- Cosine Similarity
- Skill Gap Analysis
- Learning Recommendations
- Git & GitHub

## 📄 License

This project is developed for educational, portfolio, and demonstration purposes.
=======
# Smart_Hire
SmartHire is a Django-based recruitment portal where job seekers apply with resumes and recruiters manage postings and applicants. Its AI Career Match module uses NLP, TF-IDF and cosine similarity to score resumes against jobs and show matched skills, missing skills and learning recommendations.
>>>>>>> bf00c50911e589bf14119c38769e0f332c4560a4
