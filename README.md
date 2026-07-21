# PDF Organizer

A Python command-line utility that automatically moves PDF files from a specified source folder to a specified destination folder.

## Features

- Move all PDF files from one folder to another
- Automatically creates the destination folder if it doesn't exist
- Prevents overwriting duplicate filenames
- Cross-platform (Windows, macOS, Linux)
- Simple command-line interface

## Technologies

- Python 3
- pathlib
- shutil
- argparse

## Usage

```bash
python organizer.py <source_folder> <destination_folder>