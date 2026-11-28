import argparse
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description='Rotate a rectangular grid of text characters clockwise by 90 degrees.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    rows = data.splitlines()
    if rows and any(len(row) != len(rows[0]) for row in rows):
        raise ValueError('All rows must have the same character count')
    for row in zip(*reversed(rows)):
        print(''.join(row))
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
