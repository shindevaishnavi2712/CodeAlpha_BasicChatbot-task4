# CodeAlpha Task 3 – Email Address Extractor

**Domain:** Python Programming  
**Task:** Task Automation with Python Scripts  
**Selected idea:** Extract all email addresses from a `.txt` file and save them to another file.

## What it does
1. Reads `input.txt`.
2. Finds email addresses with Python's `re` module.
3. Removes duplicates while preserving their order.
4. Writes the results to `emails.txt`.

## Requirements
- Python 3
- No external packages required

## How to run
1. Keep `email_extractor.py` and `input.txt` in the same folder.
2. Open a terminal in that folder.
3. Run:

```bash
python email_extractor.py
```

4. Open `emails.txt` to see the extracted addresses.

## Files
- `email_extractor.py` – complete source code
- `input.txt` – sample text input
- `sample_output.txt` – expected extracted output
- `emails.txt` – generated automatically when the script runs

## Sample result
```text
vaishnavi@example.com
support@codealpha.tech
jobs.python@gmail.com
```

## Note
The included addresses are sample data for demonstration. Do not use this script to collect or process email addresses without appropriate permission.
