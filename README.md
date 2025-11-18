# CSV Cleaner (`wash_csv.py`)

A small Python utility to remove CSV lines that contain consecutive commas (for example `,,,,`).

Features:
- Remove lines that contain N or more consecutive commas (default N=4).
- Remove blank/empty lines.
- Write output to a new file with `_cleaned` suffix or replace the original with `--inplace`.

Usage examples (PowerShell on Windows):

Run and write to a new file next to the original:

```powershell
python .\wash_csv.py 'C:\path\to\file.csv'
```

Specify minimum consecutive commas (e.g. 5):

```powershell
python .\wash_csv.py 'C:\path\to\file.csv' --min-commas 5
```

Replace the original file in-place (safe temporary file used):

```powershell
python .\wash_csv.py 'C:\path\to\file.csv' --inplace
```

Notes:
- The script uses a simple substring match for consecutive commas. It does not parse CSV fields or respect quoted commas. For typical cases where rows are largely empty (many consecutive commas), this approach is sufficient.
- If you need CSV-aware processing (e.g. quoted fields containing commas), I can extend the script to use Python's `csv` module and inspect parsed fields.

If you want, I can also add an option to back up the original file before replacing it.
