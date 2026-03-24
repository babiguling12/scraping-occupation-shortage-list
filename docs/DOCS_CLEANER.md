# Data Cleaner Engine Documentation (`cleaner.py`)

This file contains the `DataCleaner` class, which uses Pandas to normalize and format the raw CSV files downloaded by the scraper.

## 🛠️ Data Processing Workflow

* **`__init__()`**: Defines a mapping dictionary (`rename_cols`) to convert lengthy state-specific column headers (e.g., "New South Wales Shortage Rating") into standard, readable abbreviations (e.g., "NSW").
* **`map_shortage(val)`**: A custom transformation function that converts qualitative text data into quantitative binary data:
  * Returns `0` if the value is "No shortage", `NaN`, or empty.
  * Returns `1` for any other recorded shortage.
* **`process_all_files()`**: The main execution loop.
  1. Scans the `DATASET/raw_data/` directory for all `.csv` files using `glob`.
  2. Reads each file into a Pandas DataFrame.
  3. Renames the columns based on the dictionary.
  4. Applies the `map_shortage` binary transformation to the relevant state columns.
  5. Exports the transformed DataFrame as a new CSV into the `DATASET/cleaned_data/` folder, appending `_Cleaned` to the original filename.