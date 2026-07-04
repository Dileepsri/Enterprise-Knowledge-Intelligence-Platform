from pypdf import PdfReader

from src.ingestion.ingestion_pipeline import IngestionPipeline

reader = PdfReader("data/uploads/Sri_Sai_Dileep_Resume_2026.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text + "\n"

pipeline = IngestionPipeline()

chunks = pipeline.chunker.split_text(text)

print("=" * 50)
print("TOTAL CHUNKS:", len(chunks))
print("=" * 50)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print("-" * 40)
    print(chunk[:300])