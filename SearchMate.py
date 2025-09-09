import os
import csv

# Path to the folder containing the files
folder_path = r"X:\Network Security\X DB\Full"

# User input
search_term = input("Enter word/number to search: ")

# Column delimiter (e.g., ',' or '\t' or '|')
delimiter = "\t"  # Change this based on your files

# File to store the results
output_file = "results.txt"

with open(output_file, "w", encoding="utf-8") as out:
    # Iterate through all files
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)

            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                reader = csv.reader(f, delimiter=delimiter)
                header = next(reader, None)

                for row in reader:
                    for i, col in enumerate(row):
                        if search_term in col:
                            col_name = header[i] if header else f"Column {i+1}"
                            result = f"[{filename}] Found in {col_name}: {col}\n"
                            out.write(result)
                            print(result, end="")

print(f"\nSearch completed. Results saved to {output_file}")
