import os
import uuid
from datetime import datetime
from fastapi import UploadFile
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions

class ExtractController:
    def __init__(self):
        # 1. Configureer de PDF Pipeline opties
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = False  # <--- Dit schakelt RapidOCR uit
        pipeline_options.do_table_structure = True  # Herken tabelstructuur via AI

        # 2. Initialiseer de converter met deze specifieke opties voor PDF
        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
            }
        )       
        
        self.converter = DocumentConverter()
        self.output_dir = "markdown"
        # Zorg dat de map bestaat
        os.makedirs(self.output_dir, exist_ok=True)

    async def process_and_save(self, file: UploadFile) -> str:
        # 1. Tijdelijk opslaan voor Docling
        temp_path = f"temp_{file.filename}"
        with open(temp_path, "wb") as f:
            f.write(await file.read())

        try:
            # 2. Conversie
            result = self.converter.convert(temp_path)
            markdown_content = result.document.export_to_markdown()

            # 3. Unieke bestandsnaam genereren (datum_tijd_random.md)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            unique_id = uuid.uuid4().hex[:6]
            filename = f"{timestamp}_{unique_id}.md"
            file_path = os.path.join(self.output_dir, filename)

            # 4. Opslaan
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(markdown_content)

            return filename

        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

extract_controller = ExtractController()