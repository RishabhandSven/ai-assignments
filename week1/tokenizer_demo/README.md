# BERT Tokenizer Demo

Minimal demo for the Hugging Face tokenizer `google-bert/bert-base-uncased`.

## Files

- `week1/tokenizer_demo/tokenizer_demo.py` — Standalone Python script
- `week1/tokenizer_demo/tokenizer_demo.ipynb` — Matching Jupyter notebook
- `week1/tokenizer_demo/.env.example` — Template for an optional `HF_TOKEN`
- `.gitignore` (repo root) — Ignores `.env`, `__pycache__/`, `.venv/`, and `.ipynb_checkpoints/`

## Setup & Run (Windows PowerShell)

### Option 1: Direct `pip` and `jupyter notebook`

```powershell
cd week1/tokenizer_demo

# Optional: copy .env.example to .env if you want to set HF_TOKEN
Copy-Item .env.example .env

# Install dependencies
pip install python-dotenv huggingface_hub transformers jupyter

# Run the script
python tokenizer_demo.py

# Or open the notebook
jupyter notebook tokenizer_demo.ipynb
```

### Option 2: Virtual environment with `uv`

```powershell
cd week1/tokenizer_demo

# Create and activate a virtual environment
uv venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
uv pip install python-dotenv huggingface_hub transformers jupyter

# Optional: copy .env.example to .env if you want to set HF_TOKEN
Copy-Item .env.example .env

# Run the script or notebook
python tokenizer_demo.py
jupyter notebook tokenizer_demo.ipynb
```

## Quick Q&A

1. **What is WordPiece?**
   WordPiece breaks words into smaller known subword units from the model's fixed vocabulary. Continuation pieces start with `##` (for example, `"unbelievable"` may split into `['un', '##bel', '##ie', '##vable']` depending on the vocabulary), letting BERT handle rare or unseen words without replacing them with `[UNK]`.

2. **What are `[CLS]` (101) and `[SEP]` (102)?**
   `[CLS]` (classification token, ID `101`) is placed at the start of every sequence to represent the whole input for tasks like classification. `[SEP]` (separator token, ID `102`) marks the end of a sequence or separates two sentences in a pair.

3. **What is `attention_mask`?**
   `attention_mask` is a list of `1`s and `0`s matching the length of `input_ids`. `1` tells the model to attend to a real token, and `0` tells it to ignore padding tokens when inputs in a batch are padded to the same length.
