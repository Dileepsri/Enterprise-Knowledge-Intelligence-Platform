from typing import List

from fastapi import APIRouter, File, HTTPException, UploadFile

from src.services.document_service import DocumentService

router = APIRouter()

document_service = DocumentService()


@router.post("/upload")
async def upload_documents(
    files: List[UploadFile] = File(...),
):
    """
    Upload one or multiple PDF documents.
    """

    try:

        uploaded_documents = []

        for file in files:

            result = await document_service.save_document(file)

            uploaded_documents.append(result)

        return {
            "message": f"{len(uploaded_documents)} document(s) uploaded successfully.",
            "documents": uploaded_documents,
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )