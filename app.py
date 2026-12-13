from pathlib import Path
import numpy as np
import streamlit as st
from PIL import Image

ROOT = Path(__file__).resolve().parent
IMAGE_DIR = ROOT / "women fashion"

@st.cache_data
def ozellikleri_yukle():
    data = np.load(ROOT / "fashion_features.npz", allow_pickle=True)
    return data["features"], data["filenames"].astype(str)

st.set_page_config(page_title="Moda Oneri Sistemi", page_icon="👗")
st.title("Gorsel Benzerlige Gore Moda Onerisi")
st.write("Hazir VGG16 ozelliklerini cosine benzerligiyle karsilastirip katalogdan yakin urunleri onerir.")
features, filenames = ozellikleri_yukle()
if len(features) != len(filenames) or len(filenames) < 2:
    st.error("Oneri icin en az iki urune ait eslesmis ozellik ve dosya adi gerekli.")
else:
    labels = [f"{i + 1}. {name}" for i, name in enumerate(filenames)]
    secim = st.selectbox("Benzer urunlerini aradigin katalog urunu", range(len(filenames)), format_func=lambda i: labels[i])
    adet = st.slider("Oneri sayisi", 1, min(10, len(filenames) - 1), min(5, len(filenames) - 1))
    secilen_gorsel = IMAGE_DIR / filenames[secim]
    if secilen_gorsel.exists():
        st.image(str(secilen_gorsel), caption="Secilen urun", width=260)
    else:
        st.info("Katalog gorselleri bu proje paketinde yok. Onceden cikarilmis VGG16 ozellikleriyle benzer urun dosya adlari ve skorlarini yine gorebilirsin.")

    if st.button("Benzer urunleri bul", type="primary"):
        query = features[secim]
        norms = np.linalg.norm(features, axis=1) * max(float(np.linalg.norm(query)), 1e-12)
        scores = features @ query / np.maximum(norms, 1e-12)
        order = [int(i) for i in np.argsort(scores)[::-1] if i != secim][:adet]
        st.subheader("En benzer urunler")
        st.dataframe(
            [{"Urun dosyasi": filenames[i], "Cosine benzerligi": round(float(scores[i]), 3)} for i in order],
            hide_index=True,
            use_container_width=True,
        )
        image_order = [i for i in order if (IMAGE_DIR / filenames[i]).exists()]
        if image_order:
            cols = st.columns(min(5, len(image_order)))
            for pos, idx in enumerate(image_order):
                with cols[pos % len(cols)]:
                    st.image(str(IMAGE_DIR / filenames[idx]), use_container_width=True)
                    st.caption(f"Benzerlik: {scores[idx]:.3f}")
                    st.caption(filenames[idx])
st.caption("Uygulama notebookta VGG16 ile cikarilmis goruntu ozellikleri ve cosine benzerligi kullanir. Yeni gorsel icin ozellik cikarma yapmaz.")
