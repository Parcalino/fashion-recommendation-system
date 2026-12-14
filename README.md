# Fashion Recommendation System

Bu proje, notebook'ta VGG16 ile önceden çıkarılmış görsel özelliklerini cosine benzerliğiyle karşılaştırır. Streamlit uygulamasında katalogdan bir ürün seçip en benzer ürün dosya adlarını ve benzerlik puanlarını görebilirsin.

## Dosyalar

- `Recommendation Systems - Fashion Recommendation System.ipynb`: özellik çıkarımı ve öneri adımları.
- `fashion_features.npz`: ürün özellikleri ve dosya adları.
- `women fashion/`: katalog görsellerini eklersen uygulama ürün görsellerini de gösterir. Bu klasör şu an pakette yok; görseller olmadan uygulama öneri dosya adlarını ve skorlarını gösterir.

## Yerelde çalıştırma

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Streamlit Community Cloud

Bu klasörü ayrı GitHub deposunun köküne yükle. Streamlit Community Cloud'da depoyu ve `main` dalını seçip giriş dosyasını `app.py` olarak ayarla, ardından Deploy'a bas. Katalog görsellerini de göstermek için `women fashion/` klasörünü depoya ekle.


## Streamlit App

[Open the live app](https://fashion-recommendation-system-pbqernffuxpmwsftzzdjzo.streamlit.app/)
