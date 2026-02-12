import os
import tomllib
import logging
from typing import List, Optional
from sqlmodel import SQLModel, Field, create_engine
from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSONB
from pgvector.sqlalchemy import Vector

# Docling & AI imports
from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker
from openai import AsyncOpenAI
from transformers import AutoTokenizer
from huggingface_hub import login
from database import get_session

# 1. Logging
logger = logging.getLogger("vector_app")


# 2. Database Model
class DocumentChunk(SQLModel, table=True):
    __tablename__ = "document_chunks"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    filename: str = Field(index=True)
    content: str = Field(nullable=False) # Ruwe tekst van Docling
    
    # Metadata van Docling
    page_number: Optional[int] = None
    heading: Optional[str] = None
    chunk_type: Optional[str] = None
    
    # De vector (match de dimensie met je Nomic/BGE model)
    embedding: List[float] = Field(sa_column=Column(Vector(768)))

    # Extra opslag voor overige metadata
    extra_info: dict = Field(default={}, sa_column=Column(JSONB))

class VectorController:
    def __init__(self):
        self.config = self._load_config()
        self.engine = self._setup_database()
        self.session = get_session()
        
        # Lokale resources initialiseren
        # self._login_to_huggingface()
        
        # Async client voor LM Studio
        self.client = AsyncOpenAI(
            api_key=self.config["openai"]["api_key"],
            base_url=self.config["openai"]["url"]
        )

        # Docling setup voor lokale verwerking
        self.converter = DocumentConverter()
        # self.tokenizer = AutoTokenizer.from_pretrained(
        #     self.config["openai"]["tokenizer"], 
        #     local_files_only=True
        # )
        self.tokenizer = AutoTokenizer.from_pretrained(
            "./models/nomic-tokenizer/", 
            local_files_only=True
        )

        # De HybridChunker snapt de structuur van Docling exports
        self.chunker = HybridChunker(
            tokenizer=self.tokenizer,
            max_tokens=self.config["openai"]["chunk_size"],
            merge_peers=True
        )

        SQLModel.metadata.create_all(self.engine)

    def _login_to_huggingface(self):
        if self.config["huggingface"]["token"]:
            login(self.config["huggingface"]["token"])

    def _load_config(self):
        with open("config.toml", "rb") as f:
            return tomllib.load(f)

    def _setup_database(self):
        db = self.config["database"]
        url = f"postgresql://{db['user']}:{db['password']}@{db['host']}:{db['port']}/{db['dbname']}"
        return create_engine(url, echo=False)
    
    def _check_page_number(self, chunk):
        # We checken eerst of er doc_items zijn, EN of het eerste item een 'prov' lijst heeft die niet leeg is
        page_number = None
        if chunk.meta.doc_items and len(chunk.meta.doc_items) > 0:
            first_item = chunk.meta.doc_items[0]
            if first_item.prov and len(first_item.prov) > 0:
                page_number = first_item.prov[0].page_no
        return page_number
    
    def _check_headings(self, chunk):
        # We checken eerst of er doc_items zijn, EN of het eerste item een 'prov' lijst heeft die niet leeg is
        heading = None
        if chunk.meta.headings and len(chunk.meta.headings) > 0:
            heading = chunk.meta.headings[0]
        return heading
           
    async def _get_embedding(self, text: str) -> List[float]:
        response = await self.client.embeddings.create(
        input=text,
        model=self.config["openai"]["tokenizer"]
        ) 
        return response.data[0].embedding

    async def embed_and_store(self, filename: str):
        print(f"--- Start proces voor: {filename} ---")
        # Pad aanpassen: Docling kan PDF, Docx, MD, etc aan
        file_path = os.path.join("", filename) 
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Bestand {file_path} niet gevonden.")

        try:
            # Stap 1: Slim converteren met Docling (Lokaal)
            print("Docling: Document analyseren...")
            result = self.converter.convert(file_path)
            doc = result.document

            # Stap 2: Chunken met structuurbehoud
            print("Docling: Chunks genereren...")
            # De chunker geeft iterators terug met tekst en metadata
            chunks = list(self.chunker.chunk(doc))
            # In je embed_and_store functie:
            chunks = list(self.chunker.chunk(doc))

            for chunk in chunks:
                # Docling bewaart de 'origin' en 'meta' informatie
                # We halen de tekst eruit, maar ook de context                
                # Soms wil je de titel aan de tekst toevoegen voor betere embeddings:
                text_to_embed = f"Sectie: {chunk.meta.headings[0]} \n {chunk.text}"
                
                # ... vraag embedding aan voor text_to_embed ...
                vector = await self._get_embedding(text_to_embed)

                db_chunk = DocumentChunk(
                    filename=filename,
                    content=chunk.text,
                    embedding=vector,
                    page_number=self._check_page_number(chunk),
                    heading=self._check_headings(chunk),
                    chunk_type=str(chunk.meta.doc_items[0].label) if chunk.meta.doc_items else "text"
                )
                async for session in get_session():
                    session.add(db_chunk)
                    await session.commit()
                print(f"Klaar! {len(chunks)} chunks opgeslagen.")

        except Exception as e:
            logger.error(f"Fout: {str(e)}", exc_info=True)
            raise e

vector_controller = VectorController()

# Voorbeeld hoe je dit aanroept in main.py:
# if __name__ == "__main__":
#     controller = VectorController()
#     asyncio.run(controller.embed_and_store("mijn_document.pdf"))

