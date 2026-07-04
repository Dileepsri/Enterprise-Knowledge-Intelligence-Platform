from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextChunker:
    """
    Production-ready text chunker using recursive splitting.
    """

    def __init__(
        self,
        chunk_size: int = 800,
        chunk_overlap: int = 150,
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def split_text(
        self,
        text: str,
    ):

        return self.splitter.split_text(text)