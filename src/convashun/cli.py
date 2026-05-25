import typer
from rich.console import Console
from convashun import image, document

# Create the main Typer application
app = typer.Typer(
    name="Convashun",
    help="⚡ Ultra-fast cross-platform file conversion utility ⚡",
    add_completion=True,
)

# Initialize rich console for error and status printing
console = Console()

# Attach sub-modules as command groups
app.add_typer(document.app, name="document", help="Convert document formats (DOCX, PDF, TXT, etc.)")
app.add_typer(image.app, name="image", help="Convert image formats (PNG, JPG, WEBP, etc.)")

@app.callback()
def main():
    """
    Global settings or configurations can go here.
    This executes before any subcommand.
    """
    pass

if __name__ == "__main__":
    app()
