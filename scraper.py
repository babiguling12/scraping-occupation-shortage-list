from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import config

class JSAScraper:
    def __init__(self):
        self.options = Options()
        self.options.add_experimental_option("prefs", {
            "download.default_directory": config.RAW_DIR,
            "profile.default_content_setting_values.automatic_downloads": 1 
        })
        
        self.driver = webdriver.Chrome(options=self.options)
        self.wait = WebDriverWait(self.driver, 20)

    def open_page(self):
        print(f"Membuka halaman: {config.BASE_URL}")
        self.driver.get(config.BASE_URL)
        # Beri waktu tambahan agar seluruh elemen di halaman web termuat sempurna
        time.sleep(3) 

    def click_download_modal(self):
        print("Mencari tombol download...")
        # 1. Pastikan elemennya ada di dalam HTML (meskipun belum terlihat di layar)
        btn = self.wait.until(EC.presence_of_element_located((By.ID, config.MAIN_DOWNLOAD_BTN)))
        
        # 2. Scroll layar otomatis tepat ke tengah-tengah posisi tombol
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        time.sleep(1.5) # Jeda sejenak agar animasi scroll selesai
        
        # 3. Setelah terlihat di layar, pastikan tombol bisa diklik, lalu klik
        clickable_btn = self.wait.until(EC.element_to_be_clickable((By.ID, config.MAIN_DOWNLOAD_BTN)))
        clickable_btn.click()
        print("Modal download berhasil dibuka.")

    def download_all_files(self):
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, config.MODAL_SELECTOR)))
        
        buttons = self.driver.find_elements(By.CSS_SELECTOR, f"{config.MODAL_SELECTOR} button")
        print(f"Menemukan {len(buttons)} file. Memulai proses unduhan ke folder 'raw_data'...")
        
        for index, btn in enumerate(buttons):
            label = btn.get_attribute("aria-label") or f"File {index+1}"
            print(f"Mengklik: {label}")
            btn.click()
            time.sleep(3) 

    def quit(self):
        print("Menunggu semua unduhan selesai masuk ke folder raw_data...")
        time.sleep(15) 
        self.driver.quit()