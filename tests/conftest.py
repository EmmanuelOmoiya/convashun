import pytest
from pathlib import Path
from PIL import Image

@pytest.fixture
def temp_dir(tmp_path) -> Path:
    """Provides a cross-platform isolated temporary directory for file processing."""
    return tmp_path

@pytest.fixture
def sample_png(temp_dir) -> Path:
    """Generates a real, tiny transparent PNG file for testing."""
    file_path = temp_dir / "input_image.png"
    img = Image.new("RGBA", (50, 50), (255, 0, 0, 128))
    img.save(file_path, "PNG")
    return file_path

@pytest.fixture
def sample_csv(temp_dir) -> Path:
    """Generates a mock tabular CSV file for spreadsheet testing."""
    file_path = temp_dir / "data.csv"
    file_path.write_text("id,name,value\n1,sensor_a,4.2\n2,sensor_b,9.1", encoding="utf-8")
    return file_path

@pytest.fixture
def sample_md(temp_dir) -> Path:
    """Generates a sample Markdown file for documentation testing."""
    file_path = temp_dir / "doc.md"
    file_path.write_text("# Aurora Robotics\nTelemetry data logs.", encoding="utf-8")
    return file_path
