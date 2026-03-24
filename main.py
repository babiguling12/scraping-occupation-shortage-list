from scraper import JSAScraper
from cleaner import DataCleaner

def run_app():
    print("Mulai menjalankan program...")
    print("1. Sedang menyiapkan Chrome Driver...")
    
    bot = JSAScraper()
    print("Chrome Driver berhasil disiapkan!")
    
    try:
        bot.open_page()
        bot.click_download_modal()
        bot.download_all_files()
    except Exception as e:
        print(f"Terjadi kesalahan saat proses download: {e}")
    finally:
        bot.quit()

    print("\n2. Mulai membersihkan data CSV...")
    cleaner = DataCleaner()
    try:
        cleaner.process_all_files()
    except Exception as e:
        print(f"Terjadi kesalahan saat membersihkan data: {e}")
        
    print("\n=== SEMUA PROSES TELAH SELESAI ===")
    print("1. Data asli tersimpan di: 'DATASET/raw_data'")
    print("2. Data yang sudah dirapikan tersimpan di: 'DATASET/cleaned_data'")

if __name__ == "__main__":
    run_app()