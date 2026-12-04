# Karınca Kolonisi Optimizasyonu

20 temsili teslimat noktası ve bir dağıtım merkezi için rota optimizasyonu çalışması. Notebook, algoritmayı üç noktalı bir örnek üzerinden anlatır. Streamlit arayüzü alfa, beta, buharlaşma oranı, karınca ve iterasyon sayısını değiştirerek sonuçları incelemeyi sağlar.

Google Maps Geocoding ve Routes API bağlantıları ayrı olarak sınanmıştır.

## Çalıştırma

```sh
pip install -r requirements.txt
streamlit run app.py
```

## Dosyalar

- `aco.py`: algoritmanın temel fonksiyonları
- `app.py`: Streamlit arayüzü
- `KKO_calisma_taslagi.ipynb`: algoritma ve örnek sonuçlar

API anahtarları projede bulunmaz.
