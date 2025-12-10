import streamlit as st
import pandas as pd
from logic import amdahl_speedup


def render_table_tab(cores, p_values, df_speedup: pd.DataFrame):
    """Özet tablo ve teorik maksimum hızlanmaları gösterir."""
    st.subheader("Seçili çekirdek sayıları için özet tablo")

    selected_cores = [1, 2, 4, 8, 16, 32, 64, 128]
    selected_cores = [c for c in selected_cores if c <= cores.max()]

    rows = []
    for n in selected_cores:
        row = {"N": n}
        for p in p_values:
            s = amdahl_speedup(p, n)
            e = s / n
            row[f"S(N) p={p}"] = round(s, 3)
            row[f"E(N) p={p}"] = round(e, 3)
        rows.append(row)

    summary_df = pd.DataFrame(rows).set_index("N")
    st.dataframe(summary_df, use_container_width=True)

    # CSV indirme butonu
    csv = summary_df.to_csv().encode("utf-8")
    st.download_button(
        label="📥 Tabloyu CSV olarak indir",
        data=csv,
        file_name="amdahl_summary.csv",
        mime="text/csv",
    )

    st.subheader("Teorik Maksimum Hızlanmalar")
    for p in p_values:
        if 0 < p < 1:
            limit = 1 / (1 - p)
            st.write(f"- p = **{p}** → teorik maksimum speedup: **{limit:.2f}x**")

    st.info(
        "p değeri 1'e yaklaşsa bile, seri kısım tamamen sıfır olmadığı sürece hızlanma sınırsız olamaz. "
        "Amdahl tam olarak bunu vurgular."
    )
