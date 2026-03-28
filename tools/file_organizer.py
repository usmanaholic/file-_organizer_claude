#!/usr/bin/env python3
"""
File Organizer Tool
Organizes files in a directory by file type into subfolders.
"""

import os
import shutil
import sys
from pathlib import Path
from typing import Dict
import argparse

# File type categories and their extensions
FILE_CATEGORIES = {
    'Documents': {'.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'},
    'Images': {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.svg'},
    'Audio': {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'},
    'Video': {'.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'},
    'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz'},
    'Code': {'.py', '.js', '.html', '.css', '.json', '.xml', '.md'},
}

def get_category(extension: str) -> str:
    """Determine the category for a given file extension."""
    extension = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return 'Others'

def organize_files(source_dir: str, destination_dir: str = None, dry_run: bool = False) -> Dict[str, int]:
    """
    Organize files in source_dir by moving them to category subdirectories.

    Args:
        source_dir: Directory containing files to organize
        destination_dir: Directory where organized files go (defaults to source_dir)
        dry_run: If True, only simulate the organization

    Returns:
        Dictionary with counts of files moved per category
    """
    source_path = Path(source_dir)
    if not source_path.exists():
        raise FileNotFoundError(f"Source directory does not exist: {source_dir}")

    if not source_path.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {source_dir}")

    dest_path = Path(destination_dir) if destination_dir else source_path
    dest_path.mkdir(parents=True, exist_ok=True)

    # Initialize counters
    counts = {}

    # Process each file in source directory
    for item in source_path.iterdir():
        # Skip directories and hidden files
        if item.is_dir() or item.name.startswith('.'):
            continue

        # Get file extension
        extension = item.suffix

        # Determine category
        if extension:
            category = get_category(extension)
        else:
            category = 'No Extension'

        # Initialize counter for this category
        if category not in counts:
            counts[category] = 0

        # Define target directory
        target_dir = dest_path / category

        if not dry_run:
            target_dir.mkdir(exist_ok=True)

        # Handle filename conflicts
        target_file = target_dir / item.name
        counter = 1
        original_target = target_file

        while target_file.exists():
            # If same file, skip to avoid infinite loop
            if target_file.resolve() == item.resolve():
                break
            stem = original_target.stem
            suffix = original_target.suffix
            target_file = target_dir / f"{stem}_{counter}{suffix}"
            counter += 1

        # Perform the move (or simulation)
        if dry_run:
            print(f"[DRY RUN] Would move: {item.name} -> {category}/")
        else:
            try:
                shutil.move(str(item), str(target_file))
                print(f"Moved: {item.name} -> {category}/")
            except Exception as e:
                print(f"Error moving {item.name}: {e}")
                continue

        counts[category] += 1

    return counts

def main():
    parser = argparse.ArgumentParser(description='Organize files by type into subfolders')
    parser.add_argument('source_dir', help='Directory containing files to organize')
    parser.add_argument('--dest', '--destination', help='Destination directory (default: source directory)')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be done without moving files')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')

    args = parser.parse_args()

    try:
        counts = organize_files(args.source_dir, args.dest, args.dry_run)

        print("\nOrganization Summary:")
        for category, count in sorted(counts.items()):
            print(f"  {category}: {count} file{'s' if count != 1 else ''}")

        total_files = sum(counts.values())
        print(f"\nTotal: {total_files} file{'s' if total_files != 1 else ''} processed")

        if args.dry_run:
            print("\nThis was a dry run - no files were actually moved.")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()