import typer
import subprocess
import sys
import pandas as pd
import shutil
from pathlib import Path
from rich.console import Console
from pypdf import PdfReader
from docx import document

app = typer.Typer()
console = Console()


@app.command("to-pdf")
def to_pdf(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source document file (e.g., .docx, .doc, .odt, .rtf)"
    ),
):
    """
    Convert an incoming document file (DOCX/DOC/ODT) to PDF format.
    """
    console.print(f"[yellow]Processing:[/yellow] {input_path.name}...")
    
    # Cross-platform safe path modification
    output_path = input_path.with_suffix(".pdf")
    
    # 1. Locate LibreOffice on the user's system path dynamically
    # Windows uses 'soffice', Linux/macOS usually map to 'libreoffice' or 'soffice'
    cmd = shutil.which("libreoffice") or shutil.which("soffice")
    
    if not cmd:
        console.print("[bold red]Missing Dependency Error:[/bold red]")
        console.print("LibreOffice is required to convert office documents on your machine.")
        console.print("\n[yellow]How to install it:[/yellow]")
        console.print("• [bold]macOS:[/bold] `brew install libreoffice`")
        console.print("• [bold]Linux (Ubuntu/Debian):[/bold] `sudo apt install libreoffice`")
        console.print("• [bold]Windows:[/bold] Install via winget: `winget install LibreOffice.LibreOffice` or download manually.")
        raise typer.Exit(code=1)
        
    try:
        # 2. Run the cross-platform headless conversion command
        # This reads the document, runs in the background, and generates a clean PDF
        subprocess.run([
            cmd, 
            "--headless", 
            "--convert-to", "pdf", 
            str(input_path),
            "--outdir", str(input_path.parent)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        console.print(f"[bold green]Success![/bold green] Saved to {output_path}")
    except subprocess.CalledProcessError as e:
        console.print(f"[bold red]LibreOffice engine failed to process the file:[/bold red] {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[bold red]Error converting file:[/bold red] {e}")
        raise typer.Exit(code=1)


@app.command("pptx-to-pdf")
def pptx_to_pdf(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source PowerPoint (.pptx or .ppt) file"
    ),
):
    """
    Convert an incoming PowerPoint presentation (PPTX/PPT) to PDF format.
    """
    # Defensive check: Ensure they are actually passing a presentation file
    if input_path.suffix.lower() not in (".pptx", ".ppt"):
        console.print("[bold red]Format Error:[/bold red] This command only supports converting .pptx or .ppt files to .pdf.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Processing Presentation:[/yellow] {input_path.name}...")
    
    # Cross-platform safe path modification
    output_path = input_path.with_suffix(".pdf")
    
    # 1. Locate LibreOffice dynamically on the user's system path
    cmd = shutil.which("libreoffice") or shutil.which("soffice")
    
    if not cmd:
        console.print("[bold red]Missing Dependency Error:[/bold red]")
        console.print("LibreOffice is required to convert presentation files on your machine.")
        console.print("\n[yellow]How to install it:[/yellow]")
        console.print("• [bold]macOS:[/bold] `brew install libreoffice`")
        console.print("• [bold]Linux (Ubuntu/Debian):[/bold] `sudo apt install libreoffice`")
        console.print("• [bold]Windows:[/bold] Install via winget: `winget install LibreOffice.LibreOffice` or download manually.")
        raise typer.Exit(code=1)
        
    try:
        # 2. Run the cross-platform headless conversion command
        # LibreOffice reads presentation slide structures natively and flattens them cleanly
        subprocess.run([
            cmd, 
            "--headless", 
            "--convert-to", "pdf", 
            str(input_path),
            "--outdir", str(input_path.parent)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        console.print(f"[bold green]Success![/bold green] Saved presentation to {output_path}")
    except subprocess.CalledProcessError as e:
        console.print(f"[bold red]LibreOffice engine failed to process the presentation:[/bold red] {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[bold red]Error converting presentation file:[/bold red] {e}")
        raise typer.Exit(code=1)

        import pandas as pd


@app.command("csv-to-xlsx")
def csv_to_xlsx(input_path: Path = typer.Argument(..., exists=True)):
    """Convert a flat CSV log file into an Excel Spreadsheet (.xlsx)."""
    if input_path.suffix.lower() != ".csv":
        console.print("[bold red]Format Error:[/bold red] This command only supports converting .csv files.")
        raise typer.Exit(code=1)
    output_path = input_path.with_suffix(".xlsx")
    try:
        df = pd.read_csv(input_path)
        df.to_excel(output_path, index=False, engine='openpyxl')
        console.print(f"[bold green]Success![/bold green] Spreadsheet saved to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Data processing failed:[/bold red] {e}")


@app.command("xlsx-to-csv")
def xlsx_to_csv(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source Excel (.xlsx) spreadsheet"
    ),
    sheet_name: str = typer.Option(
        "0", 
        "--sheet", "-s", 
        help="Name or index of the spreadsheet tab to extract"
    ),
):
    """
    Flatten a structured Excel Spreadsheet (.xlsx) sheet into a raw data CSV file.
    """
    if input_path.suffix.lower() != ".xlsx":
        console.print("[bold red]Format Error:[/bold red] This command only supports converting .xlsx files.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Flattening spreadsheet records:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".csv")
    
    try:
        # Convert numeric string token to raw integer index dynamically
        parsed_sheet = int(sheet_name) if sheet_name.isdigit() else sheet_name
        
        # Pull data layout using openpyxl engine underneath pandas
        df = pd.read_excel(input_path, sheet_name=parsed_sheet, engine="openpyxl")
        
        # Save output records with standard comma-separation formatting
        df.to_csv(output_path, index=False)
        
        console.print(f"[bold green]Success![/bold green] Extracted data saved to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Flattening procedure failed:[/bold red] {e}")
        raise typer.Exit(code=1)


@app.command("to-csv")
def to_csv(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source Excel (.xlsx) file"
    ),
    sheet_name: str = typer.Option(
        "0", 
        "--sheet", "-s", 
        help="Name or 0-based index of the Excel sheet to convert"
    ),
):
    """
    Convert an Excel Spreadsheet (.xlsx) sheet into a raw data CSV file.
    """
    if input_path.suffix.lower() != ".xlsx":
        console.print("[bold red]Format Error:[/bold red] This command only supports converting .xlsx files.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Extracting spreadsheet data:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".csv")
    
    try:
        # Convert numeric string index to int if applicable
        parsed_sheet = int(sheet_name) if sheet_name.isdigit() else sheet_name
        
        # Read the Excel file via openpyxl engine
        df = pd.read_excel(input_path, sheet_name=parsed_sheet, engine="openpyxl")
        
        # Save to CSV without the arbitrary row index numbers
        df.to_csv(output_path, index=False)
        
        console.print(f"[bold green]Success![/bold green] Extracted data saved to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Data extraction failed:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command("to-xlsx")
def to_xlsx(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source CSV file"
    ),
):
    """
    Convert flat CSV raw rows into a structured Excel Spreadsheet (.xlsx).
    """
    if input_path.suffix.lower() != ".csv":
        console.print("[bold red]Format Error:[/bold red] This command only supports converting .csv files.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Structuring spreadsheet layout:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".xlsx")
    
    try:
        # Read raw tabular rows
        df = pd.read_csv(input_path)
        
        # Stream down directly into openpyxl formatting engine
        df.to_excel(output_path, index=False, engine="openpyxl")
        
        console.print(f"[bold green]Success![/bold green] Spreadsheet saved to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Spreadsheet composition failed:[/bold red] {e}")
        raise typer.Exit(code=1)


def install_tex_engine_automatically():
    """Triggers the operating system's native package manager to install a lightweight CLI TeX engine."""
    console.print("\n[yellow]Attempting to bootstrap a lightweight TeX layout engine for you...[/yellow]")
    
    try:
        if sys.platform == "win32":
            console.print("[blue]Running Windows Package Manager (winget) for MiKTeX...[/blue]")
            # Triggers a clean, silent install of the core minimal Windows TeX compilation engine
            subprocess.run(["winget", "install", "MiKTeX.MiKTeX", "--silent"], check=True)
            
        elif sys.platform == "darwin":
            console.print("[blue]Running macOS Homebrew for BasicTeX (Lightweight distribution)...[/blue]")
            # Installs a minimal ~100MB CLI-only distribution instead of the multi-gigabyte full MacTeX package
            subprocess.run(["brew", "install", "--cask", "basictex"], check=True)
            
        else:  # Linux (Ubuntu / Debian target check)
            if shutil.which("apt-get"):
                console.print("[blue]Running Linux Advanced Package Tool (apt) for lightweight texlive-base...[/blue]")
                subprocess.run(["sudo", "apt-get", "update"], check=True)
                subprocess.run(["sudo", "apt-get", "install", "-y", "texlive-latex-base"], check=True)
            else:
                raise RuntimeError("Unsupported Linux package distribution manager.")
                
        console.print("[bold green]Success![/bold green] TeX compilation engine installation complete.")
        console.print("[yellow]Note: Please restart your terminal window for the system path variables to take effect.[/yellow]")
        
    except Exception as e:
        console.print(f"[bold red]Auto-installation failed:[/bold red] {e}")
        console.print("[yellow]Please configure a compiler (like MiKTeX or TeX Live) manually on your path.[/yellow]")


@app.command("tex-to-pdf")
def tex_to_pdf(
    input_path: Path = typer.Argument(
        ..., exists=True, file_okay=True, dir_okay=False, readable=True,
        help="Path to the source LaTeX (.tex) typesetting file"
    ),
):
    """
    Compile a LaTeX (.tex) typesetting file into a high-fidelity PDF document.
    """
    if input_path.suffix.lower() != ".tex":
        console.print("[bold red]Format Error:[/bold red] This command only supports .tex files.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Typesetting document layout:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".pdf")
    
    # Locate native cross-platform latex binary mapping paths dynamically
    cmd = shutil.which("pdflatex") or shutil.which("latexmk")
    
    if not cmd:
        console.print("[bold red]Missing Dependency Error:[/bold red] A native TeX compiler layout engine was not found.")
        
        # Interactive Helper Selector
        confirm = typer.confirm("Would you like convashun to automatically install a lightweight TeX engine via your system package manager?")
        if confirm:
            install_tex_engine_automatically()
            raise typer.Exit(code=0)
        else:
            console.print("[red]Compilation aborted because system dependencies are missing.[/red]")
            raise typer.Exit(code=1)
        
    try:
        # Run the native compiler safely in non-interactive batch mode
        # It suppresses hanging user confirmation alerts if errors exist in the raw document layout
        subprocess.run([
            cmd, 
            "-interaction=nonstopmode", 
            f"-output-directory={str(input_path.parent)}",
            str(input_path)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Clean up ancillary layout compilation log files generated by native TeX tools (.log, .aux)
        for ext in (".aux", ".log", ".out"):
            temp_file = input_path.with_suffix(ext)
            if temp_file.exists():
                temp_file.unlink()
                
        console.print(f"[bold green]Success![/bold green] PDF compiled cleanly to {output_path}")
    except subprocess.CalledProcessError as e:
        console.print(f"[bold red]LaTeX engine failed to process the document structures:[/bold red] {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[bold red]Error converting file:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command("tex-to-pdf-native")
def tex_to_pdf_native(input_path: Path = typer.Argument(..., exists=True)):
    """Compile LaTeX to PDF using the local system engine."""
    if input_path.suffix.lower() != ".tex":
        console.print("[bold red]Format Error:[/bold red] Target must be a LaTex file.")
        raise typer.Exit(code=1)
    cmd = shutil.which("pdflatex")
    
    if not cmd:
        console.print("[bold red]Missing Dependency Error:[/bold red]")
        console.print("A native TeX compiler (`pdflatex`) is required for this command.")
        console.print("\n[yellow]How to install it:[/yellow]")
        console.print("• [bold]macOS:[/bold] `brew install --cask mactex-no-gui`")
        console.print("• [bold]Linux (Ubuntu):[/bold] `sudo apt install texlive-latex-base`")
        console.print("• [bold]Windows:[/bold] Install MikTeX from `miktex.org`")
        raise typer.Exit(code=1)
        
    try:
        # Execute the compiler tool inside the directory where the target file exists
        subprocess.run([
            cmd, 
            "-interaction=nonstopmode", 
            "-output-directory", str(input_path.parent),
            str(input_path)
        ], check=True, stdout=subprocess.DEVNULL)
        console.print(f"[bold green]Success![/bold green] Compiled via system engine.")
    except Exception as e:
        console.print(f"[bold red]Compilation crashed:[/bold red] {e}")

def install_libreoffice_automatically():
    """Triggers the operating system's native package manager to install LibreOffice."""
    console.print("\n[yellow]Attempting to bootstrap LibreOffice for you...[/yellow]")
    
    try:
        if sys.platform == "win32":
            console.print("[blue]Running Windows Package Manager (winget)...[/blue]")
            # Executes Windows' official built-in app installer
            subprocess.run(["winget", "install", "LibreOffice.LibreOffice", "--silent"], check=True)
            
        elif sys.platform == "darwin":
            console.print("[blue]Running macOS Homebrew...[/blue]")
            subprocess.run(["brew", "install", "--cask", "libreoffice"], check=True)
            
        else:  # Linux (Ubuntu / Debian target check)
            if shutil.which("apt-get"):
                console.print("[blue]Running Linux Advanced Package Tool (apt)...[/blue]")
                subprocess.run(["sudo", "apt-get", "update"], check=True)
                subprocess.run(["sudo", "apt-get", "install", "-y", "libreoffice"], check=True)
            else:
                raise RuntimeError("Unsupported Linux package distribution manager.")
                
        console.print("[bold green]Success![/bold green] LibreOffice installation completed.")
        console.print("[yellow]Note: Please restart your terminal window for the system path changes to take effect.[/yellow]")
        
    except Exception as e:
        console.print(f"[bold red]Auto-installation failed:[/bold red] {e}")
        console.print("[yellow]Please download LibreOffice manually from https://libreoffice.org[/yellow]")



@app.command("pptx-to-pdf")
def pptx_to_pdf(
    input_path: Path = typer.Argument(
        ..., 
        exists=True, 
        file_okay=True, 
        dir_okay=False, 
        readable=True,
        help="Path to the source PowerPoint (.pptx or .ppt) file"
    ),
):
    """
    Convert a PowerPoint presentation (PPTX/PPT) to PDF format cleanly.
    """
    if input_path.suffix.lower() not in (".pptx", ".ppt"):
        console.print("[bold red]Format Error:[/bold red] This command only supports .pptx or .ppt files.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Processing Presentation:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".pdf")
    
    # Locate LibreOffice dynamically on the user's system path
    cmd = shutil.which("libreoffice") or shutil.which("soffice")
    if not cmd:
        console.print("[bold red]Missing Dependency Error:[/bold red] LibreOffice is required to handle Office file layouts.")
        
        # Interactive Prompt to make life easier for the user
        confirm = typer.confirm("Would you like convashun to automatically install LibreOffice via your system package manager?")
        if confirm:
            install_libreoffice_automatically()
            raise typer.Exit(code=0)
        else:
            console.print("[red]Conversion aborted because system dependencies are missing.[/red]")
            raise typer.Exit(code=1)
        
    try:
        subprocess.run([
            cmd, "--headless", "--convert-to", "pdf", 
            str(input_path), "--outdir", str(input_path.parent)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        console.print(f"[bold green]Success![/bold green] Saved presentation to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Conversion failed:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command("to-markdown")
def to_markdown(
    input_path: Path = typer.Argument(..., exists=True, file_okay=True, dir_okay=False)
):
    """
    Extract text contents from a PDF file into clean Markdown formatting (.md).
    """
    if input_path.suffix.lower() != ".pdf":
        console.print("[bold red]Format Error:[/bold red] Target must be a PDF file.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Extracting text layouts:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".md")
    
    try:
        # pypdf is 100% pure Python, no C++ compilation or DLL required
        reader = PdfReader(input_path)
        markdown_lines = [f"# Document: {input_path.stem}\n"]
        
        for i, page in enumerate(reader.pages, 1):
            text = page.extract_text()
            if text.strip():
                markdown_lines.append(f"## Page {i}\n{text}\n")
                
        output_path.write_text("\n".join(markdown_lines), encoding="utf-8")
        console.print(f"[bold green]Success![/bold green] Extracted text layout to {output_path}")
    except Exception as e:
        console.print(f"[bold red]Markdown parsing failed:[/bold red] {e}")
        raise typer.Exit(code=1)


@app.command("to-docx")
def to_docx(
    input_path: Path = typer.Argument(..., exists=True, file_okay=True, dir_okay=False)
):
    """
    Convert flat PDF text segments directly into an editable Word Document (.docx).
    """
    if input_path.suffix.lower() != ".pdf":
        console.print("[bold red]Format Error:[/bold red] Target file must be a PDF.")
        raise typer.Exit(code=1)

    console.print(f"[yellow]Building document tables:[/yellow] {input_path.name}...")
    output_path = input_path.with_suffix(".docx")
    
    try:
        reader = PdfReader(input_path)
        doc = Document()
        doc.add_heading(input_path.stem, level=0)
        
        has_content = False
        for page in reader.pages:
            text = page.extract_text()
            if text and text.strip():
                doc.add_paragraph(text)
                has_content = True
            else:
                # Safe fallback option: ensures python-docx always has a structural 
                # paragraph element layer to bind to when saving the file data
                doc.add_paragraph("[Empty Page or Unextractable Layout Text Element]")
                
        doc.save(output_path)
        console.print(f"[bold green]Success![/bold green] Document compiled cleanly to {output_path}")
    except Exception as e:
        console.print(f"[bold red]DOCX composition failed:[/bold red] {e}")
        raise typer.Exit(code=1)
