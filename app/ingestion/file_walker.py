#Purpose: Find files jarvis is allowed to index

from pathlib import Path

from app.config.settings import settings


def should_ignore_path(path: Path) -> bool:
    return any(part in settings.ignored_folders for part in path.parts)


def is_allowed_file(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in settings.allowed_file_extensions


def walk_files() -> list[Path]:
    files: list[Path] = []

    for folder in settings.folders_to_index:
        if not folder.exists():
            continue

        for path in folder.rglob("*"):
            if should_ignore_path(path):
                continue

            if is_allowed_file(path):
                files.append(path)

    return files

#For testing purposes
if __name__ == "__main__":
    found_files = walk_files()

    print(f"Found {len(found_files)} files:")
    for file_path in found_files[:20]:
        print(file_path)