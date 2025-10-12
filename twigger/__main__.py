#!/usr/bin/env python3
import argparse
from pathlib import Path
import fnmatch


class Printer:
    @staticmethod
    def print_tree(
        path: Path,
        prefix: str = "",
        dirs_only: bool = False,
        max_depth: int | None = None,
        ignore_patterns: list[str] | None = None,
        current_depth: int = 0,
    ):
        """
        Recursively prints a directory tree.
        """
        if max_depth is not None and current_depth >= max_depth:
            return

        if not path.is_dir():
            print(f"{path} is not a directory")
            return

        entries = sorted(path.iterdir(), key=lambda e: (not e.is_dir(), e.name.lower()))

        for i, entry in enumerate(entries):
            # Skip ignored files/folders
            if ignore_patterns and any(fnmatch.fnmatch(entry.name, p) for p in ignore_patterns):
                continue

            # Skip files if dirs_only flag is active
            if dirs_only and not entry.is_dir():
                continue

            connector = "└── " if i == len(entries) - 1 else "├── "
            print(prefix + connector + entry.name)

            # Recurse into subdirectories
            if entry.is_dir():
                ext = "    " if i == len(entries) - 1 else "│   "
                Printer.print_tree(
                    entry,
                    prefix + ext,
                    dirs_only=dirs_only,
                    max_depth=max_depth,
                    ignore_patterns=ignore_patterns,
                    current_depth=current_depth + 1,
                )


def main():
    parser = argparse.ArgumentParser(
        description="CLI utility to display file and directory structure"
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Directory path (default: current directory)"
    )
    parser.add_argument(
        "--dirs-only",
        action="store_true",
        help="Show only directories"
    )
    parser.add_argument(
        "--max-depth",
        type=int,
        default=None,
        help="Limit the depth of directory traversal"
    )
    parser.add_argument(
        "--ignore",
        nargs="*",
        default=[],
        metavar="PATTERN",
        help="Ignore files or directories matching these patterns (e.g. --ignore .git __pycache__)"
    )

    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.exists():
        print(f"Error: path '{root}' does not exist")
        return

    print(root.name)
    Printer.print_tree(
        root,
        dirs_only=args.dirs_only,
        max_depth=args.max_depth,
        ignore_patterns=args.ignore,
    )


if __name__ == "__main__":
    main()
