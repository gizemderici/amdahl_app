import streamlit as st


def render_sidebar():
    """
    Kenar çubuğundaki ayarları oluşturur.
    max_cores, p_values, selected_p döner.
    """
    st.sidebar.title("Ayarlar")

    max_cores = st.sidebar.slider(
        "Maksimum çekirdek sayısı (N max)",
        min_value=2,
        max_value=128,
        value=32,
        step=1,
    )

    st.sidebar.markdown("---")

    multi_p = st.sidebar.checkbox(
        "Birden fazla p değeri karşılaştır",
        value=True,
    )

    if multi_p:
        default_ps = [0.5, 0.7, 0.9, 0.99]
        p_text = st.sidebar.text_input(
            "p değerlerini boşlukla ayırarak gir (0-1 arası)",
            value="0.5 0.7 0.9 0.99",
            help="Örnek: 0.5 0.7 0.9 0.99",
        )
        try:
            p_values = [float(x) for x in p_text.split()]
            p_values = [p for p in p_values if 0 < p < 1]
            if not p_values:
                st.sidebar.warning("Geçerli p değeri bulunamadı, varsayılanlar kullanıldı.")
                p_values = default_ps
        except ValueError:
            st.sidebar.error("p değerleri sayısal olmalı. Varsayılanlar kullanıldı.")
            p_values = default_ps
    else:
        p_single = st.sidebar.slider(
            "Paralelleştirilebilir kısım oranı p",
            min_value=0.01,
            max_value=0.99,
            value=0.9,
            step=0.01,
        )
        p_values = [p_single]

    if len(p_values) > 1:
        selected_p = st.sidebar.selectbox(
            "Pie chart için bir p seç:",
            options=p_values,
            index=0,
        )
    else:
        selected_p = p_values[0]

    st.sidebar.markdown("---")
    st.sidebar.caption("Not: p arttıkça programın paralel kısmı büyür, teorik hızlanma da artar.")

    return max_cores, p_values, selected_p

