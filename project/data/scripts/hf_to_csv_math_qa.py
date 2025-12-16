from datasets import load_dataset
import pandas as pd

# ✅ Veri setini Hugging Face'ten yükle
from datasets import load_dataset

ds = load_dataset("Karayel-DDI/Turkce_Lighteval_MATH-Hard")
# ✅ 'train' kısmını Pandas DataFrame olarak al
df = pd.DataFrame(ds['train'])


# Tüm satırları ve sütunları göster
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)

# ✅ Veri setinin tamamını yazdır
print(df)
# Excel'e kaydet
df_sorular_cevaplar = df[['problem', 'solution']]  # Sadece soru ve cevap sütunlarını al

df_sorular_cevaplar.to_csv(r"C:\Users\halil\OneDrive\Dokumente\Özel Office Şablonları\veri_seti_yazilim.csv", 
                           index=False, encoding="utf-8-sig", sep=";")


print("✅ Soru-cevap verileri başarıyla CSV olarak kaydedildi!")



print(df.columns) 




