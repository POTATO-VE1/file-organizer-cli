# Automated File Organizer CLI

A fast and efficient Python script that automatically categorizes and sorts messy directories. It scans files and moves them into organized folders based on their file extensions.

## Features
- Automatically creates folders for Images, Documents, Archives, Audio, Video, and Code.
- Unrecognized files are moved to an "Others" folder.
- Built using Python's native `os` and `shutil` modules—no external dependencies required.
- Easy to use via the command line.

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/POTATO-VE1/file-organizer-cli.git
   cd file-organizer-cli
   ```
2. Run the script and pass the path of the folder you want to organize. If you don't pass a path, it will organize the current folder.
   ```bash
   # To organize a specific folder (e.g., your Downloads folder)
   python organize.py ~/Downloads

   # To organize the current folder
   python organize.py
   ```

## Requirements
- Python 3.x

## License
MIT License
