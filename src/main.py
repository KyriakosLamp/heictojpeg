import sys
import os

# Allow running directly from src/ or as a bundled exe
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cli_or_drop import get_target_folder
from src.scanner import scan
from src.converter import convert_all
from src.notify import show_summary


def main():
    root = get_target_folder()
    groups = scan(root)
    found, converted, skipped, errors = convert_all(groups)
    show_summary(root, found, converted, skipped, errors)


if __name__ == "__main__":
    main()
