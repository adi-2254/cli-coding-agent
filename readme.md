# CLI Coding Agent 🤖

A lightweight, autonomous AI agent that runs in your terminal. It uses OpenAI's GPT-4o and Pydantic structured outputs to create folders, write Python code, and manage software projects autonomously based on simple text commands.

![Status](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![OpenAI](https://img.shields.io/badge/API-OpenAI-green)

## 🌟 Features

* **Autonomous File Management:** Can create directories and subdirectories (`make_directory`).
* **Code Generation:** Writes full, executable Python files (`create_file`).
* **Self-Correction:** Can read files (`read_file`) to check its own work or debug errors.
* **Structured Thinking:** Uses a strict "Thought -> Action -> Result" loop to prevent hallucinations.
* **Safe Execution:** Checks if directories exist before writing files to prevent crashes.

## 🛠️ Tech Stack

* **Core Logic:** Python
* **AI Model:** OpenAI GPT-4o-mini (via `openai` SDK)
* **Data Validation:** Pydantic (`BaseModel`)
* **Environment Management:** `python-dotenv`

## 🚀 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/cli-coding-agent.git](https://github.com/YOUR_USERNAME/cli-coding-agent.git)
    cd cli-coding-agent
    ```

2.  **Create a Virtual Environment (Optional but Recommended)**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set Up API Key**
    * Create a file named `.env` in the root folder.
    * Add your OpenAI API key:
        ```text
        MY_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxx
        ```

## 💻 Usage

Run the agent from your terminal:

```bash
python coder.py