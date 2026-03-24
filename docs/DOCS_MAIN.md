# Main Execution Flow Documentation (`main.py`)

This file acts as the primary orchestrator, sequentially running the scraping process followed by the data cleaning process.

## 🔄 Pipeline Sequence

1. **Scraping Phase (`JSAScraper`)**:
   * Initializes the Chrome WebDriver.
   * Opens the JSA webpage.
   * Locates and opens the download modal.
   * Downloads all available datasets into the `raw_data` folder.
   * Safely closes the browser.
2. **Cleaning Phase (`DataCleaner`)**:
   * Initializes the Pandas cleaning engine.
   * Automatically detects all newly downloaded files.
   * Normalizes columns and maps text to binary integers.
   * Saves the final, analysis-ready datasets into the `cleaned_data` folder.
3. **Error Handling**: Both phases are wrapped in `try-except` blocks to ensure that if the web scraper fails (e.g., due to a website update), the program will catch the error gracefully without crashing abruptly.