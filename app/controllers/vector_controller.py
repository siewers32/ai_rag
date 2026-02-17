import os
import tomllib
import logging
from typing import List
from sqlmodel import SQLModel, create_engine
from database.models import DocumentChunk

# Docling & AI imports
from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker
from openai import AsyncOpenAI
from transformers import AutoTokenizer
from huggingface_hub import login
from database.database import get_session
from pathlib import Path
from utility import loglib

# 1. Logging
logger = logging.getLogger("vector_app")
logging.basicConfig(filename='app.log', level=logging.INFO)
loglib.log_message("VectorController initialized")
loglib.log_filename(Path(__file__).name)

# 2. Database Model

class VectorController:
    def __init__(self):
        self.config = self._load_config()
        self.engine = self._setup_database()
        self.session = get_session()
        
        # Lokale resources initialiseren
        # self._login_to_huggingface()
        
        # Async client voor LM Studio
        logger.info("Initializing AsyncOpenAI client")
        self.client = AsyncOpenAI(
            api_key=self.config["openai"]["api_key"],
            base_url=self.config["openai"]["url"]
        )

        # Docling setup voor lokale verwerking
        logger.info("Initializing DocumentConverter and HybridChunker")
        self.converter = DocumentConverter()
        # self.tokenizer = AutoTokenizer.from_pretrained(
        #     self.config["openai"]["tokenizer"], 
        #     local_files_only=True
        # )
        logger.info("Loading tokenizer from local path")
        self.tokenizer = AutoTokenizer.from_pretrained(
            "./models/nomic-tokenizer/", 
            local_files_only=True
        )



        # De HybridChunker snapt de structuur van Docling exports
        logger.info("Initializing HybridChunker with local tokenizer")
        self.chunker = HybridChunker(
            tokenizer=self.tokenizer,
            max_tokens=self.config["openai"]["chunk_size"],
            merge_peers=True
        )

        logger.info("Creating database tables if not exist")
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
        logger.info(f"Start embed_and_store voor: {filename}")
        # Pad aanpassen: Docling kan PDF, Docx, MD, etc aan
        file_path = os.path.join(self.config["chunking"]["folder"], filename) 
        
        if not os.path.exists(file_path):
            logger.error(f"Bestand niet gevonden: {file_path}")
            raise FileNotFoundError(f"Bestand {file_path} niet gevonden.")

        try:
            # Stap 1: Slim converteren met Docling (Lokaal)
            logger.info(f"Docling: Document analyseren voor {file_path}")
            print("Docling: Document analyseren...")
            result = self.converter.convert(file_path)
            doc = result.document

            # Stap 2: Chunken met structuurbehoud
            logger.info("Docling: Chunks genereren...")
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
                logger.info("OpenAI: Embedding aanvragen...")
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
                logger.info(f"Klaar! {len(chunks)} chunks opgeslagen.")

        except Exception as e:
            logger.error(f"Fout: {str(e)}", exc_info=True)
            raise e

vector_controller = VectorController()

# Voorbeeld hoe je dit aanroept in main.py:
# if __name__ == "__main__":
#     controller = VectorController()
#     asyncio.run(controller.embed_and_store("mijn_document.pdf"))

