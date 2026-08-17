from pathlib import Path


def load_text_file(file_path):
    path = Path(file_path)

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    return text