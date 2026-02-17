# loglib.py
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def log_filename(f):
    logger.info(f"Check bestand: {f}")
    try:
        pad = Path(f)
        if pad.is_file():
            extensie = Path(f).suffix.lower()
            logger.info(f"Bestand: {f}, filetype: {extensie}")
        logger.info(f"Bestand: {f}")
    except Exception as e:
        logger.info(f"Fout bij loggen van bestand: {str(e)}")
        logger.error(f"Fout bij loggen van bestand: {str(e)}", exc_info=True)

def log_message(message):
    logger.info(message)