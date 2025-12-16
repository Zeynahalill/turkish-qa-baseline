
from datasets import load_dataset
import pandas as pd

# ✅ Veri setini Hugging Face'ten yükle
ds = load_dataset("kayrab/patient-doctor-qa-tr-167732")

# ✅ 'train' kısmını Pandas DataFrame olarak al
df = pd.DataFrame(ds['train'])


# Tüm satırları ve sütunları göster
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)

# ✅ Veri setinin tamamını yazdır
print(df)
# Excel'e kaydet
df.to_csv(r"C:\Users\halil\OneDrive\Dokumente\Özel Office Şablonları\veri_seti_dis_hekimligi.csv", 
          index=False, encoding="utf-8-sig")

print("✅ Veri başarıyla CSV olarak kaydedildi!")
