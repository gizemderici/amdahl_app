import streamlit as st
from logic import amdahl_speedup


def render_header():
    """Üst başlık ve kısa açıklama."""
    st.title("⚙️ Amdahl Yasası Görselleştirici")
    st.write(
        "Bu küçük web aracı ile paralel bir programın, çekirdek sayısına göre "
        "**teorik hızlanmasını (speedup)** ve **verimliliğini (efficiency)** keşfedebilirsin."
    )


def render_top_metrics(selected_p: float, max_cores: int):
    """Üstte küçük özet kartları."""
    s_max = 1 / (1 - selected_p)

    col1, col2, col3 = st.columns(3)
    col1.metric("Seçili p", f"{selected_p:.2f}")
    col2.metric("Maks. çekirdek sayısı", str(max_cores))
    col3.metric("Teorik max speedup", f"{s_max:.2f}x")
