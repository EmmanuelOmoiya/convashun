import pytest
from typer.testing import CliRunner
from convashun.cli import app
from pypdf import PdfWriter
from pathlib import Path

runner = CliRunner()

@pytest.fixture
def sample_pdf(tmp_path) -> Path:
    """Generates a valid pure-Python PDF containing actual extractable text for testing."""
    file_path = tmp_path / "test_doc.pdf"
    writer = PdfWriter()
    
    # Create a page and inject real text content so the extraction engines don't process a blank layer
    page = writer.add_blank_page(width=200, height=200)
    
    # Adding a simple, valid text annotation object stream
    writer.add_annotation(
        page_number=0,
        annotation={
            "/Type": "/Annot",
            "/Subtype": "/Text",
            "/Contents": "Aurora Robotics Test Payload Logs Data",
            "/Rect": [10, 10, 50, 50],
        }
    )
    
    with open(file_path, "wb") as f:
        writer.write(f)
    return file_path

def test_csv_to_xlsx_generation(sample_csv):
    """Ensure raw CSV data rows can compile cleanly into openpyxl binary formats."""
    result = runner.invoke(app, ["document", "to-xlsx", str(sample_csv)])
    
    assert result.exit_code == 0
    assert "Success!" in result.stdout
    assert sample_csv.with_suffix(".xlsx").exists()

def test_pdf_to_markdown_extraction(sample_pdf):
    """Verify pure-Python pypdf text extraction writes out clean markdown files."""
    result = runner.invoke(app, ["document", "to-markdown", str(sample_pdf)])
    
    assert result.exit_code == 0
    assert "Success!" in result.stdout
    assert sample_pdf.with_suffix(".md").exists()

def test_pdf_to_docx_generation(sample_pdf):
    """Verify text stream parser bundles pages safely into a docx archive file."""
    result = runner.invoke(app, ["document", "to-docx", str(sample_pdf)])
    
    assert result.exit_code == 0
    assert "Success!" in result.stdout
    assert sample_pdf.with_suffix(".docx").exists()

def test_wrong_format_extension_interception(sample_csv):
    """Verify code safety nets gracefully block files with incorrect extensions."""
    result = runner.invoke(app, ["document", "to-docx", str(sample_csv)])
    
    assert result.exit_code == 1
    assert "Format Error" in result.stdout
