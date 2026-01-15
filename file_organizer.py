import os
from pathlib import Path

# Change this to the directory you want to organize
directory = Path.home() / "Downloads"

file_extensions = {
    "pdf": "PDF",
    "jpg": "Images",
    "png": "Images",
    "jpeg": "Images",
    "gif": "Images",
    "doc": "Documents",
    "docx": "Documents",
    "txt": "Documents",
    "csv": "Data",
    "xlsx": "Data",
    "zip": "Archives",
    "rar": "Archives",
    "exe": "Executables",
    "mp3": "Audio",
    "wav": "Audio",
    "mp4": "Videos",
    "wmv": "Videos",
    "avi": "Videos",
    "flv": "Videos",
    "pptx": "Presentations",
    "ppt": "Presentations"
}

def get_files(directory):
    basepath = Path(directory)
    files = []
    for entries in basepath.iterdir():
        if entries.is_file():
            print(entries.name)
            root, extension = os.path.splitext(entries.name)
            extension = extension[1:].lower()
            if extension in file_extensions:
                folder_name = file_extensions[extension]
                folder_path = basepath / folder_name
                if not folder_path.exists():
                    folder_path.mkdir()
                destination = folder_path / entries.name
                entries.rename(destination)
    return files

filter_files = get_files(directory)

print("Existing files:", filter_files)