import streamlit as st
import matplotlib.pyplot as plt


def render_overview_tab(selected_p: float):
    """Genel bakış sekmesi (formül + pie chart)."""
    left, right = st.columns([1.4, 1])

    with left:
        st.subheader("Amdahl Yasası Nedir?")
        st.latex(r"S(N) = \frac{1}{(1 - p) + \frac{p}{N}}")
        st.write(
            "- **p**: Programın paralelleştirilebilen kısmı (0–1 arası oran)\n"
            "- **(1 - p)**: Seri, paralelleştirilemeyen kısım\n"
            "- **N**: İşlemci / çekirdek sayısı\n\n"
            "Bu yasa, seri kısmın küçücük bile olsa, hızlanmayı nasıl sınırladığını gösterir."
        )

    with right:
        st.subheader("Paralel / Seri Oranları")

        sizes = [selected_p, 1 - selected_p]
        labels = ["Paralel kısım (p)", "Seri kısım (1 - p)"]

        fig, ax = plt.subplots()
        ax.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
        )
        ax.axis("equal")
        st.pyplot(fig)
