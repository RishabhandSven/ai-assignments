# Project 2 — LLM-backed Assistant (Groq)

Repository path: `project2-assistant/`

A conversational CLI AI assistant backed by Groq's API (`openai/gpt-oss-20b`), built as part of **Bots vs. AI Assistants vs. AI Agents**.

## Setup & Usage

1. Install the Groq Python SDK:
   ```bash
   pip install groq
   ```

2. Set your API key from https://console.groq.com/keys:
   - **Windows PowerShell:**
     ```powershell
     $env:GROQ_API_KEY="your_key_here"
     ```
   - **Bash / macOS / Linux:**
     ```bash
     export GROQ_API_KEY="your_key_here"
     ```

3. Run the assistant:
   ```bash
   python assistant.py
   ```
   Type `quit` or `exit` to stop.
