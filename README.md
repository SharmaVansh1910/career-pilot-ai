# 🚀 Career Pilot AI

> AI-powered Resume Analyzer, Skill Gap Detector, Interview Coach & Cover Letter Generator.

---

## 🔥 Overview

Career Pilot AI is an intelligent career assistant that helps candidates:

- 📄 Analyze resumes against job descriptions  
- 🎯 Generate ATS-style match score  
- 🧠 Detect skill gaps  
- 📚 Provide learning roadmap  
- 🎤 Generate interview questions with tips  
- ✉️ Create personalized cover letters  

Built using **LangGraph + Gemini + Streamlit**, it simulates a real-world AI recruiter workflow.

---

## ✨ Features

### 📊 Resume Matching
- Resume vs Job Description analysis
- Match score (0–100)
- AI-generated summary

### 🎯 Skill Gap Analysis
- Missing skills detection
- Priority-based learning roadmap
- Skill improvement suggestions

### 🎤 Interview Preparation
- Role-specific questions
- Category-based classification
- Answer tips from AI

### ✉️ Cover Letter Generator
- Personalized cover letter
- Editable output
- Job-specific tone adaptation

---

## 🧠 System Architecture
Resume PDF
↓
Text Extraction (PyPDF)
↓
Resume Parser Agent
↓
JD Analyzer Agent
↓
Match Scoring Agent
↓
Skill Gap Agent
↓
Interview Agent
↓
Cover Letter Agent
↓
Final Output → Streamlit UI


---

## 🛠️ Tech Stack

- Python 🐍  
- Streamlit 🎈  
- LangGraph 🧠  
- Google Gemini API 🤖  
- PyPDF 📄  
- TypedDict State Management 🔗  

---

## 📁 Project Structure


career-pilot-ai/
│
├── ui/
│ └── app.py
│
├── graph/
│ └── career_graph.py
│
├── agents/
│ ├── resume_parser.py
│ ├── jd_analyzer.py
│ ├── match_agent.py
│ ├── skill_gap_agent.py
│ ├── interview_agent.py
│ └── cover_letter_agent.py
│
├── core/
│ └── state.py
│
├── requirements.txt
└── README.md


---

## 🚀 Run Locally

```bash
git clone https://github.com/SharmaVansh1910/career-pilot-ai.git
cd career-pilot-ai
pip install -r requirements.txt
streamlit run ui/app.py

---

## 🔐 Environment Variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_api_key_here

---

## 💡 Why This Project is Special
- 🧠 Built using a **real Agent-based AI architecture (LangGraph)** instead of simple prompt-response LLM calls  
- 🔄 Implements a **multi-step reasoning pipeline** (Resume → JD → Matching → Skill Gap → Interview → Cover Letter)  
- 🎯 Works like a **mini AI Recruiter system** that evaluates candidates end-to-end  
- 📊 Produces **structured and explainable outputs** (score, skills, recommendations) instead of raw text  
- 🧩 Fully **modular agent design**, where each AI agent has a specific responsibility  
- 🚀 Designed with a **production-style workflow**, making it scalable and extensible for real-world use cases  
- 🧠 Demonstrates practical use of **stateful AI systems (TypedDict + LangGraph state management)** 
> This is not just a chatbot — it is a complete **AI decision-making pipeline system**.

---

## ⚙️ Real Agent-Based AI Pipeline
This project is built using a **true multi-agent AI system** powered by LangGraph.
Instead of a single LLM call, the system uses multiple specialized agents working in a controlled workflow:
- 📄 **Resume Parser Agent** → Extracts structured information from resume (skills, experience, education)  
- 📌 **JD Analyzer Agent** → Understands job description requirements and expectations  
- 📊 **Match Agent** → Compares resume and JD to generate a match score  
- 🎯 **Skill Gap Agent** → Identifies missing skills and suggests improvement roadmap  
- 🎤 **Interview Agent** → Generates role-specific interview questions with tips  
- ✉️ **Cover Letter Agent** → Creates a personalized, job-specific cover letter  

---

### 🔁 Workflow Execution
All agents are connected using a **LangGraph state-driven pipeline**, where output of one agent becomes input for the next:
Resume → JD → Match Score → Skill Gap → Interview Prep → Cover Letter

---

### 🧠 Key Idea
Each agent is responsible for a **single focused task**, making the system:
- More accurate  
- More modular  
- Easier to debug and extend  
- Closely aligned with real-world AI workflow design  
> This architecture mimics how a real AI-powered career assistant or recruiter system would operate in production.

---

## 🚀 Future Improvements
- 📄 Add **PDF Report Generator** for complete downloadable analysis (ATS score + skills + feedback)  
- 🧠 Build a **Resume Improvement Engine** that rewrites weak sections automatically  
- 🔁 Add **Multi-Job Comparison Mode** to compare one resume against multiple job descriptions  
- 📊 Integrate **Data Visualization Dashboard** (skill radar chart, match breakdown graph)  
- 🧬 Add **Vector Database Memory (FAISS / ChromaDB)** for smarter context-aware suggestions  
- 🌐 Convert into a **SaaS product with authentication & user accounts**  
- 📱 Improve **mobile responsiveness and UI/UX polish**  
- 🤝 Add integrations with **LinkedIn / job portals for direct applications**  
- ⚡ Optimize pipeline for **faster agent execution and caching of results**

---

## 👨‍💻 Author
**Vansh Sharma**  
- 🧠 AI & Full Stack Developer  
- 🚀 Passionate about building real-world AI systems and agentic workflows  
- 💡 Focused on LangGraph, LLM applications, and production-ready AI tools  
- 🔗 GitHub: https://github.com/SharmaVansh1910  
> “I enjoy turning complex AI systems into simple, usable products.”

---

## ⭐ Support
If you like this project, please support it:
- ⭐ Star this repository on GitHub  
- 🍴 Fork the project and build your own version  
- 📢 Share it with friends, developers, and recruiters  
- 💼 Add it to your portfolio or resume  
- 🧠 Use it as inspiration for building agent-based AI systems  
> Your support motivates further improvements and new AI projects 🚀
