"""Öğrenme prototipi: yalnızca temsili noktalar, gerçek harita veya API yok."""
import math
import random

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from aco import tur_olustur, rota_uzunlugu, feromon_azalt, odul_ekle

st.set_page_config(page_title="Karınca Kolonisi", layout="wide")
st.title("Karınca kolonisi optimizasyonu")
st.caption("Öğrenme prototipi · 20 temsili teslimat noktası + merkez · mesafeler birim cinsinden")

alfa = st.sidebar.slider("Alfa (feromon ağırlığı)", 0.0, 3.0, 1.0, 0.1)
beta = st.sidebar.slider("Beta (mesafe ağırlığı)", 0.0, 5.0, 1.0, 0.1)
buharlasma = st.sidebar.slider("Buharlaşma", 0.05, 0.95, 0.2, 0.05)
karinca_sayisi = st.sidebar.slider("Karınca sayısı", 1, 50, 30)
iterasyon_sayisi = st.sidebar.slider("İterasyon sayısı", 1, 100, 100)

parametreler = (alfa, beta, buharlasma, karinca_sayisi, iterasyon_sayisi)

n = 21
noktalar = [(10 * math.cos(2 * math.pi * i / n),
             10 * math.sin(2 * math.pi * i / n)) for i in range(n)]
mesafe = [[math.dist(a, b) for b in noktalar] for a in noktalar]

if st.button("Algoritmayı çalıştır", type="primary"):
    random.seed(42)
    feromon = [[float(i != j) for j in range(n)] for i in range(n)]
    en_iyi = None
    gecmis = []
    for _ in range(iterasyon_sayisi):
        rotalar = []
        for _ in range(karinca_sayisi):
            rotalar.append(tur_olustur(mesafe, feromon, alfa, beta))
        for rota in rotalar:
            if en_iyi is None or rota_uzunlugu(rota, mesafe) < rota_uzunlugu(en_iyi, mesafe):
                en_iyi = rota
        feromon_azalt(feromon, buharlasma)
        odul_ekle(feromon, rotalar, mesafe)
        gecmis.append(rota_uzunlugu(en_iyi, mesafe))
    st.session_state["sonuc"] = (en_iyi, gecmis, parametreler)

sonuc = st.session_state.get("sonuc")
if sonuc and sonuc[2] != parametreler:
    st.info("Parametreler değişti. Yeni sonucu görmek için algoritmayı tekrar çalıştır.")
    sonuc = None
sol, sag = st.columns(2)
with sol:
    st.subheader("Temsili noktalar")
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.scatter([p[0] for p in noktalar[1:]], [p[1] for p in noktalar[1:]], color="#3474aa")
    ax.scatter(*noktalar[0], color="#b93d3d", marker="s", label="Merkez")
    for i, (x, y) in enumerate(noktalar):
        ax.annotate(str(i), (x, y), xytext=(4, 4), textcoords="offset points")
    if sonuc:
        rota = sonuc[0]
        ax.plot([noktalar[i][0] for i in rota], [noktalar[i][1] for i in rota], alpha=0.7)
    ax.set_aspect("equal")
    ax.set_xlabel("Temsili x")
    ax.set_ylabel("Temsili y")
    ax.legend()
    st.pyplot(fig)
    plt.close(fig)
with sag:
    st.subheader("İterasyonlara göre en iyi mesafe")
    if sonuc:
        _, gecmis, _ = sonuc
        st.metric("Bulunan en iyi mesafe", f"{gecmis[-1]:.2f} birim")
        grafik = pd.DataFrame({"İterasyon": range(1, len(gecmis) + 1), "En iyi mesafe": gecmis})
        st.line_chart(grafik, x="İterasyon", y="En iyi mesafe")
    else:
        st.info("Sonucu görmek için algoritmayı çalıştır.")
if sonuc:
    st.write("Temsili rota:", " → ".join(map(str, sonuc[0])))
