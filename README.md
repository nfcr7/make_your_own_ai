<div align="center">

<img src="https://media.giphy.com/media/fPhH9C7G27VYI/giphy.gif" width="480" alt="Genie GIF" />

<sub><a href="https://giphy.com/gifs/disney-film-aladdin-fPhH9C7G27VYI">via GIPHY</a></sub>

<br /><br />

<img src="assets/genie-logo.svg" width="160" alt="Genie logo" />

# GENIE — Make Your Own AI

### *Three wishes? Nah. Unlimited.*

**A private ChatGPT-style assistant that runs 100% on your own PC.**
No API keys · No cloud · No subscription · Your data never leaves your machine.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Model](https://img.shields.io/badge/Model-Qwen3%3A14B-8D78FF?style=for-the-badge)

</div>

---

## ✨ Features

- 💬 **Chat UI** with streaming responses (watch the answer appear as it's written)
- 🧠 **Runs locally** through [Ollama](https://ollama.com) using the **Qwen3 14B** model
- ⚙️ **Tunable generation** — temperature, Top P, Top K, max output tokens
- 📝 **Custom system prompt** — give Genie any personality you want
- 🧹 **One-click clear** conversation
- ⚡ **Stats** — response time and length after each answer

---

## 📁 Project Structure

```
make_your_own_ai/
├── app.py             # 🧞 The Genie chat app (Streamlit)
├── test_ollama.py     # 🔌 Quick test to check Ollama + the model work
├── requirements.txt   # 📦 Python dependencies
├── assets/
│   └── genie-logo.svg # 🎨 Genie logo
├── __init__.py
└── README.md
```

---

## 🚀 Quick Start (TL;DR)

```bash
# 1. Install Ollama  ->  https://ollama.com/download
# 2. Download the model
ollama pull qwen3:14b

# 3. Clone the project
git clone https://github.com/nfcr7/make_your_own_ai.git
cd make_your_own_ai

# 4. Create & activate a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

# 5. Install dependencies
pip install -r requirements.txt

# 6. Run Genie 🧞
streamlit run app.py
```

Then open **http://localhost:8501** in your browser. That's it! 🎉

---

## 📖 Step-by-Step Setup

### 1️⃣ Requirements

| What | Version | Link |
|------|---------|------|
| 🐍 Python | 3.9 or newer | https://www.python.org/downloads/ |
| 🦙 Ollama | latest | https://ollama.com/download |
| 🌿 Git | any | https://git-scm.com/downloads |
| 💾 Disk space | ~10 GB free | for the model |
| 🧮 RAM | 16 GB+ recommended | (GPU with 12 GB+ VRAM makes it much faster) |

> 💡 During Python install on Windows, tick **"Add Python to PATH"**.

---

### 2️⃣ Install Ollama

Download and install Ollama for your OS:

👉 **https://ollama.com/download** (Windows · macOS · Linux)

On Linux you can also run:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Check it's installed:

```bash
ollama --version
```

> On Windows/macOS Ollama runs in the background automatically (look for the 🦙 icon in your system tray).
> If it isn't running, start it with: `ollama serve`

---

### 3️⃣ Download the LLM (Qwen3 14B)

Model page: 👉 **https://ollama.com/library/qwen3**

```bash
ollama pull qwen3:14b
```

This downloads ~9 GB, so give it a few minutes.

#### 📂 Where does the model go?

**You don't need to move or copy anything** — Ollama stores the model for you, and the app finds it by name (`qwen3:14b`). It's saved here:

| OS | Model location |
|----|----------------|
| 🪟 Windows | `C:\Users\<you>\.ollama\models` |
| 🍎 macOS | `~/.ollama/models` |
| 🐧 Linux | `/usr/share/ollama/.ollama/models` |

Check the model is installed:

```bash
ollama list
```

Try it straight in the terminal (optional):

```bash
ollama run qwen3:14b
```

> 🪶 **Low-end PC?** Use a smaller model, e.g. `ollama pull qwen3:8b` or `ollama pull qwen3:4b`,
> then change the model name in `app.py` (the `st.selectbox` list in the sidebar) and in `test_ollama.py`.

---

### 4️⃣ Clone the Repository

```bash
git clone https://github.com/nfcr7/make_your_own_ai.git
cd make_your_own_ai
```

---

### 5️⃣ Create a Virtual Environment (venv)

A venv keeps this project's packages separate from the rest of your system.

**🪟 Windows (PowerShell / CMD)**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

> ⚠️ If PowerShell says *"running scripts is disabled"*, run this once, then activate again:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

**🍎 macOS / 🐧 Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

You'll see `(.venv)` at the start of your terminal line when it's active.

---

### 6️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 7️⃣ Test the Connection (optional but recommended)

```bash
python test_ollama.py
```

If you see a short introduction from the AI, everything works ✅

---

### 8️⃣ Run Genie 🧞

```bash
streamlit run app.py
```

Your browser opens at **http://localhost:8501** — make a wish! ✨

Stop the app any time with `Ctrl + C`.

---

## 🔐 Environment Variables

**None needed!** 🎉 There are no API keys and no `.env` file — everything runs locally.

*(Optional)* If Ollama runs on another machine or port, set `OLLAMA_HOST` before starting the app:

```bash
# Windows PowerShell
$env:OLLAMA_HOST="http://192.168.1.50:11434"
# macOS / Linux
export OLLAMA_HOST=http://192.168.1.50:11434
```

---

## 🔁 Next Time You Use It

```bash
cd make_your_own_ai
.venv\Scripts\activate         # Windows   (macOS/Linux: source .venv/bin/activate)
streamlit run app.py
```

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| `❌ Error communicating with Ollama` | Make sure Ollama is running (`ollama serve`) |
| `model "qwen3:14b" not found` | Run `ollama pull qwen3:14b` |
| `'streamlit' is not recognized` | Activate the venv, then `pip install -r requirements.txt` |
| `'python' is not recognized` | Reinstall Python and tick **Add to PATH** (or try `py` / `python3`) |
| Responses are very slow | Use a smaller model like `qwen3:8b` or `qwen3:4b` |
| Port 8501 already in use | `streamlit run app.py --server.port 8502` |

---

## 📋 All Commands — Cheat Sheet

| Action | Command |
|--------|---------|
| Download the model | `ollama pull qwen3:14b` |
| List installed models | `ollama list` |
| Start Ollama server | `ollama serve` |
| Clone the repo | `git clone https://github.com/nfcr7/make_your_own_ai.git` |
| Create venv | `python -m venv .venv` |
| Activate venv (Windows) | `.venv\Scripts\activate` |
| Activate venv (macOS/Linux) | `source .venv/bin/activate` |
| Install packages | `pip install -r requirements.txt` |
| Test Ollama | `python test_ollama.py` |
| Run the app | `streamlit run app.py` |
| Leave the venv | `deactivate` |

---

<div align="center">

### 🧞 Made with ❤️, Python, Streamlit & Ollama

*If you like it, leave a ⭐ on the repo!*

</div>
