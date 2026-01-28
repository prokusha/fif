from PyQt6.QtWidgets import QFileDialog
from pathlib import Path

def open_explorer() -> str:
    dir_path = QFileDialog.getExistingDirectory()
    return dir_path

def scan_folder(dir_path) -> List[str]:
    path = Path(dir_path)
    return list(path.glob(f"*{".txt"}"))

def read_file(file_path) -> str:
    try:
        return file_path.read_text(encoding='utf-8')
    except Exception as e:
        return f"Ошибка при чтении: {e}"

def get_query_files(files_paths: list[str], query: str) -> List[int]:
    indices = []
    if not query or not files_paths:
        return indices
    for i, file_path in enumerate(files_paths):
        try:
            if query in file_path.read_text(encoding='utf-8').lower():
                indices.append(i)
        except:
            continue
    return indices


