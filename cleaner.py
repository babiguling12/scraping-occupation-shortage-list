import os
import glob
import pandas as pd
import config

class DataCleaner:
    def __init__(self):
        self.rename_cols = {
            'National Shortage Rating': 'National',
            'New South Wales Shortage Rating': 'NSW',
            'Victoria Shortage Rating': 'VIC',
            'Queensland Shortage Rating': 'QLD',
            'South Australia Shortage Rating': 'SA',
            'Western Australia Shortage Rating': 'WA',
            'Tasmania Shortage Rating': 'TAS',
            'Northern Territory Shortage Rating': 'NT',
            'Australian Capital Territory Shortage Rating': 'ACT'
        }

    def map_shortage(self, val):
        if pd.isna(val) or str(val).strip() == 'No shortage':
            return 0
        return 1 

    def process_all_files(self):
        print("\n--- Memulai Proses Pembersihan Data ---")
        # Ambil file dari folder RAW_DIR
        csv_files = glob.glob(os.path.join(config.RAW_DIR, "*.csv"))
        
        if not csv_files:
            print("Tidak ada file CSV yang ditemukan di folder raw_data.")
            return

        for file_path in csv_files:
            file_name = os.path.basename(file_path)
            print(f"Memproses file: {file_name}")
            
            df = pd.read_csv(file_path)
            
            # Normalisasi
            df.rename(columns=self.rename_cols, inplace=True)
            for col in self.rename_cols.values():
                if col in df.columns:
                    df[col] = df[col].apply(self.map_shortage)
            
            # Simpan file ke folder CLEANED_DIR
            new_filename = file_name.replace(".csv", "_Cleaned.csv")
            output_path = os.path.join(config.CLEANED_DIR, new_filename)
            df.to_csv(output_path, index=False)
            
            print(f"  -> Selesai! Disimpan ke folder 'cleaned_data' sebagai: {new_filename}")