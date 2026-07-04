from dataclasses import dataclass


@dataclass
class Document:
    """
    Represents a retrieved document chunk.
    """

    id: str

    content: str

    source: str

    chunk_number: int

    # Retrieval confidence.
    # Chroma returns a distance where:
    # 0.0 = identical
    # larger = less relevant
    score: float = 0.0