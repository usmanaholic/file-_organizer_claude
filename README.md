# File Organizer - WAT Framework Practice

This project demonstrates the **WAT framework** (Workflows, Agents, Tools) through a simple file organizer automation.

## What is WAT?

The WAT framework separates concerns to build reliable AI-assisted systems:

- **Workflows (The Instructions)**: Markdown SOPs stored in `workflows/`
- **Agents (The Decision-Maker)**: You (or the AI) responsible for intelligent coordination
- **Tools (The Execution)**: Python scripts in `tools/` that do the actual work

## Project Structure

```
.
├── .tmp/                 # Temporary files (scraped data, intermediate exports)
├── tools/                # Python scripts for deterministic execution
│   └── file_organizer.py # Organizes files by type into subfolders
├── workflows/            # Markdown SOPs defining what to do and how
│   └── organize_files.md # SOP for file organization
├── CLAUDE.md             # Framework explanation (provided)
└── README.md             # This file
```

## File Organizer

The file organizer demonstrates all three layers of WAT:

### 1. Workflow (`workflows/organize_files.md`)
Defines:
- Objective: Organize files by type into subfolders
- Required inputs: source directory, optional destination, dry-run mode
- File type mappings:
  - Documents: .pdf, .doc, .docx, .txt, .rtf, .odt → Documents/
  - Images: .jpg, .jpeg, .png, .gif, .bmp, .tiff, .svg → Images/
  - Audio: .mp3, .wav, .flac, .aac, .ogg, .m4a → Audio/
  - Video: .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm → Video/
  - Archives: .zip, .rar, .7z, .tar, .gz → Archives/
  - Code: .py, .js, .html, .css, .json, .xml, .md → Code/
  - Others: Any other extension → Others/
  - No Extension: Files without extension → No Extension/
- Expected output: Files moved to appropriate subdirectories
- Edge cases handled: duplicates, hidden files, permission errors, etc.

### 2. Tool (`tools/file_organizer.py`)
A deterministic Python script that:
- Takes a directory path and organizes files by extension
- Creates subdirectories based on file type categories
- Moves files to appropriate folders
- Handles filename conflicts (adds counter to duplicates)
- Provides dry-run mode to preview actions
- Logs actions and provides summary statistics

### 3. Agent (You / The AI)
- Reads the workflow to understand requirements
- Executes the tool with appropriate parameters
- Handles failures gracefully
- Asks clarifying questions when needed

## Usage

### Basic Usage
```bash
# From the project directory
python tools\file_organizer.py <directory_to_organize>
```

### Examples
```bash
# Organize your Downloads folder (preview first!)
python tools\file_organizer.py C:\Users\YourName\Downloads --dry-run

# Actually organize the folder
python tools\file_organizer.py C:\Users\YourName\Downloads

# Organize to a different destination (keeps originals)
python tools\file_organizer.py C:\source_folder --dest C:\organized_folder
```

### Safety Features
- Always use `--dry-run` first to preview what will happen
- Skips hidden files (those starting with `.`)
- Handles filename conflicts automatically
- Provides detailed summary of actions taken

## Learning Outcomes

By working with this project, you'll understand:
1. How to separate concerns using the WAT framework
2. How to write clear, actionable workflows (SOPs)
3. How to build reliable, testable tools
4. How the agent connects intent to execution
5. How to handle edge cases gracefully
6. How to create automations with immediate visual results

## Extending This Project

After mastering the basic file organizer, you can add:
- Configuration file for custom mappings
- Logging to the `.tmp/` directory
- Undo functionality (track moves in a log file)
- Integration with cloud services (as deliverables)
- More sophisticated conflict resolution
- GUI or web interface options

## How to Use This as a Template

1. Create a new workflow in `workflows/` for your automation idea
2. Implement the corresponding tool in `tools/`
3. Test with sample data in `.tmp/` first
4. Follow the WAT principle: let the tool handle execution, you focus on orchestration

---

*Built as a practice project for learning the WAT framework with Claude Code.*