from typer.testing import CliRunner
from convashun.cli import app
import pytest

runner = CliRunner()

def test_to_png_conversion(sample_png):
    """Ensure we can parse input paths and successfully output a clean PNG."""
    result = runner.invoke(app, ["image", "to-png", str(sample_png)])
    
    assert result.exit_code == 0
    assert "Success!" in result.stdout
    assert sample_png.with_suffix(".png").exists()

def test_to_webp_quality_bounds(sample_png):
    """Ensure the --quality option throws an error if it falls outside 1-100 bounds."""
    result = runner.invoke(app, ["image", "to-webp", str(sample_png), "--quality", "150"])
    
    # Asserting that an argument validation boundary triggers an exit
    assert result.exit_code != 0

def test_missing_file_throws_error():
    """Ensure providing a path that doesn't exist triggers an explicit Typer error."""
    result = runner.invoke(app, ["image", "to-png", "non_existent_file.jpg"])
    
    # Typer returns a non-zero code and logs an error card layout
    assert result.exit_code != 0
    assert "error" in result.stdout.lower()
