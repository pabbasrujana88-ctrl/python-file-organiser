from pathlib import Path
import shutil
import logging
import argparse

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
}


def get_category(file_path):
    extension = file_path.suffix.lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def organise_folder(folder, dry_run=False):
    folder = Path(folder)

    if not folder.exists() or not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    log_file = folder / "organiser.log"

    logging.basicConfig(
        filename=str(log_file),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )

    for file_path in list(folder.iterdir()):
        if not file_path.is_file() or file_path == log_file:
            continue

        category = get_category(file_path)
        destination_folder = folder / category
        destination = destination_folder / file_path.name

        if destination.exists():
            print(f"Skipped: {file_path.name} (already exists)")
            logging.warning("Skipped: %s", file_path.name)
            continue

        if dry_run:
            print(f"Would move: {file_path.name} -> {category}")
            logging.info("DRY RUN: %s -> %s", file_path.name, category)
        else:
            try:
                destination_folder.mkdir(exist_ok=True)
                shutil.move(str(file_path), str(destination))
                print(f"Moved: {file_path.name} -> {category}")
                logging.info("Moved: %s -> %s", file_path.name, category)
            except OSError as error:
                print(f"Error moving {file_path.name}: {error}")
                logging.error("Error moving %s: %s", file_path.name, error)

    print("Organisation completed!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organise files by file type."
    )
    parser.add_argument("folder", help="Folder path to organise")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview moves without moving files"
    )

    args = parser.parse_args()
    organise_folder(args.folder, args.dry_run)