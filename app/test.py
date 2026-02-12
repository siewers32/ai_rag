from transformers import AutoTokenizer
from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker
import pandas as pd
import lmstudio as lms
from huggingface_hub import login
import os

login(token=os.getenv("HF_TOKEN"))

SERVER_API_HOST = "192.168.1.112:1234"
lms.configure_default_client(SERVER_API_HOST)

# Verbind met je lokale LM Studio server

# Tokenize tekst met het model dat op dit moment geladen is


# 1. Laad de PDF (of gebruik een test-tekst)
converter = DocumentConverter()
result = converter.convert("https://arxiv.org/pdf/2408.09869")
markdown_text = result.document.export_to_markdown()

# 2. Definieer de tokenizers
tokenizers = {
    "GPT-2 (BPE)": "gpt2",
    "Llama-3 (SentencePiece)": "meta-llama/Meta-Llama-3-8B",
    "BERT (WordPiece)": "bert-base-uncased"
}

results = []

try:
    # Laad de specifieke tokenizer
    tokenizer = lms.llm() 
    
    # Stel de chunker in
    chunker = HybridChunker(tokenizer=tokenizer, max_tokens=300)
    
    # Voer de chunking uit
    chunks = list(chunker.chunk(result.document))
    
    # Statistieken verzamelen
    avg_tokens = sum(len(tokenizer.encode(c.text)) for c in chunks) / len(chunks)
    results.append({
        "Aantal Chunks": len(chunks),
        "Gem. Tokens per Chunk": round(avg_tokens, 1)
    })
except Exception as e:
    results.append({"Fout": "Niet beschikbaar (check login/internet)", "Error": str(e)})

# 3. Resultaten tonen
df = pd.DataFrame(results)
print(df.to_string(index=False))