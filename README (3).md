# Task 3: Task Automation — Email Address Extractor

Automates a repetitive task: scanning a `.txt` file for email addresses and
saving the unique results to a separate output file.

## Features
- Extracts all email addresses from any input `.txt` file using regex
- Removes duplicates and sorts results alphabetically
- Saves results to a chosen output file
- Handles missing files gracefully

## How to Run
```bash
python3 email_extractor.py
```
You'll be prompted for:
1. The path to your input `.txt` file
2. The path/name for the output file

A `sample_input.txt` is included for quick testing.

## Concepts Used
`os`, `re` (regular expressions), file handling
