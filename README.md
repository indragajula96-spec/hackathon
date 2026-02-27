# 📚 Teacher's Lesson Plan Architect

An AI-powered Streamlit web app that generates structured **40-minute lesson plans** from just three inputs: Grade, Subject, and Topic.

Built with **Streamlit** + **OpenAI GPT-4o mini**.

---

## ✨ Features

- 🎯 Structured lesson plan with Learning Objectives, Introduction, Explanation, Interactive Activity, Quiz & Homework
- 🧠 Powered by GPT-4o mini for fast, cost-effective generation
- ⬇️ Download the lesson plan as a Markdown file
- 🔒 Secure API key handling via Streamlit Secrets
- ⚡ Clean, beginner-friendly code

---

## 🖼️ App Preview

| Sidebar Inputs | Generated Lesson Plan |
|---|---|
| Grade · Subject · Topic | Objectives → Activity → Quiz → Homework |

---

## 🚀 Quick Start (Local)

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/lesson-plan-architect.git
cd lesson-plan-architect
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your OpenAI API key
Create the secrets file:
```bash
mkdir -p .streamlit
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```
Edit `.streamlit/secrets.toml` and replace the placeholder with your real key:
```toml
OPENAI_API_KEY = "sk-..."
```

### 4. Run the app
```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## ☁️ Deploy on Streamlit Cloud (Free)

1. **Push your code to GitHub** (make sure `.streamlit/secrets.toml` is in `.gitignore`).

2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.

3. Click **"New app"** → select your repo → set **Main file path** to `app.py`.

4. Open **Advanced settings → Secrets** and paste:
   ```toml
   OPENAI_API_KEY = "sk-your-real-key-here"
   ```

5. Click **Deploy** — your app will be live in ~60 seconds! 🎉

---

## 📁 Project Structure

```
lesson-plan-architect/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .gitignore                      # Ignores secrets & cache files
├── README.md                       # This file
└── .streamlit/
    └── secrets.toml.example        # Template for API key (safe to commit)
```

---

## 🔑 Getting an OpenAI API Key

1. Go to [platform.openai.com](https://platform.openai.com)
2. Sign up / log in
3. Navigate to **API Keys** → **Create new secret key**
4. Copy the key and paste it into your secrets file

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Streamlit](https://streamlit.io) | Web UI framework |
| [OpenAI Python SDK](https://github.com/openai/openai-python) | GPT-4o mini API |
| GPT-4o mini | Lesson plan generation |

---

## 📄 License

MIT — free to use, modify, and share.
