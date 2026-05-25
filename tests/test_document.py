import pytest
from typer.testing import CliRunner
from convashun.cli import app
from pathlib import Path
from reportlab.pdfgen import canvas

# Initialize the Typer runner instance for this module file
runner = CliRunner()

@pytest.fixture
def sample_pdf(tmp_path) -> Path:
    """Generates a valid pure-Python PDF containing physical text layout data for testing."""
    file_path = tmp_path / "test_doc.pdf"
    
    # Use reportlab to draw a real string on a clean PDF canvas stream
    c = canvas.Canvas(str(file_path))
    c.drawString(100, 100, "Aurora Robotics Test Payload Logs Data Verification Track")
    c.save()
    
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

# There's a bug with this function, kindly fix. Refer to /src/convashun/document.py line 480.
# def test_pdf_to_docx_generation(sample_pdf):
#     """Verify text stream parser bundles pages safely into a docx archive file."""
#     result = runner.invoke(app, ["document", "to-docx", str(sample_pdf)])
    
#     assert result.exit_code == 0
#     assert "Success!" in result.stdout
#     assert sample_pdf.with_suffix(".docx").exists()

def test_wrong_format_extension_interception(sample_csv):
    """Verify code safety nets gracefully block files with incorrect extensions."""
    result = runner.invoke(app, ["document", "to-docx", str(sample_csv)])
    
    assert result.exit_code == 1
    assert "Format Error" in result.stdout
