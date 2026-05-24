# 🎯 AI Interview Assistant

> A professional AI-powered mock interview platform built with **Streamlit** and **Google Gemini**.  
> Generate tailored technical questions, practice your answers, and receive instant AI-driven feedback — all in your browser.

---

## 📋 Table of Contents

1. [Features](#features)
2. [Project Structure](#project-structure)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Gemini API Setup](#gemini-api-setup)
6. [Running the App](#running-the-app)
7. [Deployment (Streamlit Cloud)](#deployment-streamlit-cloud)
8. [How It Works](#how-it-works)
9. [Troubleshooting](#troubleshooting)
10. [Contributing](#contributing)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎯 **Smart Question Generation** | Generates 5 role-specific technical questions tailored to your skills |
| 🧠 **AI Evaluation** | Gemini AI scores your answers (0–10) with structured feedback |
| 💪 **Strengths Analysis** | Highlights what you did well |
| ⚠️ **Weakness Detection** | Identifies knowledge gaps clearly |
| 🚀 **Improvement Suggestions** | Gives actionable advice to level up |
| 🎨 **Modern Dark UI** | Professional glassmorphism design with smooth animations |
| 🔒 **Secure** | API keys stored in `.env` — never hard-coded |
| ✅ **Input Validation** | Friendly error messages for empty fields or API issues |

---

## 📁 Project Structure

```
AI-INTERVIEW-ASSISTANT/
│
├── app.py              ← Main Streamlit application (all-in-one)
├── requirements.txt    ← Python dependencies
├── .env.example        ← Template for environment variables
├── .env                ← Your actual secrets (NOT committed to git)
├── .gitignore          ← Files excluded from version control
└── README.md           ← This file
```

---

## 🔧 Prerequisites

Make sure you have the following installed:

- **Python 3.10 or higher** → [Download](https://www.python.org/downloads/)
- **pip** (comes bundled with Python)
- A free **Google Gemini API key** (see setup below)

Verify your Python version:
```bash
python --version
```

---

## 🚀 Installation

### Step 1 – Clone or Download the Project

```bash
# Option A: Clone via Git
git clone https://github.com/your-username/AI-INTERVIEW-ASSISTANT.git
cd AI-INTERVIEW-ASSISTANT

# Option B: Download ZIP and extract, then open a terminal in the folder
```

### Step 2 – Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Gemini API Setup

1. **Visit** [Google AI Studio](https://aistudio.google.com/app/apikey)
2. **Sign in** with your Google account
3. **Click** "Create API Key" and copy it
4. **Create your `.env` file** in the project root:

```bash
# Windows (Command Prompt)
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

5. **Open `.env`** in any text editor and replace the placeholder:

```env
GEMINI_API_KEY=AIzaSy...your_actual_key_here...
```

> ⚠️ **Important:** Never share your `.env` file or commit it to GitHub.  
> The `.gitignore` is already configured to exclude it.

---

## ▶️ Running the App

```bash
streamlit run app.py
```

The app will open automatically at **http://localhost:8501** in your default browser.

### Running with a custom port

```bash
streamlit run app.py --server.port 8080
```

---

## ☁️ Deployment (Streamlit Cloud)

Deploy for free on [Streamlit Community Cloud](https://share.streamlit.io):

### Step 1 – Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit – AI Interview Assistant"
git remote add origin https://github.com/your-username/AI-INTERVIEW-ASSISTANT.git
git push -u origin main
```

> Make sure `.env` is **not** committed (it's in `.gitignore`).

### Step 2 – Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
2. Click **"New app"**
3. Select your repository and set **Main file path** to `app.py`
4. Click **"Advanced settings"** → **"Secrets"**
5. Add your secret:
   ```toml
   GEMINI_API_KEY = "your_gemini_api_key_here"
   ```
6. Click **"Deploy!"**

---

## 🔄 How It Works

```
User Input (Name + Role + Skills)
         │
         ▼
  [Generate Questions]
         │
         ▼
  Gemini AI creates 5 tailored technical questions
         │
         ▼
  User types answers in text areas
         │
         ▼
  [Evaluate Answers]
         │
         ▼
  Gemini AI analyses answers and returns:
    • Overall Score (0–10)
    • Strengths
    • Weaknesses
    • Improvement Suggestions
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---|---|
| `GEMINI_API_KEY not found` | Create a `.env` file with your key (see setup above) |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `Invalid API key` error | Double-check your key at [AI Studio](https://aistudio.google.com/app/apikey) |
| App crashes on startup | Ensure Python ≥ 3.10 is installed |
| Questions not generating | Check your internet connection and API quota |
| Blank page on Streamlit Cloud | Add `GEMINI_API_KEY` in the Secrets section of your app settings |

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "Add my feature"`
4. Push to your branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

- [Google Gemini AI](https://deepmind.google/technologies/gemini/) — for the powerful language model
- [Streamlit](https://streamlit.io/) — for making Python web apps incredibly easy
- [Google Fonts](https://fonts.google.com/) — for the Inter typeface

---

<div align="center">
  <strong>Built with ❤️ using Python, Streamlit & Google Gemini</strong>
</div>
