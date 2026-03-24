# Core Scraper Engine Documentation (`scraper.py`)

This file contains the `JSAScraper` class, responsible for all browser automation and file downloading using Selenium.

## 🛠️ Class Methods Overview

* **`__init__()`**: Configures the Chrome WebDriver options. Crucially, it overrides default browser behaviors to automatically download files directly into the `DATASET/raw_data/` directory without prompting the user.
* **`open_page()`**: Navigates to the configured `BASE_URL` and implements a hard wait (`time.sleep`) to ensure all heavy web elements load properly.
* **`click_download_modal()`**: 
  1. Waits for the primary download button to be present in the DOM.
  2. Executes a JavaScript command (`scrollIntoView`) to smoothly scroll the page until the button is centered on the screen.
  3. Waits for the button to be clickable and clicks it to open the modal.
* **`download_all_files()`**: Detects all download buttons inside the opened modal, iterates through them, and clicks each one sequentially to trigger the CSV downloads. Includes delays to prevent server overload.
* **`quit()`**: Implements a final waiting period to ensure all active downloads finish transferring to the `raw_data` folder before terminating the browser instance.