#!/usr/bin/env python3
"""wash_csv.py

Simple CSV cleaner: remove lines that contain consecutive commas like ',,,,'

Usage examples:
  python wash_csv.py path\to\file.csv
  python wash_csv.py path\to\file.csv --min-commas 5 --inplace

By default the cleaned file is written next to the input with suffix `_cleaned`.
Use `--inplace` to replace the original file (writes a safe temporary file first).
"""

from pathlib import Path
import argparse
import sys


def line_has_consecutive_commas(line: str, min_commas: int) -> bool:
    if min_commas <= 0:
        return False
    pattern = ',' * min_commas
    return pattern in line


def clean_file(src: Path, dest: Path, min_commas: int = 4, encoding: str = 'utf-8'):
    kept = 0
    removed = 0
    # Open with newline='' to preserve csv newlines behaviour
    with src.open('r', encoding=encoding, errors='replace', newline='') as f_in, dest.open('w', encoding=encoding, newline='') as f_out:
        for line in f_in:
            # Remove lines that are empty/blank or contain the consecutive commas pattern
            if line.strip() == '' or line_has_consecutive_commas(line, min_commas):
                removed += 1
                continue
            f_out.write(line)
            kept += 1
    return kept, removed


def parse_args():
    p = argparse.ArgumentParser(description='Remove CSV lines that contain consecutive commas (e.g. ",,,,").')
    p.add_argument('input', help='Path to input CSV file')
    p.add_argument('--min-commas', type=int, default=4, help='Minimum number of consecutive commas to treat a line as removable (default: 4)')
    p.add_argument('--inplace', action='store_true', help='Replace the original file (safe temporary file used)')
    p.add_argument('--encoding', default='utf-8', help='File encoding to use when reading/writing (default: utf-8)')
    return p.parse_args()


def main():
    args = parse_args()
    src = Path(args.input)
    if not src.exists():
        print(f"Input file not found: {src}", file=sys.stderr)
        sys.exit(2)

    if args.inplace:
        dest = src.with_suffix(src.suffix + '.tmp')
    else:
        dest = src.with_name(src.stem + '_cleaned' + src.suffix)

    kept, removed = clean_file(src, dest, min_commas=args.min_commas, encoding=args.encoding)

    if args.inplace:
        try:
            dest.replace(src)
            out_path = src
        except Exception as e:
            print(f"Failed to replace original file: {e}", file=sys.stderr)
            sys.exit(3)
    else:
        out_path = dest

    print(f"Done. Kept: {kept}, Removed: {removed}. Output: {out_path}")


if __name__ == '__main__':
    main()
