import os
import tempfile
from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    RapidOcrOptions,
    PdfPipelineOptions,
)
from docling.document_converter import DocumentConverter, PdfFormatOption
artificts_path = rf"C:\Users\Edgard Gamboa\.cache\docling\models"

pipeline_options = PdfPipelineOptions(artifacts_path=artificts_path)
pipeline_options.do_ocr = True
pipeline_options.ocr_options = RapidOcrOptions  # Use EasyOCR

doc_converter = DocumentConverter(
    format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)}
)


test_pdf_path = rf"C:\Users\Edgard Gamboa\Downloads\Waller-Sunterra-Amended-and-Restated-Master-Covenant.pdf"


def doc_structure():
    return


def pdf_loader():
    converter = DocumentConverter()
    document = converter.convert(test_pdf_path).document

    print(len(document))
    

    return

pdf_loader()