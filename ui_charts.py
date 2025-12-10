import streamlit as st
import pandas as pd


def render_charts_tab(df_speedup: pd.DataFrame, df_efficiency: pd.DataFrame):
    """Speedup ve efficiency grafiklerini çizer."""
    st.subheader("Speedup (S(N))")
    st.caption("Her p değeri için çekirdek sayısına göre teorik hızlanma eğrisi.")
    st.line_chart(df_speedup)

    st.subheader("Efficiency (E(N) = S(N) / N)")
    st.caption("Verimlilik, her çekirdeğin ne kadar işe yarar hızlanma sağladığını gösterir.")
    st.line_chart(df_efficiency)

