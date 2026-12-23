"""
File Organizer: sorts a messy folder into neat subfolders.

Usage:
    python file_organizer.py "C:/Users/me/Downloads"
    python file_organizer.py "C:/Users/me/Downloads" --dry-run
    python file_organizer.py "C:/Users/me/Downloads" --by-date

Uses only the Python standard library. Never deletes or overwrites a file.
"""

import argparse
import csv
import shutil
from datetime import datetime
from pathlib import Path

CATEGORIES = {
    "Images":    {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".heic", ".tiff"},
    "Videos":    {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"},
    "PDFs":      {".pdf"},
    "Documents": {".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".csv", ".ppt", ".pptx", ".md"},
    "Archives":  {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Audio":     {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "Code":      {".py", ".js", ".ts", ".html", ".css", ".json", ".java", ".c", ".cpp", ".php", ".sql"},
}
REPORT_NAME = "report.csv"


def category_for(file: Path) -> str:
    ext = file.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if ext in extensions:
            return name
    return "Others"


def unique_destination(dest: Path) -> Path:
    """If dest exists, return 'name (1).ext', 'name (2).ext', ... so nothing is overwritten."""
    if not dest.exists():
        return dest
    counter = 1
    while True:
        candidate = dest.with_name(f"{dest.stem} ({counter}){dest.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def human_size(num_bytes: int) -> str:
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def organize(folder: Path, by_date: bool, dry_run: bool):
    files = [f for f in folder.iterdir() if f.is_file() and f.name != REPORT_NAME]
    if not files:
        print("No files to organize.")
        return []

    planned_names = set()
    moves = []
    for file in sorted(files):
        if by_date:
            modified = datetime.fromtimestamp(file.stat().st_mtime)
            target_dir = folder / str(modified.year) / f"{modified.month:02d}"
        else:
            target_dir = folder / category_for(file)

        dest = unique_destination(target_dir / file.name)
        # also avoid clashes between files planned in this same run
        while str(dest).lower() in planned_names:
            dest = dest.with_name(f"{dest.stem} (1){dest.suffix}")
            dest = unique_destination(dest)
        planned_names.add(str(dest).lower())

        size = file.stat().st_size
        moves.append((file, dest, size))

        action = "WOULD MOVE" if dry_run else "MOVED"
        print(f"{action}: {file.name}  ->  {dest.relative_to(folder)}  ({human_size(size)})")

        if not dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(dest))

    return moves


def write_report(folder: Path, moves, dry_run: bool):
    report = folder / REPORT_NAME
    with report.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["old_path", "new_path", "size_bytes", "size", "time", "mode"])
        now = datetime.now().isoformat(timespec="seconds")
        for old, new, size in moves:
            writer.writerow([str(old), str(new), size, human_size(size), now, "dry-run" if dry_run else "moved"])
    print(f"\nReport saved: {report}")


def main():
    parser = argparse.ArgumentParser(description="Organize files in a folder by type or by date.")
    parser.add_argument("folder", help="Folder to organize")
    parser.add_argument("--by-date", action="store_true", help="Organize into Year/Month folders")
    parser.add_argument("--dry-run", action="store_true", help="Only show what would happen")
    args = parser.parse_args()

    folder = Path(args.folder).expanduser().resolve()
    if not folder.is_dir():
        raise SystemExit(f"Folder not found: {folder}")

    print(f"Organizing: {folder}\n" + ("(dry run: nothing will be moved)\n" if args.dry_run else ""))
    moves = organize(folder, args.by_date, args.dry_run)
    if moves:
        write_report(folder, moves, args.dry_run)
        print(f"{len(moves)} files {'would be' if args.dry_run else 'were'} organized.")


if __name__ == "__main__":
    main()
