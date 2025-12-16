import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

train_df = pd.read_csv("tum_veri_seti_90.csv")
test_df = pd.read_csv("tum_veri_seti_10.csv")

vectorizer = TfidfVectorizer()



X_train = vectorizer.fit_transform(train_df["Soru"])
y_train = train_df["Cevap"]

X_test = vectorizer.transform(test_df["Soru"])
y_test = test_df["Cevap"]

print("Veri yüklendi ve sayılara çevrildi!")


model = MultinomialNB()
model.fit(X_train, y_train)

print("Model eğitildi!")
y_pred = model.predict(X_test)
print("Tahminler yapıldı!")

print("✅ Doğruluk Oranı:", accuracy_score(y_test, y_pred))
print("\n📊 Sınıflandırma Raporu:")
print(classification_report(y_test, y_pred))

# Yeni bir soru
yeni_soru = ["Türkiye'nin başkenti neresidir?"]

# TF-IDF ile vektöre çevir
X_yeni = vectorizer.transform(yeni_soru)

# Modelden tahmin al
tahmin = model.predict(X_yeni)

print("Modelin cevabı:", tahmin[0])
