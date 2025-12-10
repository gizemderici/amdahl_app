import streamlit as st
import pandas as pd
from logic import amdahl_speedup


def render_interactive_tab(cores, p_values):
    """Seçili çekirdek sayısı için metrikleri gösteren etkileşimli sekme."""
    st.subheader("Etkileşimli Analiz")

    n = st.slider(
        "Çekirdek sayısını seç (N)",
        min_value=int(cores.min()),
        max_value=int(cores.max()),
        value=8,
        step=1,
    )

    st.write(
        f"Seçili çekirdek sayısı: **N = {n}**. "
        "Aşağıda bu N için her p değerine göre speedup ve verimlilik gösterilmektedir."
    )

    rows = []
    for p in p_values:
        s = amdahl_speedup(p, n)
        e = s / n
        rows.append({"p": p, "Speedup S(N)": round(s, 3), "Efficiency E(N)": round(e, 3)})

    df = pd.DataFrame(rows).set_index("p")

    col1, col2 = st.columns(2)
    avg_speedup = df["Speedup S(N)"].mean()
    avg_eff = df["Efficiency E(N)"].mean()
    col1.metric("Ortalama Speedup (seçili N)", f"{avg_speedup:.2f}x")
    col2.metric("Ortalama Verimlilik (seçili N)", f"{avg_eff:.2f}")

    st.dataframe(df, use_container_width=True)

    st.caption(
        "Not: Verimlilik E(N) = S(N) / N olduğu için, N büyüdükçe speedup artsa bile verimlilik genellikle azalır."
    )
