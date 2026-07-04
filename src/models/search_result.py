from dataclasses import dataclass
from typing import List

from src.models.document import Document


@dataclass
class SearchResult:
    """
    Represents retrieved documents.
    """

    documents: List[Document]