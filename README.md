# 🤖 Empathetic Reviewer

An AI-powered code review helper that rewrites raw review comments into
**constructive, empathetic, and actionable feedback**.\
It works in two modes: 1. **Rule-Based (Offline Fallback)** -- Runs
without internet or API key. 2. **LLM-Powered (OpenAI GPT)** -- Provides
richer, natural feedback if an OpenAI API key is available.

------------------------------------------------------------------------

## 📂 Project Structure

    empathetic-reviewer/
    │── reviewer.py         # Main script (CLI tool)
    │── sample.json         # Example input
    │── sample_report.md    # Example output report
    │── README.md           # Documentation

------------------------------------------------------------------------

## ⚡ Setup & Installation

### 1. Clone the Repository

``` bash
git clone https://github.com/your-username/empathetic-reviewer.git
cd empathetic-reviewer
```

### 2. Create Virtual Environment (Optional but Recommended)

``` bash
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Mac/Linux
```

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## 🔑 OpenAI API Key (Optional)

If you want to use the **LLM mode**, set your API key as an environment
variable:

### Windows PowerShell

``` powershell
setx OPENAI_API_KEY "your_api_key_here"
```

### Linux / Mac

``` bash
export OPENAI_API_KEY="your_api_key_here"
```

> ⚠️ **Never commit your API key to GitHub.** Keep it private.

------------------------------------------------------------------------

## ▶️ Usage

### Input Format (`sample.json`)

``` json
{
  "code_snippet": "def get_active_users(users):\n    results = []\n    for u in users:\n        if u.is_active == True:\n            results.append(u)\n    return results",
  "review_comments": [
    "this is inefficient",
    "bad name used here",
    "redundant condition == True"
  ]
}
```

### Run the Tool

``` bash
# Rule-based mode (offline)
python reviewer.py -i sample.json -o report.md

# LLM-powered mode (requires API key)
python reviewer.py -i sample.json -o report.md --use-llm
```

### Output (`report.md`)

A structured, empathetic, and helpful report with positive rephrasing,
explanation, and suggested improvements.

------------------------------------------------------------------------

## 📄 Example Report

See [`sample_report.md`](./sample_report.md) for an example output.

------------------------------------------------------------------------

## 👨‍💻 Author

Built for hackathon submission 🚀
