import streamlit as st

from logic import compute_data
from ui_header import render_header, render_top_metrics
from ui_sidebar import render_sidebar
from ui_overview import render_overview_tab
from ui_charts import render_charts_tab
from ui_interactive import render_interactive_tab
from ui_table import render_table_tab


def main():
    st.set_page_config(
        page_title="Amdahl Yasası Görselleştirici",
        page_icon="⚙️",
        layout="wide",
    )

    render_header()

    max_cores, p_values, selected_p = render_sidebar()


    cores, df_speedup, df_efficiency = compute_data(p_values, max_cores)

    render_top_metrics(selected_p, max_cores)

    st.markdown("---")
    tab_overview, tab_charts, tab_interactive, tab_table = st.tabs(
        ["Genel Bakış", "Grafikler", "Etkileşimli Analiz", "Tablo & Limitler"]
    )

    with tab_overview:
        render_overview_tab(selected_p)

    with tab_charts:
        render_charts_tab(df_speedup, df_efficiency)

    with tab_interactive:
        render_interactive_tab(cores, p_values)

    with tab_table:
        render_table_tab(cores, p_values, df_speedup)


if __name__ == "__main__":
    main()
