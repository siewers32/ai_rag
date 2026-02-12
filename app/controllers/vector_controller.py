import os
import tomllib
import logging
import tiktoken
from typing import List
from sqlmodel import Session, SQLModel, Field, create_engine
from sqlalchemy import Column
from pgvector.sqlalchemy import Vector
from openai import OpenAI
from docling.chunking import HybridChunker
from docling.document_converter import DocumentConverter
from dotenv import load_dotenv
from openai import AsyncOpenAI
from transformers import AutoTokenizer
from huggingface_hub import login
import os

# 1. Logging configuratie
logger = logging.getLogger("vector_app")

# 2. Database Model
class DocumentChunk(SQLModel, table=True):
    __tablename__ = "document_chunks"
    
    id: int = Field(default=None, primary_key=True)
    filename: str
    content: str
    # 1536 is de dimensie voor OpenAI's text-embedding-3-small
    embedding: List[float] = Field(sa_column=Column(Vector(1536)))

class VectorController:
    def __init__(self):
        self.config = self._load_config()
        self.engine = self._setup_database()
        self.login = self._login_to_huggingface()
        self.client = OpenAI(
            api_key=self.config["openai"]["api_key"],
            base_url = self.config["openai"]["url"]
            )
        #self.tokenizer = tiktoken.get_encoding("cl100k_base")
        self.tokenizer = AutoTokenizer.from_pretrained(["openai"]["model"])

        # Maak de tabel aan bij initialisatie indien deze niet bestaat
        SQLModel.metadata.create_all(self.engine)

    def _login_to_huggingface(self):
        login(self.config["huggingface"]["token"])

    def _load_config(self):
        """Laadt de configuratie uit het TOML bestand."""
        if not os.path.exists("config.toml"):
            logger.error("config.toml niet gevonden!")
            raise FileNotFoundError("Maak een config.toml aan met database en openai secties.")
        
        with open("config.toml", "rb") as f:
            return tomllib.load(f)

    def _setup_database(self):
        """Initialiseert de SQLModel engine."""
        db = self.config["database"]
        url = f"postgresql://{db['user']}:{db['password']}@{db['host']}:{db['port']}/{db['dbname']}"
        return create_engine(url, echo=False)

    def _get_chunks(self, text: str, max_tokens: int) -> List[str]:
        """Splitst tekst in betekenisvolle brokken op basis van tokens."""
        tokens = self.tokenizer.encode(text)
        chunks = []
        for i in range(0, len(tokens), max_tokens):
            chunk_tokens = tokens[i : i + max_tokens]
            chunks.append(self.tokenizer.decode(chunk_tokens))
        return chunks

    async def embed_and_store(self, filename: str):
        """Hoofdproces: Lezen -> Chunken -> Embedden -> Opslaan."""
        file_path = os.path.join("markdown", filename)
        
        # Stap 1: Bestand controleren
        if not os.path.exists(file_path):
            logger.error(f"Bestand niet gevonden op pad: {file_path}")
            raise FileNotFoundError(f"Kan {filename} niet vinden in de map 'markdown'.")

        try:
            # Stap 2: Inlezen
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
            
            if not text.strip():
                raise ValueError("Het markdown bestand is leeg.")

            # Stap 3: Chunken
            chunk_size = self.config["app"].get("chunk_size", 500)
            chunks_text = self._get_chunks(text, chunk_size)
            logger.info(f"Tekst gesplitst in {len(chunks_text)} chunks voor {filename}.")

            # Stap 4: OpenAI Embeddings aanvragen
            logger.info(f"Embeddings aanvragen voor {len(chunks_text)} chunks...")
            embedding_response = self.client.embeddings.create(
                input=chunks_text,
                model=self.config["openai"]["model"]
            )
            
            # Stap 5: Opslaan in Postgres
            logger.info("Verbinding maken met database voor opslag...")
            with Session(self.engine) as session:
                for i, chunk_content in enumerate(chunks_text):
                    vector = embedding_response.data[i].embedding
                    
                    db_chunk = DocumentChunk(
                        filename=filename,
                        content=chunk_content,
                        embedding=vector
                    )
                    session.add(db_chunk)
                
                session.commit()
                logger.info(f"Succesvol {len(chunks_text)} chunks opgeslagen in de database.")
            
            return len(chunks_text)

        except Exception as e:
            logger.error(f"Fout tijdens vectorisatie proces: {str(e)}", exc_info=True)
            # We gooien de error door zodat de Router hem kan opvangen en tonen aan de gebruiker
            raise e

# Initialiseer de controller als singleton
vector_controller = VectorController()