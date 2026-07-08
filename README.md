# AI Content Guidelines Checker

An AI-powered content moderation pipeline built with **LangGraph** and **LangChain** that analyzes text for multiple content safety dimensions in parallel.

This project demonstrates how to build a multi-agent workflow where independent AI agents evaluate different aspects of user-generated content simultaneously.

## Features

- Parallel execution using LangGraph
- Fan-Out / Fan-In workflow architecture
- AI-powered content moderation
- State management with reducers
- Modular node-based design
- Easy to extend with additional moderation agents

## Current Safety Checks

The project currently evaluates:

- Toxicity & Hate Speech
- Copyright & Originality Risk
- Cultural & Regional Sensitivity

Each analyzer returns a score between **0–100**.

Example:

```text
{
    "toxicity_level": 78,
    "copyright_risk": 42,
    "cultural_insensitivity": 15
}
```

---

# Workflow

```
                    Input Text
                        │
                        ▼
              ┌──────────────────┐
              │   LangGraph App  │
              └──────────────────┘
                        │
         ┌──────────────┼──────────────┐
         │              │              │
         ▼              ▼              ▼
  Toxicity Node   Copyright Node   Cultural Node
         │              │              │
         └──────────────┼──────────────┘
                        │
                        ▼
             Merge Results (Reducer)
                        │
                        ▼
                 Final Safety Scores
```

---

# Tech Stack

- Python
- LangGraph
- LangChain
- Groq API
- Llama 3.3 70B Versatile
- dotenv

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI-Content-Guidelines-Checker.git

cd AI-Content-Guidelines-Checker
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key_here
```

Run

```bash
python main.py
```

---

# Project Structure

```
AI-Content-Guidelines-Checker/
│
├── main.py
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Architecture

The application uses **LangGraph's parallel execution model**.

Each moderation agent works independently while sharing the same state.

Reducers merge outputs from multiple branches without overwriting previous values.

```python
Input
    │
    ▼
State
    │
 ┌──┼──────────┐
 │  │          │
 ▼  ▼          ▼
Agent1 Agent2 Agent3
 │    │         │
 └────┼─────────┘
      ▼
Reducer
      ▼
Final State
```

---

# Example Output

```text
[Branch 1] Analyzing Toxicity...

[Branch 2] Analyzing Copyright...

[Branch 3] Analyzing Cultural Sensitivity...

{
    "toxicity_level": 81,
    "copyright_risk": 35,
    "cultural_insensitivity": 18
}
```

---

# Future Improvements

- Violence Detection
- NSFW Detection
- Misinformation Detection
- Political Content Detection
- Brand Safety Analysis
- Scam Detection
- Medical Advice Detection
- Financial Advice Detection
- PII Detection
- Hallucination Detection
- AI-generated Content Detection
- Multi-language Support
- JSON Structured Output
- Streamlit Dashboard
- REST API
- Batch Processing
- PDF & Document Analysis
- YouTube Script Safety Checker
- Instagram Caption Safety Checker

---

# Why LangGraph?

This project demonstrates:

- Parallel AI workflows
- Shared state management
- Reducers
- Fan-Out/Fan-In architecture
- Modular agent pipelines
- Scalable multi-agent systems

It serves as a beginner-friendly example of building production-style AI orchestration using LangGraph.

---

# License

MIT License

Feel free to use, modify, and contribute.
