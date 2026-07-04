from pathlib import Path
import shutil

from fastapi import UploadFile
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from src.ingestion.document_validator import DocumentValidator
from src.ingestion.ingestion_pipeline import IngestionPipeline

UPLOAD_DIRECTORY = Path("data/uploads")
UPLOAD_DIRECTORY.mkdir(parents=True, exist_ok=True)


class DocumentService:
    """
    Handles document upload, text extraction,
    and knowledge base ingestion.
    """

    def __init__(self):
        self.pipeline = IngestionPipeline()

    async def save_document(self, file: UploadFile):

        # Step 1 - Validate
        await DocumentValidator.validate(file)

        # Step 2 - Save
        file_path = UPLOAD_DIRECTORY / file.filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Step 3 - Extract Text
        extracted_text = self.extract_text(file_path)

        # Step 4 - Ingest into Knowledge Base
        total_chunks = self.pipeline.ingest(extracted_text,file.filename)

        return {
            "message": "Document indexed successfully.",
            "filename": file.filename,
            "pages": len(PdfReader(file_path).pages),
            "characters": len(extracted_text),
            "chunks": total_chunks
        }

    @staticmethod
    def extract_text(file_path: Path):

        try:

            reader = PdfReader(file_path)

            text = ""

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            return text

        except PdfReadError:
            raise ValueError("Invalid or corrupted PDF.")

        except Exception as e:
            raise Exception(f"PDF Extraction Failed : {str(e)}")