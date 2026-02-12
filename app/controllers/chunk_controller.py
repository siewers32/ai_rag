import os
import tomllib  # Gebruik 'import toml' als je Python < 3.11 draait
import uuid
from datetime import datetime
import psycopg2
from pgvector.psycopg2 import register_vector
from openai import OpenAI
import tiktoken

class VectorController:
    def __init__(self):
        # 1. Laad configuratie
        with open("config.toml", "rb") as f:
            self.config = tomllib.load(f)
        
        # 2. Initialiseer OpenAI
        self.client = OpenAI(api_key=self.config["openai"]["api_key"])
        self.tokenizer = tiktoken.get_encoding("cl100k_base")
        
        # 3. Initialiseer Database
        db_conf = self.config["database"]
        self.db_conn = psycopg2.connect(
            user=db_conf["user"],
            password=db_conf["password"],
            host=db_conf["host"],
            port=db_conf["port"],
            dbname=db_conf["dbname"]
        )
        register_vector(self.db_conn)

    def chunk_text(self, text: str):
        max_tokens = self.config["app"]["chunk_size"]
        tokens = self.tokenizer.encode(text)
        for i in range(0, len(tokens), max_tokens):
            yield self.tokenizer.decode(tokens[i:i + max_tokens])

    async def embed_and_store(self, filename: str):
        file_path = os.path.join("markdown", filename)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        chunks = list(self.chunk_text(content))
        
        # Gebruik model uit config
        response = self.client.embeddings.create(
            input=chunks,
            model=self.config["openai"]["model"]
        )

        with self.db_conn.cursor() as cur:
            for i, chunk in enumerate(chunks):
                cur.execute(
                    "INSERT INTO document_chunks (filename, content, embedding) VALUES (%s, %s, %s)",
                    (filename, chunk, response.data[i].embedding)
                )
        self.db_conn.commit()
        return len(chunks)

vector_controller = VectorController()