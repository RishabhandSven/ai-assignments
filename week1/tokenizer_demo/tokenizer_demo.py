import os
from dotenv import load_dotenv
from huggingface_hub import login
from transformers import AutoTokenizer

# 1. Load environment variables from a local .env file (if present).
#    Only log in when HF_TOKEN is non-empty so public models run without failing.
load_dotenv()
hf_token = (os.getenv("HF_TOKEN") or "").strip()
if hf_token:
    login(token=hf_token)

# 2. Load the BERT WordPiece tokenizer.
#    "uncased" means it lowercases text and strips accents automatically.
MODEL_NAME = "google-bert/bert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# 3. Sample texts to inspect:
#    - A regular sentence with capitalization and punctuation.
#    - A compound / rare word that WordPiece may split into subwords.
samples = [
    "I love Mango Fruit!",
    "unbelievable",
]

for text in samples:
    print("=" * 60)
    print(f"Input text:  {text!r}")

    # WordPiece subword tokens (no special [CLS] / [SEP] tokens yet).
    tokens = tokenizer.tokenize(text)
    print(f"Tokens:      {tokens}")

    # Raw vocabulary integer IDs for each token above.
    token_ids = tokenizer.convert_tokens_to_ids(tokens)
    print(f"Token IDs:   {token_ids}")

    # Full model input dict: adds [CLS] (101) at start and [SEP] (102) at end,
    # plus attention_mask (1 = real token, 0 = padding) and token_type_ids.
    encoded = tokenizer(text)
    print(f"Encoded:     {dict(encoded)}")

    # Round-trip decode IDs back into readable text (includes special tokens).
    decoded = tokenizer.decode(encoded["input_ids"])
    print(f"Decoded:     {decoded!r}")
