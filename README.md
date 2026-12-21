
# STUDIGENCE AI
### An AI-Powered All-in-One Student Learning and Academic Assistance Platform

<p align="center">
  <strong>Learn Smarter. Prepare Better. Grow Further.</strong>
</p>

<p align="center">
  <a href="https://studigence-ai.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Open_App-success?style=for-the-badge&logo=streamlit" alt="Live Demo">
  </a>
  <a href="https://github.com/Habibah-04/STUDIGENCE_AI">
    <img src="https://img.shields.io/badge/GitHub-View_Repository-black?style=for-the-badge&logo=github" alt="GitHub Repository">
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite" />
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google" />
</p>

---


## About the Project

**STUDIGENCE AI** is an AI-powered student learning and academic assistance platform that I developed as part of my Master of Computer Applications (MCA) project.

The idea behind this project was to bring different academic activities into one integrated platform rather than requiring students to switch between multiple applications for learning, examination preparation, note-making, revision, study planning and career development.

I developed STUDIGENCE AI using Python and Streamlit, integrating Google Gemini AI for intelligent academic assistance and SQLite for structured user-data management.

The platform is designed to support students from school to university level, as well as competitive examination aspirants and lifelong learners.

My objective was to create a practical, interactive and user-friendly learning environment that combines AI assistance with everyday student productivity tools.

## Problem Statement

Students often depend on multiple platforms for their academic activities. Managing learning resources, preparing assignments, revising concepts, tracking performance and exploring career opportunities separately can make the learning process fragmented.

Through STUDIGENCE AI, I aimed to address these challenges by developing a centralized platform that brings academic assistance, examination preparation, productivity management and career-related tools together.

## Project Objectives

- To develop an integrated AI-powered learning platform.
- To simplify complex academic concepts through AI assistance.
- To support topic-based examination preparation.
- To make PDF-based learning and revision easier.
- To organize study tasks and academic activities.
- To analyze quiz performance and learning mistakes.
- To assist students with resume preparation and career exploration.
- To provide tools for generating educational content.
- To create a personalized and organized student learning experience.

---

## Features and Modules

### 1. Dashboard
A centralized dashboard providing an overview of student activities, learning progress, tasks and academic performance.

### 2. AI Study Tutor
An interactive AI-powered learning assistant that helps students understand academic concepts through:
- Topic explanations.
- Level-based learning assistance.
- Examples and analogies.
- Programming explanations.
- Understanding checks.
- Teach-back style feedback.

### 3. PDF Lab
A document-based learning module that supports:
- PDF text extraction.
- Content summarization.
- AI-generated practice questions.
- Learning assistance based on uploaded documents.

### 4. Exam and Quiz Center
An examination preparation module that supports:
- Topic-based question generation.
- Multiple-choice questions.
- Automatic answer evaluation.
- Answer explanations.
- Quiz performance records.

### 5. Study Planner
A productivity module designed to help students organize their academic activities through tasks, priorities, deadlines and completion tracking.

### 6. Learning DNA
A learning-performance analysis feature that uses recorded quiz attempts to provide insights into student performance.

### 7. Mistake DNA
Maintains records of incorrect quiz answers to help students identify concepts that require additional practice and revision.

### 8. Memory and Revision
Supports the organization of learning and revision activities through saved revision records and a spaced-repetition-inspired workflow.

### 9. Career Intelligence
Provides AI-assisted career exploration, learning roadmaps, skill suggestions and interview preparation guidance.

### 10. Resume Studio
A resume assistance module that supports resume creation, document generation, preview and AI-assisted feedback.

### 11. YouTube Learning Finder
Helps students discover relevant educational resources through topic-specific YouTube search links.

### 12. Notes and Assignment Studio
Provides tools for managing study notes and generating structured academic assignment content.

### 13. Analytics
Presents information about recorded learning activities and productivity to help students understand their progress.

### 14. Account Management
Supports student registration, authentication and individual account-related data management.

### 15. Additional Capability: Focus Tracking
Includes focus-session tracking functionality to record study activity and support productivity analysis.

---

## Creative Studio

One of the additional components I developed is **Creative Studio**, which brings educational content creation utilities into the platform.

| Tool | Functionality |
|---|---|
| Image-to-PDF Converter | Converts supported images into PDF documents. |
| AI Topic Diagram Generator | Generates educational diagrams with downloadable PNG and Mermaid source. |
| Study PDF Generator | Creates formatted educational PDFs from user prompts. |
| PowerPoint Generator | Generates educational presentations from prompts. |
| Image Notes Assistant | Uses AI-based image understanding to explain and simplify uploaded study notes. |

---

## Technology Stack

I used the following technologies and libraries during development:

| Technology | Implementation |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| SQLite | Database management |
| Google Gemini API | AI-powered functionality |
| google-genai | Gemini API integration |
| Pandas | Data processing |
| PyMuPDF | PDF text extraction |
| Pillow | Image processing |
| ReportLab | PDF generation |
| python-pptx | PowerPoint generation |
| python-docx | Word document generation |
| Matplotlib | Diagram generation |
| Plotly | Data visualization |
| Requests | HTTP requests |
| python-dotenv | Environment configuration |
| Pytest | Application testing |

---

## System Architecture

