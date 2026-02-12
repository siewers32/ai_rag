from docling.chunking import HybridChunker
from docling.document_converter import DocumentConverter
from dotenv import load_dotenv
from openai import AsyncOpenAI
from transformers import AutoTokenizer
from huggingface_hub import login
import os


load_dotenv()

login(token=os.getenv("HF_TOKEN"))

client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("API_URL")
)


tokenizer = AutoTokenizer.from_pretrained("openai/gpt-oss-20b")
# tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.1-8B")
# tokenizer = AutoTokenizer.from_pretrained("gpt2")
MAX_TOKENS = 400 

# --------------------------------------------------------------
# Extract the data
# --------------------------------------------------------------

converter = DocumentConverter()
result = converter.convert("https://arxiv.org/pdf/2408.09869")


# --------------------------------------------------------------
# Apply hybrid chunking
# --------------------------------------------------------------

chunker = HybridChunker(
    tokenizer=tokenizer,
    max_tokens=MAX_TOKENS,
    merge_peers=True,
)

chunk_iter = chunker.chunk(dl_doc=result.document)
chunks = list(chunk_iter)

print(len(chunks))

if __name__ == "__main__":
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1} (Tokens: {len(tokenizer.encode(chunk.text))}):")
        print(chunk.text[:200] + "...\n")