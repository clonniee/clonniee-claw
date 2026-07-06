# 🦀 Clonniee Claw

**Clonniee Claw** is a Python-based AI coding assistant inspired by modern coding agents. It provides a command-line interface (CLI) that allows users to interact with an LLM, navigate projects, and perform file operations through tools.

The goal of this project is to build an extensible, workspace-aware AI assistant capable of understanding and interacting with a codebase efficiently while minimizing unnecessary LLM usage.

---

## ✨ Features

### 🤖 Agent Mode

* Interact with an AI assistant through the terminal.
* Tool calling support.
* Workspace-aware file operations.
* Designed to reduce unnecessary token consumption by executing simple tasks locally.

### 📂 File Tools

Currently implemented tools:

* ✅ Read files
* ✅ Write files
* ✅ Create files
* ✅ List files
* ✅ Search files
* ✅ Generate project tree

### 🧠 Workspace Awareness

* Ignores unnecessary directories such as:

  * `.venv`
  * `__pycache__`
  * `.git`
* Handles multiple matching filenames.
* Supports project navigation and file discovery.

### 🚀 Planned Features

* Plan Mode
* Ask Mode
* Telegram Mode
* Text replacement and editing tools
* Directory creation and deletion
* Git integration
* Chat history and memory
* Plugin architecture
* Multiple model providers

---

# 📸 Demo

> Demo screenshots and GIFs will be added soon.

---

# 🏗️ Project Structure

```text
clonniee-claw/
├── main.py
├── modes/
├── functionalities/
├── tools/
├── pyproject.toml
├── .env
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/<your-username>/clonniee-claw.git
cd clonniee-claw
```

---

## 2. Create a virtual environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install dependencies

Using pip:

```bash
pip install -r requirements.txt
```

Or using uv:

```bash
uv sync
```

---

## 4. Configure environment variables

Create a `.env` file:

```env
API_KEY=your_api_key_here
MODEL_NAME=your_model_name_here
```

Add any additional provider-specific configuration if necessary.

---

# ▶️ Running the Project

```bash
python main.py
```

or

```bash
uv run main.py
```

---

# 🛠️ Technologies Used

* Python
* pathlib
* Rich
* Typer
* Questionary
* python-dotenv
* OpenAI-compatible APIs
* JSON
* Git

---

# 💡 Motivation

I started this project to learn software engineering by building a real-world AI assistant from scratch.

The project focuses on:

* Agent design
* Tool calling
* File system interactions
* Workspace awareness
* Efficient LLM usage
* Software architecture

Rather than following a tutorial, the project is being developed incrementally by solving real engineering problems as they arise.

---

# 🗺️ Roadmap

## Phase 1

* [x] CLI interface
* [x] Agent mode
* [x] Read file tool
* [x] Write file tool
* [x] Create file tool
* [x] List files tool
* [x] Search files tool
* [x] Project tree tool

## Phase 2

* [ ] Ask Mode
* [ ] Plan Mode
* [ ] Better path resolution
* [ ] File editing tools

## Phase 3

* [ ] Telegram Mode
* [ ] Git integration
* [ ] Chat history
* [ ] Plugin system

## Phase 4

* [ ] Multiple model support
* [ ] Advanced planning and memory
* [ ] Autonomous workflows

---

# 🤝 Contributing

Contributions, suggestions, and feedback are welcome. Feel free to open an issue or submit a pull request.

---

# 📄 License

This project is currently released without a license. A suitable open-source license may be added in the future.

---

# ⭐ Acknowledgements

This project is inspired by modern AI coding agents and experimentation in autonomous software assistants.
