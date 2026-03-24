import os

# Pengaturan Folder Utama
BASE_DIR = os.getcwd()
DATASET_DIR = os.path.join(BASE_DIR, "DATASET")

# Pengaturan Sub-folder di dalam DATASET
RAW_DIR = os.path.join(DATASET_DIR, "raw_data")
CLEANED_DIR = os.path.join(DATASET_DIR, "cleaned_data")

# Pastikan folder utama dan sub-folder tersebut dibuat otomatis
for folder in [DATASET_DIR, RAW_DIR, CLEANED_DIR]:
    if not os.path.exists(folder):
        os.makedirs(folder)

# Konfigurasi Website
BASE_URL = "https://www.jobsandskills.gov.au/data/occupation-shortage/occupation-shortage-list"
MODAL_SELECTOR = "#dlAll-modal-content"
MAIN_DOWNLOAD_BTN = "dlAll"