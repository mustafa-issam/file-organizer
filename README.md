# File Organizer: Clean Any Messy Folder in Seconds

A Python script that sorts hundreds or thousands of files into neat folders by type (or by date), safely, with a full report of every move.

![Before and after](screenshots/before_after.png)

## Features

- Sorts files into **Images, Videos, PDFs, Documents, Archives, Audio, Code, Others**
- `--by-date` organizes into **Year/Month** folders instead
- `--dry-run` shows exactly what would happen, without moving anything
- **Never overwrites or deletes:** if a name already exists it becomes `name (1).ext`, `name (2).ext`...
- Writes `report.csv` with old path, new path, size and time for every file
- Uses only the Python standard library: nothing to install

## How to run

```bash
# 1) create a safe test folder with 30 sample files
python make_test_files.py

# 2) preview
python file_organizer.py messy_folder --dry-run

# 3) organize for real
python file_organizer.py messy_folder

# or organize by date
python file_organizer.py messy_folder --by-date
```

## How this saves time for a business

- **Offices and accountants:** sort thousands of scanned invoices, contracts and reports automatically
- **Photographers and content creators:** organize shoots by year and month
- **Shared drives:** clean up a messy shared folder in one run, with a report of what moved where
- Can be extended to **rename files in bulk**, sort by client name, or run every night on a schedule

## Tech

Python 3 · pathlib · shutil · argparse · csv (standard library only)

---
*Portfolio concept project by [Mustafa Issam](https://www.linkedin.com/in/mustafa-issam).*
