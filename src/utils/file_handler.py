import os, shutil, csv
from fastapi import UploadFile, HTTPException, status
from pypdf import PdfReader
from src.utils.response import HttpConstants
from src.config.settings import settings

class FileType:
    PDF = "pdf"
    CSV = "csv"
    TXT = "txt"

def delete_file(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)
    return True

def save_file(document: UploadFile):
    folder = settings.CONTEXT_DIR
    os.makedirs(folder, exist_ok=True)
    file_location = os.path.join(folder, document.filename)
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(document.file, buffer)
    return file_location

class TextExtraction:
    @staticmethod
    def extract_text_pdf(file_path: str):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
            text += "\n"
        return text

    @staticmethod
    def extract_text_txt(file_path: str):
        with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
            return file.read()

    @staticmethod
    def extract_text_csv(file_path: str):
        text = ""
        with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
            reader = csv.DictReader(file)
            for row in reader:
                text += " ".join([str(v) for v in row.values()]) + "\n"
        return text

    @staticmethod
    def extract_text_by_file(file_path: str):
        extension = file_path.split(".")[-1].lower()
        if extension == FileType.PDF:
            return TextExtraction.extract_text_pdf(file_path)
        elif extension == FileType.CSV:
            return TextExtraction.extract_text_csv(file_path)
        elif extension == FileType.TXT:
            return TextExtraction.extract_text_txt(file_path)
        else:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=HttpConstants.HTTP_400_REQUEST)
