import uvicorn
from fastapi import FastAPI
import routes
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from database.database import init_db
import logging
from utility import loglib
from pathlib import Path

logger = logging.getLogger(__name__)

def log():
    logging.basicConfig(filename='app.log', level=logging.INFO)
    logger.info('Started')
    loglib.log_message("Logging from loglib")
    loglib.log_filename(Path(__file__).name)
    logger.info('Finished')


@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- Code hieronder wordt uitgevoerd bij het OPSTARTEN ---
    print("Database initialiseren...")
    await init_db()
    
    yield  # De applicatie draait nu
    
    # --- Code hieronder wordt uitgevoerd bij het AFSLUITEN ---
    print("Applicatie wordt afgesloten...")
    # Hier kun je bijv. database-pools of connecties met LLM-services netjes sluiten

# Geef de lifespan functie mee bij het aanmaken van de app
app = FastAPI(title="RAG API", lifespan=lifespan)
# app = FastAPI()

app.mount("/download", StaticFiles(directory="markdown"), name="markdown_files")
app.include_router(routes.router)

if __name__ == "__main__":
    log()
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)