
# STUDIGENCE AI
### An AI-Powered All-in-One Student Learning and Academic Assistance Platform

<p align="center">
  <strong>Learn Smarter. Prepare Better. Grow Further.</strong>
</p>

<p align="center">
  <a href="https://studigence-ai.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Streamlit-red?style=for-the-badge&logo=streamlit" alt="Live Demo">
  </a>
  <a href="https://github.com/Habibah-04/STUDIGENCE_AI">
    <img src="https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github" alt="GitHub">
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite" alt="SQLite">
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google" alt="Gemini">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
</p>

---

## Table of Contents

- [About the Project](#about-the-project)
- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Key Features](#key-features)
- [Creative Studio](#creative-studio)
- [What Makes STUDIGENCE AI Different?](#what-makes-studigence-ai-different)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Gemini API Configuration](#gemini-api-configuration)
- [Deployment](#deployment)
- [Security and Data Management](#security-and-data-management)
- [Testing](#testing)
- [Current Limitations](#current-limitations)
- [Future Enhancements](#future-enhancements)
- [Project Information](#project-information)
- [Author](#author)

---

## About the Project

**STUDIGENCE AI** is an AI-powered student learning and academic assistance platform developed as an MCA project using Python and Streamlit.

The platform brings academic learning, examination preparation, study planning, performance tracking, career guidance and educational content creation into a unified web application.

Students frequently use multiple applications for notes, assignments, quizzes, revision, career preparation and learning assistance. Managing these activities separately can make the learning process fragmented and less organized.

STUDIGENCE AI aims to simplify this experience by providing students with a centralized digital learning environment.

The application combines:
- AI-powered academic assistance.
- Topic-based examination preparation.
- PDF-based learning support.
- Study planning and task management.
- Learning performance analysis.
- Career and resume assistance.
- Educational content generation.

**Target Users:** School students, college students, university students, competitive examination aspirants and lifelong learners.

---

## Problem Statement

Students often face difficulties managing different academic activities through separate digital platforms.

Some common challenges include:

1. Difficulty understanding complex academic concepts.
2. Lack of organized study and revision schedules.
3. Time-consuming preparation of notes and assignments.
4. Limited analysis of quiz performance and mistakes.
5. Difficulty identifying topics that require additional practice.
6. Lack of integrated academic and career preparation tools.
7. Dependence on multiple applications for everyday learning activities.

STUDIGENCE AI addresses these challenges through an integrated student assistance platform.

---

## Project Objectives

- Provide AI-assisted explanations of academic topics.
- Support students in understanding and revising concepts.
- Generate practice questions for examination preparation.
- Extract and process selectable text from PDF documents.
- Organize study tasks and deadlines.
- Maintain quiz history and learning performance records.
- Identify frequently incorrect answers for revision.
- Assist with career exploration and resume preparation.
- Generate educational PDFs, presentations and diagrams.
- Provide a centralized interface for academic productivity.

---

## Key Features

### 1. Dashboard

Provides an overview of student learning activities, tasks, quiz performance and progress.

### 2. AI Study Tutor

An AI-assisted learning environment that supports:
- Concept explanations.
- Level-based learning assistance.
- Examples and analogies.
- Programming explanations.
- Checking student understanding.
- Teach-back style feedback.

### 3. PDF Lab

Allows students to work with PDF study materials.

Features include:
- PDF text extraction.
- Content summarization.
- Practice-question generation.
- AI-assisted document understanding.

*Note: The current implementation extracts selectable PDF text.*

### 4. Exam and Quiz Center

Supports topic-based examination practice.

Features:
- Topic-based question generation.
- Multiple-choice questions.
- Automatic answer evaluation.
- Explanations and feedback.
- Quiz attempt history.

### 5. Study Planner

Helps students organize academic activities through:
- Study tasks.
- Priorities.
- Deadlines.
- Task status.
- Completion tracking.

### 6. Learning DNA

Analyzes recorded quiz performance to provide insights into learning progress and topic-wise performance.

### 7. Mistake DNA

Maintains records of incorrect quiz answers to help students identify concepts that need additional attention.

### 8. Memory and Revision

Supports revision management through recorded learning activities and a spaced-repetition-inspired revision workflow.

### 9. Career Intelligence

Provides AI-assisted career exploration, career roadmaps, skill suggestions and interview preparation guidance.

### 10. Resume Studio

Supports resume preparation through:
- Resume creation.
- Resume preview.
- Document export.
- AI-assisted resume feedback.

### 11. YouTube Learning Finder

Helps students discover educational resources by generating focused YouTube search links for selected topics.

### 12. Notes and Assignment Studio

Provides facilities for organizing study notes and generating structured assignment content.

### 13. Analytics

Displays learning and productivity information based on recorded application activities.

### 14. Settings and Account Management

Supports account-related application settings and user preferences.

### 15. Additional Capability: Focus Tracking

The application includes focus-session tracking functionality to record study activity and support productivity analysis.

---

## Creative Studio

Creative Studio provides educational content creation utilities.

| Feature | Description |
|---|---|
| Image-to-PDF Converter | Combines supported images into a PDF document. |
| AI Topic Diagram Generator | Generates educational diagrams with downloadable PNG and Mermaid source. |
| Study PDF Generator | Creates formatted educational PDF documents from prompts. |
| PowerPoint Generator | Creates educational presentations from user prompts. |
| Image Notes Assistant | Uses a vision-capable Gemini model to explain or simplify uploaded study-note images. |

---

## What Makes STUDIGENCE AI Different?

### 1. Integrated Learning Environment

Combines academic assistance, examination preparation, planning and career development in one application.

### 2. Interactive Learning Approach

Encourages students to explain concepts in their own words and evaluate their understanding with AI assistance.

### 3. Learning Performance Tracking

Uses recorded quiz attempts and mistakes to help students identify areas requiring improvement.

### 4. Educational Content Creation

Provides tools for generating study PDFs, presentations and topic diagrams.

### 5. User-Based Data Management

Maintains individual student accounts and associates learning activities with the corresponding user.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application framework |
| SQLite | Relational database |
| Google Gemini API | AI-assisted functionality |
| google-genai | Gemini API integration |
| Pandas | Data processing |
| PyMuPDF | PDF text extraction |
| Pillow | Image processing |
| ReportLab | PDF generation |
| python-pptx | PowerPoint generation |
| python-docx | Word document generation |
| Matplotlib | Diagram generation |
| Plotly | Interactive visualizations |
| Requests | HTTP requests |
| python-dotenv | Environment variable management |
| Pytest | Automated testing |

---

## System Architecture

STUDIGENCE AI follows a modular application architecture.

```text
             STUDENT / USER
                   |
                   v
          STREAMLIT INTERFACE
                   |
                   v
          APPLICATION MODULES
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
   AI SERVICES  DATABASE   DOCUMENT TOOLS
       |           |           |
       v           v           v
  GEMINI API    SQLITE     PDF / PPT / DOCX
       |           |           |
       +-----------+-----------+
                   |
                   v
          LEARNING OUTPUTS
```

### Architecture Components

1. **Presentation Layer:** Streamlit interface for user interaction.
2. **Application Layer:** Handles academic modules and application workflows.
3. **Database Layer:** SQLite stores user accounts and learning records.
4. **AI Integration Layer:** Connects AI-dependent features with Google Gemini.
5. **Utility Layer:** Supports PDF processing, image handling, document generation and visualizations.

---

## Project Structure

```text
STUDIGENCE_AI/
│
├── app.py
│
├── src/
│   ├── db.py
│   ├── ai.py
│   ├── advanced.py
│   ├── pages.py
│   ├── content.py
│   ├── ui.py
│   ├── focus_tracker.py
│   └── creative_studio.py
│
├── pages/
│
├── assets/
│
├── data/
│
├── tests/
│
├── .streamlit/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pytest.ini
├── run_windows.bat
├── run_mac_linux.sh
│
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Web browser.
- Internet connection for AI-powered features.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Habibah-04/STUDIGENCE_AI.git
```

### Step 2: Open the Project Directory

```bash
cd STUDIGENCE_AI
```

### Step 3: Create a Virtual Environment

**Windows:**

```bash
py -3.11 -m venv .venv
```

**Linux/macOS:**

```bash
python3 -m venv .venv
```

### Step 4: Activate the Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If activation is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Configure the API

Follow the [Gemini API Configuration](#gemini-api-configuration) section.

### Step 7: Run the Application

```bash
streamlit run app.py
```

Open the URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## Gemini API Configuration

STUDIGENCE AI uses Google's Gemini API for AI-assisted learning and content generation.

### Step 1: Generate an API Key

Visit:

https://aistudio.google.com/apikey

Create an API key.

### Step 2: Create a .env File

Create a file named `.env` in the root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Use the model identifier supported by your current AI integration and configuration.

### Step 3: Restart the Application

```bash
streamlit run app.py
```

**Important Security Guidelines:**

- Never upload `.env` to GitHub.
- Never share your API key publicly.
- Do not hardcode API keys in Python files.
- Use Streamlit Secrets for cloud deployment.
- Gemini API availability and usage are subject to Google's quota and billing policies.

---

## Deployment

The application can be deployed using Streamlit Community Cloud.

### Deployment Steps

1. Push the project to GitHub.
2. Visit https://share.streamlit.io/
3. Sign in with GitHub.
4. Select **Create App**.
5. Select repository: `Habibah-04/STUDIGENCE_AI`.
6. Choose branch: `main`.
7. Set the main file path to `app.py`.
8. Configure the required secrets.
9. Deploy the application.

### Streamlit Secrets

In the application's Advanced Settings / Secrets section, configure:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
GEMINI_MODEL = "your_supported_gemini_model"
```

Use the same model identifier configured for your application.

### Live Application

https://studigence-ai.streamlit.app/

**Deployment Note:** The current application uses SQLite. Streamlit Community Cloud storage should not be treated as durable persistent storage. For a production multi-user deployment, consider managed PostgreSQL and private document storage.

---

## Security and Data Management

The project includes security and data-management practices such as:

- Password hashing using PBKDF2-HMAC-SHA256 with individual salts.
- User-specific database operations.
- Environment-based API configuration.
- Separation of application logic and database operations.
- Configurable SQLite database path through `STUDIGENCE_DB_PATH`.

For production deployment, additional security testing, session protection, access controls and managed database infrastructure are recommended.

---

## Testing

The repository includes a `tests/` directory and uses Pytest.

Run the test suite:

```bash
pytest -v
```

Test results should be reported only after executing the tests in the current project environment.

---

## Current Limitations

STUDIGENCE AI is an academic software prototype.

Some current implementation boundaries include:

- Learning DNA uses recorded quiz performance rather than a separately trained predictive machine learning model.
- PDF Lab does not currently provide OCR for scanned documents.
- YouTube Learning Finder generates search links rather than independently verifying and ranking videos.
- Focus tracking records study-session activity; it does not perform full device or website monitoring.
- AI-generated responses may contain inaccuracies and should be verified using reliable academic resources.
- AI-dependent features require a valid Gemini API configuration and internet connectivity.
- Production-grade vector-based RAG, live job scraping, institutional integrations and proctored examinations are outside the current implementation scope.

---

## Future Enhancements

Potential future improvements include:

- Retrieval-Augmented Generation (RAG) for uploaded academic documents.
- OCR support for scanned PDFs and handwritten notes.
- Multilingual AI tutoring.
- Personalized learning recommendations.
- Advanced performance analytics.
- Cloud database integration.
- Mobile application development.
- Institutional LMS integration.
- Collaborative study groups.
- Improved document management and security.
- More advanced career and skill assessment tools.

---

## Project Information

| Field | Details |
|---|---|
| Project Name | STUDIGENCE AI |
| Project Title | An AI-Powered All-in-One Student Learning and Academic Assistance Platform |
| Project Type | MCA Project |
| Student | Habibah Qamar |
| Course | Master of Computer Applications (MCA) |
| Institute | KIPM – College of Management, GIDA, Gorakhpur |
| University | Dr. A.P.J. Abdul Kalam Technical University, Lucknow |
| Academic Session | 2026–2027 |
| Project Guide | Mr. Hrishikesh Tripathi |

---

## Author

**Habibah Qamar**

- GitHub: https://github.com/Habibah-04
- Portfolio: https://myportfolio-auif.onrender.com
- Project Repository: https://github.com/Habibah-04/STUDIGENCE_AI

---

## Acknowledgement

STUDIGENCE AI has been developed using Python, Streamlit, SQLite, Google Gemini API and several open-source technologies.

Special thanks to the developers, contributors and communities behind these technologies for their documentation, tools and resources.

---

<p align="center">
  <strong>STUDIGENCE AI</strong>
  <br>
  Learn Smarter. Prepare Better. Grow Further.
</p>