STUDIGENCE AI follows a modular application architecture that separates the user interface, application functionality, AI services, database operations and document-processing utilities.

```text
                 STUDENT
                    |
                    v
             STREAMLIT UI
                    |
                    v
           APPLICATION MODULES
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
     AI LAYER   DATABASE    UTILITIES
        |           |           |
        v           v           v
   GEMINI API    SQLITE    PDF / PPT / DOCX
        |           |           |
        +-----------+-----------+
                    |
                    v
             LEARNING OUTPUTS
```

### Architecture Overview

- **Presentation Layer:** Streamlit-based user interface.
- **Application Layer:** Handles learning modules and application workflows.
- **AI Layer:** Integrates Google Gemini for AI-assisted functionality.
- **Database Layer:** Stores user accounts and individual learning records.
- **Utility Layer:** Handles document generation, PDF processing, image operations and visualizations.

---

## Project Structure

```text
STUDIGENCE_AI/
│
├── app.py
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
├── assets/
├── data/
├── tests/
├── .streamlit/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pytest.ini
├── run_windows.bat
├── run_mac_linux.sh
└── README.md
```

## Installation and Execution

STUDIGENCE AI is developed using Python and Streamlit.

The application can be run locally using the following commands:

```bash
git clone https://github.com/Habibah-04/STUDIGENCE_AI.git

cd STUDIGENCE_AI

python -m venv .venv
```

Activate the virtual environment and install the project dependencies:

```bash
pip install -r requirements.txt
```

Configure the required Gemini API credentials using environment variables or Streamlit Secrets.

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_supported_model
```

Run the application:

```bash
streamlit run app.py
```

The application runs locally at:

`http://localhost:8501`

## AI Integration

I integrated Google's Gemini API to provide intelligent academic assistance and content generation capabilities.

The AI integration supports functionality such as:

- Academic concept explanations.
- Study-content generation.
- Topic-based question generation.
- Resume feedback.
- Learning assistance.
- Image-based study-note understanding.

AI functionality is optional for local application operations that do not require external AI services. AI-dependent features require valid API configuration and internet connectivity.

## Database and Security

SQLite is used as the relational database for storing application data.

The database manages user accounts and associated learning information, including tasks, quiz attempts, mistakes, documents, notes and other recorded activities.

Security-related implementation includes:

- PBKDF2-HMAC-SHA256 password hashing.
- Individual password salts.
- User-specific database operations.
- Environment-based API credential management.
- Configurable database location through `STUDIGENCE_DB_PATH`.

The current SQLite implementation is intended for a local demonstration or single-instance prototype.

## Testing

The project includes a test suite using Pytest.

The tests can be executed with:

```bash
pytest -v
```

## Current Limitations

Although STUDIGENCE AI integrates multiple academic utilities, certain functionalities have defined implementation boundaries:

- PDF Lab currently supports selectable-text extraction rather than OCR for scanned PDFs.
- Learning DNA analyzes recorded quiz performance and is not a predictive machine learning model.
- Skill assessment is not based on automated industry-wide skill verification.
- YouTube Learning Finder generates search links without independently verifying or ranking videos.
- Focus tracking records study activity rather than monitoring the complete device.
- AI-generated responses may require academic verification.
- Advanced production-grade RAG, live job scraping, institutional integrations and proctored examinations are outside the current implementation scope.

## Future Enhancements

I plan to explore the following improvements in future versions:

- Retrieval-Augmented Generation (RAG) for uploaded study materials.
- OCR support for scanned PDFs and handwritten notes.
- Multilingual AI tutoring.
- More advanced personalized learning recommendations.
- Improved learning analytics.
- Cloud database integration.
- Mobile application support.
- Institutional LMS integration.
- Collaborative learning functionality.
- Enhanced career and skill assessment tools.

---

## Application Screenshots

Application screenshots (SAI1.png to SAI61.png) are available in the `assets/` folder of this repository.

---

## Project Information

| Detail | Information |
|---|---|
| Project Name | STUDIGENCE AI |
| Project Title | An AI-Powered All-in-One Student Learning and Academic Assistance Platform |
| Project Type | MCA Project |
| Developed By | Habibah Qamar |
| Course | Master of Computer Applications (MCA) |
| Institute | KIPM – College of Management, GIDA, Gorakhpur |
| University | Dr. A.P.J. Abdul Kalam Technical University, Lucknow |
| Academic Session | 2026–2027 |
| Project Guide | Mr. Hrishikesh Tripathi |

## Author

**Habibah Qamar**

- GitHub: [Habibah-04](https://github.com/Habibah-04)
- Portfolio: [My Portfolio](https://myportfolio-auif.onrender.com)
- Project Repository: [STUDIGENCE AI Repo](https://github.com/Habibah-04/STUDIGENCE_AI)
- Live Website: [STUDIGENCE AI Live](https://studigence-ai.streamlit.app)

---

## Acknowledgement

I developed STUDIGENCE AI with the objective of creating a unified digital learning environment that makes academic assistance and student productivity more accessible.

This project provided me with practical experience in Python application development, database management, AI integration, document processing and interactive web application development.

---

<p align="center">
  <strong>STUDIGENCE AI</strong><br>
  Learn Smarter. Prepare Better. Grow Further.
</p>
