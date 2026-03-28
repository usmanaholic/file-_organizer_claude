# File Organization Workflow

## Objective
Organize files in a specified directory by moving them into subfolders based on their file types (extensions).

## Required Inputs
- `source_dir`: Path to the directory containing files to organize
- `destination_dir` (optional): Path where organized files should be placed (defaults to source_dir)
- `dry_run` (optional): If true, only show what would be done without actually moving files (default: false)

## File Type Mappings
The workflow uses the following default mapping:
- Documents: .pdf, .doc, .docx, .txt, .rtf, .odt → Documents/
- Images: .jpg, .jpeg, .png, .gif, .bmp, .tiff, .svg → Images/
- Audio: .mp3, .wav, .flac, .aac, .ogg, .m4a → Audio/
- Video: .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm → Video/
- Archives: .zip, .rar, .7z, .tar, .gz → Archives/
- Code: .py, .js, .html, .css, .json, .xml, .md → Code/
- Others: Any other extension → Others/

## Tools to Use
- Primary: `tools/file_organizer.py`

## Expected Output
- Files from source directory moved to appropriate subdirectories
- Subdirectories created as needed
- Summary of actions taken (counts per category)

## Edge Cases to Handle
- Files with no extension (place in "No Extension" folder)
- Duplicate filenames in destination (handle by adding counter or timestamp)
- Permission errors when reading/moving files
- Empty source directory
- Hidden files (files starting with .) - optionally skip
- Very long file paths
- Source directory same as destination directory

## Step-by-Step Execution
1. Validate source directory exists and is readable
2. Determine destination directory (use source if not specified)
3. Scan source directory for files (not directories)
4. For each file:
   a. Extract file extension
   b. Determine target category based on extension mapping
   c. Create target subdirectory if it doesn't exist
   d. Move file to target subdirectory (handle naming conflicts)
   e. Log the action
5. Return summary of files moved by category