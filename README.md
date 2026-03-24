# JSA Occupation Shortage Data Scraper & Cleaner

An automated Python tool built with Selenium and Pandas to scrape, download, and clean the Occupation Shortage List data from the official Jobs and Skills Australia (JSA) website.

This project automates the entire pipeline: from interacting with the web page to download the raw CSV files, all the way to cleaning the data, renaming columns, and mapping text values into a clean binary format for data analysis.

## ✨ Features

* **Automated Web Scraping**: Navigates the JSA website, automatically scrolls to and opens the download modal, and extracts all available datasets.
* **Auto-Download Management**: Configures Chrome to download files directly into a designated `raw_data` folder without triggering manual save prompts.
* **Automated Data Cleaning**: Uses Pandas to process the downloaded CSVs. It renames long column headers into standard state abbreviations (e.g., "New South Wales Shortage Rating" -> "NSW").
* **Binary Data Mapping**: Automatically maps shortage text values (like "No shortage" or empty cells) to `0` and actual shortages to `1`, making the dataset instantly ready for quantitative analysis.
* **Structured Data Storage**: Automatically separates raw downloaded files and cleaned output files into neatly organized directories.

## 📂 Output Structure

The script automatically generates a `DATASET` folder with two sub-directories:

```text
📁 DATASET/
├── 📁 raw_data/
│   ├── Occupation_Shortage_List_1.csv
│   └── ...
├── 📁 cleaned_data/
│   ├── Occupation_Shortage_List_1_Cleaned.csv
│   └── ...
```
# 🚀 Installation & Setup Guide

Follow these steps to set up the environment and run the JSA scraper on your local machine.

## 📋 Prerequisites

To run this scraper successfully, you need:
* **Python 3.8+** installed on your machine.
* **Google Chrome** browser installed.

## 🛠️ Step-by-Step Installation

### 1. Clone the Repository
Clone this repository [https://github.com/babiguling12/scraping-occupation-shortage-list.git](https://github.com/babiguling12/scraping-occupation-shortage-list.git) to your local machine:

```bash
git clone https://github.com/babiguling12/scraping-occupation-shortage-list.git
cd scraping-occupation-shortage-list
```

### 2. Create a Virtual Environment (Recommended)
It is highly recommended to use a virtual environment to isolate the project dependencies and avoid conflicts with other Python projects.

**For Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**For macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Once your virtual environment is activated, install all the required libraries using `pip`. 

Ensure you have a `requirements.txt` file with the following content:
```text
selenium>=4.10.0
pandas>=2.0.0
```

Run this command to install them:
```bash
pip install -r requirements.txt
```

### 4. Run the Scraper
With your virtual environment activated, start the scraping process by running:

```bash
python main.py
```# scraping-occupation-shortage-list
