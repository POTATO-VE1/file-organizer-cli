import os
import shutil
import argparse

# Dictionary mapping folder names to their respective file extensions
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Video": [".mp4", ".mkv", ".avi", ".mov"],
    "Code": [".py", ".c", ".cpp", ".js", ".html", ".css", ".java"]
}

def organize_directory(path):
    if not os.path.isdir(path):
        print(f"Error: The path '{path}' is not a valid directory.")
        return

    print(f"Organizing files in: {path}\n")
    moved_count = 0

    # Scan through all files in the given directory
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        # Skip if it's a directory
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Find the appropriate folder for the file extension
        target_folder = "Others"
        for folder, extensions in FILE_TYPES.items():
            if ext in extensions:
                target_folder = folder
                break

        # Create target folder if it doesn't exist
        target_path = os.path.join(path, target_folder)
        if not os.path.exists(target_path):
            os.makedirs(target_path)

        # Move the file
        destination = os.path.join(target_path, filename)
        try:
            shutil.move(file_path, destination)
            print(f"Moved: {filename} -> {target_folder}/")
            moved_count += 1
        except Exception as e:
            print(f"Failed to move {filename}: {e}")

    print(f"\n✅ Organization complete! Moved {moved_count} files.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Automated File Organizer CLI")
    parser.add_argument("directory", nargs="?", default=".", help="The directory path to organize (defaults to current directory)")
    args = parser.parse_args()
    
    organize_directory(args.directory)
