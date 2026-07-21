"""
PDF Organizer

This program moves all PDF files from a source folder
to a destination folder.

Usage:
python organizer.py <source_folder> <destination_folder>

Example:
python organizer.py "C:\\Users\\Sanaa\\Downloads" "C:\\Users\\Sanaa\\Documents\\PDFs"
"""

from pathlib import Path
import shutil
import argparse


def get_pdf_files(source_folder):
    """
    Returns a list of all PDF files in the source folder.
    """
    pdf_files = []

    # Loop through everything in the source folder
    for file in source_folder.iterdir():

        # Only keep files that end with .pdf
        if file.is_file() and file.suffix.lower() == ".pdf":
            pdf_files.append(file)

    return pdf_files


def get_unique_destination(destination):
    """
    Prevents overwriting files with the same name.

    Example:
        Resume.pdf
        Resume_1.pdf
        Resume_2.pdf
    """

    counter = 1

    # Keep changing the filename until one doesn't exist
    while destination.exists():

        destination = (
            destination.parent /
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        counter += 1

    return destination


def move_pdfs(pdf_files, destination_folder):
    """
    Moves every PDF into the destination folder.
    """

    moved = 0

    for pdf in pdf_files:

        # Create the destination path
        destination = destination_folder / pdf.name

        # Prevent duplicate filenames
        destination = get_unique_destination(destination)

        try:
            shutil.move(str(pdf), str(destination))
            print(f"Moved: {pdf.name}")
            moved += 1

        except Exception as error:
            print(f"Could not move {pdf.name}: {error}")

    return moved


def main():
    """
    Main program.
    """

    # Create the command-line parser
    parser = argparse.ArgumentParser(
        description="Move all PDF files from one folder to another."
    )

    # Source folder
    parser.add_argument(
        "source",
        help="Folder containing PDF files"
    )

    # Destination folder
    parser.add_argument(
        "destination",
        help="Folder where PDFs will be moved"
    )

    args = parser.parse_args()

    source_folder = Path(args.source)
    destination_folder = Path(args.destination)

    # Check if the source folder exists
    if not source_folder.exists():
        print("Error: Source folder does not exist.")
        return

    # Create destination folder if necessary
    destination_folder.mkdir(parents=True, exist_ok=True)

    print("\nScanning for PDF files...\n")

    pdf_files = get_pdf_files(source_folder)

    # If no PDFs were found
    if len(pdf_files) == 0:
        print("No PDF files found.")
        return

    print(f"Found {len(pdf_files)} PDF(s).\n")
    print("Moving files...\n")

    moved = move_pdfs(pdf_files, destination_folder)

    print("\nDone!")
    print(f"{moved} PDF(s) moved successfully.")


# Run the program
if __name__ == "__main__":
    main()