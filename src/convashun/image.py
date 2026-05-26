import typer
import subprocess
import shutil
from PIL import Image
from pathlib import Path
from rich.console import Console

app = typer.Typer()
console = Console()

@app.command("to-png")
def to_png(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source image file"
    ),
    optimize: bool = typer.Option(
        False, 
        "--optimize", "-o", 
        help="Optimize the PNG file size (takes slightly longer to save)"
    ),
):
    """
    Convert any incoming image file to PNG format.
    """
    console.print(f"[yellow]Processing:[/yellow] {input_path.name}...")
    
    # Cross-platform safe path modification
    output_path = input_path.with_suffix(".png")
    
    try:
        with Image.open(input_path) as img:
            if img.mode == "CMYK":
                img = img.convert("RGB")
                
            img.save(output_path, format="PNG", optimize=optimize)
        console.print(f"[bold green]Success![/bold green] Saved to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Error converting file:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command("to-webp")
def to_png(
    input_path: List[Path] = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source image file"
    ),
    quality: int = typer.Option(
        90, 
        "--quality", "-q", 
        min=1, max=100, 
        help="Compression quality (1-100). 100 means lossless."
    ),
):
    """
    Convert any incoming image file to WEBP format.
    """
    console.print(f"[yellow]Processing:[/yellow] {input_path.name}...")
    
    # Cross-platform safe path modification
    output_path = input_path.with_suffix(".webp")
    
    try:
        with Image.open(input_path) as img:
            if img.mode == "CMYK":
                img = img.convert("RGB")
                
            img.save(output_path, format="WEBP", quality=quality)

        console.print(f"[bold green]Success![/bold green] Saved to {output_path} (Quality: {quality})")
    except Exception as e:
        console.print(f"[bold red]Error converting file:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command("to-jpg")
def to_jpg(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source image file"
    ),
    quality: int = typer.Option(
        85, 
        "--quality", "-q", 
        min=1, max=100, 
        help="JPEG compression quality (1-100)"
    ),
):
    """
    Convert any incoming image file to JPG format.
    """
    console.print(f"[yellow]Processing:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".jpg")
    
    try:
        with Image.open(input_path) as img:
            # Crucial: If the input has transparency (RGBA or P), 
            # we must flatten it onto a solid background color (white)
            if img.mode in ("RGBA", "P"):
                background = Image.new("RGB", img.size, (255, 255, 255))
                # Paste the transparent image on top of the white background
                background.paste(img, mask=img.convert("RGBA").split()[3])
                img = background
            elif img.mode == "CMYK":
                img = img.convert("RGB")
                
            img.save(output_path, format="JPEG", quality=quality)
            
        console.print(f"[bold green]Success![/bold green] Saved to {output_path} (Quality: {quality})")
    except Exception as e:
        console.print(f"[bold red]Error converting file:[/bold red] {e}")
        raise typer.Exit(code=1)