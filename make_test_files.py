"""Creates a 'messy_folder' with 30 sample files so you can test safely."""
from pathlib import Path

names = [
    "holiday.jpg", "logo.png", "screenshot.png", "banner.webp", "photo.jpeg",
    "intro.mp4", "reel_final.mov", "clip.mkv",
    "invoice.pdf", "contract.pdf", "catalog.pdf",
    "notes.txt", "report.docx", "budget.xlsx", "clients.csv", "slides.pptx",
    "backup.zip", "assets.rar", "old_project.7z",
    "song.mp3", "voice_note.m4a", "podcast.wav",
    "script.py", "index.html", "style.css", "data.json",
    "setup.exe", "unknown.xyz", "notes (copy).txt", "logo_v2.png",
]
folder = Path("messy_folder")
folder.mkdir(exist_ok=True)
for name in names:
    (folder / name).write_text(f"sample file: {name}\n", encoding="utf-8")
print(f"Created {len(names)} files in {folder.resolve()}")
