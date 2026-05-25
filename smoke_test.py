import subprocess
import sys
from pathlib import Path

def print_step(msg: str):
    print(f"\n🟢 [SMOKE TEST] {msg}")

def print_success(msg: str):
    print(f"✅ SUCCESS: {msg}")

def print_failure(msg: str):
    print(f"❌ FAILURE: {msg}")
    sys.exit(1)

def main():
    print_step("Initializing cross-platform CLI validation pipeline...")
    
    # 1. Verify the runtime can execute 'uv' and resolve project status
    try:
        subprocess.run(["uv", "--version"], check=True, stdout=subprocess.DEVNULL)
        print_success("Verified local 'uv' package environment tool binary mapping.")
    except Exception:
        print_failure("'uv' is not installed or missing from system path variables.")

    # 2. Rebuild local dependency hooks and clear legacy sync tracks
    print_step("Syncing dependency configurations and updating editable build links...")
    try:
        subprocess.run(["uv", "sync"], check=True)
        print_success("Package tracking indexes updated smoothly.")
    except subprocess.CalledProcessError as e:
        print_failure(f"Failed to sync isolated project state environment configurations: {e}")

    # 3. Test basic CLI entry point invocation 
    print_step("Testing global entry script invocation layout ('uv run convert --help')...")
    try:
        result = subprocess.run(
            ["uv", "run", "convert", "--help"],
            capture_output=True,
            text=True,
            check=True
        )
        # Check for your unique project headline to ensure it's executing YOUR tool
        # if "Ultra-fast cross-platform file conversion utility" in result.stdout:
        if "A Ultra-fast, zero-config, cross-platform file conversion utility optimized for developers, documentation teams, and automated robotics data pipelines." in result.stdout:
            print_success("Main CLI command group entry point resolved and answered correctly!")
        else:
            print_failure(f"The 'convert' command answered, but returned an unexpected payload:\n{result.stdout}")
    except subprocess.CalledProcessError as e:
        print_failure(f"CLI invocation crashed or returned a non-zero exit status:\n{e.stderr}")

    # 4. Test image subcommand navigation track
    print_step("Testing image submodule command mapping ('uv run convert image --help')...")
    try:
        result = subprocess.run(
            ["uv", "run", "convert", "image", "--help"],
            capture_output=True,
            text=True,
            check=True
        )
        if "to-png" in result.stdout and "to-webp" in result.stdout:
            print_success("Image format conversion subcommands registered correctly.")
        else:
            print_failure(f"Image commands routing appears corrupted or incomplete:\n{result.stdout}")
    except subprocess.CalledProcessError as e:
        print_failure(f"Image subcommand group navigation failed:\n{e.stderr}")

    # 5. Test document subcommand navigation track
    print_step("Testing document submodule command mapping ('uv run convert document --help')...")
    try:
        result = subprocess.run(
            ["uv", "run", "convert", "document", "--help"],
            capture_output=True,
            text=True,
            check=True
        )
        if "to-xlsx" in result.stdout and "to-markdown" in result.stdout:
            print_success("Document and data layout conversion subcommands registered correctly.")
        else:
            print_failure(f"Document commands routing appears corrupted or incomplete:\n{result.stdout}")
    except subprocess.CalledProcessError as e:
        print_failure(f"Document subcommand group navigation failed:\n{e.stderr}")

    print_step("All system entry routes verified successfully! Your application environment is healthy. 🎉")

if __name__ == "__main__":
    main()
