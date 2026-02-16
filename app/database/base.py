
from typing import List, Optional
from sqlmodel import SQLModel, Field
from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSONB
from pgvector.sqlalchemy import Vector

class DocumentChunk(SQLModel, table=True):
    __tablename__ = "document_chunks"
    
    test_veld: Optional[str] = Field(default=None) # Voeg dit tijdelijk toe
    id: Optional[int] = Field(default=None, primary_key=True)
    filename: str = Field(index=True)
    content: str = Field(nullable=False) # Ruwe tekst van Docling
    
    # Metadata van Docling
    # page_number: Optional[int] = None
    # heading: Optional[str] = None
    # chunk_type: Optional[str] = None
    
    # Metadata velden (handig voor filtering en bronvermelding)
    filename: str = Field(index=True)
    page_number: Optional[int] = Field(default=None, index=True)
    heading: Optional[str] = Field(default=None)
    chunk_type: Optional[str] = Field(default=None) # bijv. 'paragraph', 'table', 'list'

    # De vector (match de dimensie met je Nomic/BGE model)
    embedding: List[float] = Field(sa_column=Column(Vector(768)))
    # Extra opslag voor overige metadata
    extra_info: dict = Field(default={}, sa_column=Column(JSONB))

# document_chunk = DocumentChunk()