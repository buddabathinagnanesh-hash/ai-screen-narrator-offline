# 🖥️ Offline Screen Voice Agent (Gemini-style)

An **offline AI screen narrator** that analyzes your screen **only when a hotkey is pressed** and explains what is visible using **computer vision + OCR + text-to-speech** — **no API keys, no internet required** (after first model download).

---

## 🚀 Features

- 🔐 **100% Offline** (after first model load)
- ⌨️ **Hotkey activated** (no continuous spying)
- 🧠 **AI vision model** for screen understanding
- 🔍 **OCR (Tesseract)** to read visible text
- 🗣️ **Voice output** using text-to-speech
- 🪟 Works on **Windows**
- ⚡ Lightweight & fast after startup

---

## 🎯 How It Works

1. You press a **hotkey**
2. The agent:
   - Captures the current screen
   - Describes what it sees (vision model)
   - Reads visible text (OCR)
   - Combines both results
3. Speaks a **natural explanation**
4. Goes back to **idle mode**

> 🧠 The agent may say *“I may be mistaken”* to avoid hallucinations.

---

## ⌨️ Hotkeys

| Action | Hotkey |
|------|-------|
| Analyze screen | `Ctrl + Shift + Q` |
| Exit agent | `Ctrl + C` |

---

## 📦 Requirements

- **Windows 10 / 11**
- **Python 3.12 (recommended)**
- **Tesseract OCR installed**

---

## 🔧 Installation

### 1️⃣ Install Tesseract OCR

Download and install:
https://github.com/UB-Mannheim/tesseract/wiki
During installation:
- ✅ Enable **“Add to PATH”**

Verify:
powershell
tesseract --version
2️⃣ Clone the Repository
git clone https://github.com/YOUR_USERNAME/gemini_screen_agent.git
cd gemini_screen_agent
3️⃣ Create Virtual Environment
py -3.12 -m venv .venv
.\.venv\Scripts\activate
4️⃣ Install Dependencies
pip install -r requirements.txt
▶️ Run the Agent
Option A: Using Python
python agent.py
Option B: Using Batch File
run_agent.bat
📁 Project Structure
gemini_screen_agent/
│
├── agent.py            # Main agent logic
├── README.md           # Documentation
├── requirements.txt    # Python dependencies
├── run_agent.bat       # Windows launcher
├── .gitignore
