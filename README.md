# SearchMate

SearchMate is a simple Python tool for searching words or numbers inside multiple `.txt` or CSV-like files.  
It scans all files in a folder and saves matches into a `results.txt` file.

## Features
- Iterates through all `.txt` files in a folder
- Supports custom column delimiters (`comma`, `tab`, `|`, etc.)
- Prints matches with filename and column name
- Saves all results into `results.txt`

## Usage
1. Update the `folder_path` variable in `SearchMate.py` with the location of your files.
2. Run the script:
```
.\SearchMate.py