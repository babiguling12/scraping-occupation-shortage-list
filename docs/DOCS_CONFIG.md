# Configuration File Documentation (`config.py`)

This file manages the directory structures and web element locators, ensuring the project remains organized and easy to maintain.

## ⚙️ Directory Management

* **Dynamic Pathing**: Uses `os.getcwd()` to determine the current execution path.
* **Folder Generation**: Automatically creates the following directory structure if it does not already exist:
  * `DATASET/` (Base storage)
  * `DATASET/raw_data/` (Destination for raw files downloaded by Selenium)
  * `DATASET/cleaned_data/` (Destination for processed files outputted by Pandas)

## 🌐 Website Configuration

* **`BASE_URL`**: The direct link to the Jobs and Skills Australia Occupation Shortage List page.
* **`MAIN_DOWNLOAD_BTN` & `MODAL_SELECTOR`**: The specific HTML ID and CSS selectors used to locate and interact with the download modal and its internal buttons.