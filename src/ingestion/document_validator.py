from pathlib import Path

from fastapi import UploadFile


class DocumentValidator:

    ALLOWED_EXTENSIONS = [".pdf"]
    MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB

    @staticmethod
    async def validate(file: UploadFile):

        if not file.filename:
            raise ValueError("Filename is missing.")

        extension = Path(file.filename).suffix.lower()

        if extension not in DocumentValidator.ALLOWED_EXTENSIONS:
            raise ValueError(
                f"Only PDF files are allowed. Received: {extension}"
            )

        content = await file.read()

        if len(content) == 0:
            raise ValueError("Uploaded file is empty.")

        if len(content) > DocumentValidator.MAX_FILE_SIZE:
            raise ValueError("File size exceeds 20 MB.")

        await file.seek(0)

        return True