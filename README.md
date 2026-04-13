# The Clean Code Bot

An automated code refactorer using Groq and Chain-of-Thought (CoT) prompting.

## Features
- **SOLID Refactoring**: Automatically improves code structure.
- **Documentation**: Generates Docstrings/JSDoc.
- **CoT Analysis**: Shows the AI's logical process before refactoring.
- **Security**: Basic prompt injection protection and input validation.

## Prerequisites
- Python 3.8+
- Groq API Key (Get one at [console.groq.com](https://console.groq.com/))

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Groq API key:
   ```text
   GROQ_API_KEY=your_api_key_here
   ```

## Usage
To refactor a file and save the output:
```bash
python main.py refactor examples/dirty_sample.py -o examples/clean_sample.py
```

To see the logical analysis performed by the AI:
```bash
python main.py refactor examples/dirty_sample.py --show-analysis
```
