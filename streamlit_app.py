import streamlit as st
from transformers import pipeline

st.set_page_config(
    page_title="English → German Translator 🇬🇧➡️🇩🇪",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 English → German Translator")
st.divider()

st.write("### Prosta aplikacja do tłumaczenia tekstu z języka **angielskiego** na **niemiecki**.")
st.write("Wpisz tekst po angielsku, kliknij przycisk i zobacz tłumaczenie wygenerowane przez model Hugging Face")
st.write("Strona używa modelu [Helsinki-NLP/opus-mt-en-de](https://huggingface.co/Helsinki-NLP/opus-mt-en-de) do tłumaczenia tekstu.")

col1, col2, col3 = st.columns(3)
with col1: st.image("https://upload.wikimedia.org/wikipedia/commons/8/83/Flag_of_the_United_Kingdom_%283-5%29.svg", width=100)
with col2: st.image("https://www.svgrepo.com/show/96618/arrow-pointing-right.svg", width=60)
with col3: st.image("https://upload.wikimedia.org/wikipedia/en/b/ba/Flag_of_Germany.svg", width=100)

st.divider()

col1, col2 = st.columns(2)
with col1 : text = st.text_area("EN:", placeholder="Napisz coś po angielsku...")
with col2 :
    translation_box = st.empty()
    translation_box.text_area("DE:", placeholder="Twoje tłumaczenie pojawi się tutaj...", disabled=True)

col1, col2, col3 = st.columns(3)
with col2 :
    if st.button("🔁 Przetłumacz na niemiecki"):
        if text.strip() == "":
            st.warning("⚠️ Wpisz najpierw tekst do tłumaczenia!")
        else:
            try:
                with st.spinner("Tłumaczę tekst..."):
                    translator = pipeline("translation_en_to_de", model="Helsinki-NLP/opus-mt-en-de")
                    result = translator(text)
                    translation = result[0]['translation_text']
                    translation_box.text_area("DE:", value=translation, disabled=True)
                    st.success("✅ Udało się!")
            except Exception as e:
                st.error(f"❌ Wystąpił błąd: {e}")

st.divider()

st.write("Paweł Szeliga, s27030")
