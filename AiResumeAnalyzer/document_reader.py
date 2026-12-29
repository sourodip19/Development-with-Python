from pathlib import Path
import pymupdf
from docx import Document

def extract_text(filePath):
    path = Path(filePath)
    extension = path.suffix.lower()

    #read pdf
    if extension == ".pdf":
        doc = pymupdf.open(path)
        text = ""
        for page in doc:
            text+=page.get_text() + '\n'
        doc.close()

        return text

    elif extension == "docx":
         doc = Document(path)

         text = ""

         for paragraph in doc.paragraphs:

            text += paragraph.text + "\n"

        # Also extract text from tables
         for table in doc.tables:

            for row in table.rows:

                text += " | ".join(
                    cell.text for cell in row.cells
                ) + "\n"

         return text


    else:
         raise ValueError("Invalid file type")
