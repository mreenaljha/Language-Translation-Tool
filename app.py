
import streamlit as st
import requests
import html

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Urdu": "ur",
    "Bengali": "bn",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Korean": "ko"
}


def translate_text(text, source, target):
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    data = response.json()

    if data.get("responseStatus") != 200:
        raise ValueError("Translation service returned an error.")

    return html.unescape(
        data["responseData"]["translatedText"]
    )


st.title("🌍 Language Translation Tool")

st.write(
    "Translate text between multiple languages "
    "using an online translation service."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate From",
        list(LANGUAGES.keys()),
        index=0
    )

with col2:
    target_language = st.selectbox(
        "Translate To",
        list(LANGUAGES.keys()),
        index=1
    )

input_text = st.text_area(
    "Enter Your Text",
    placeholder="Type something here...",
    height=150
)

if st.button("Translate", type="primary", use_container_width=True):

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif source_language == target_language:
        st.warning("Choose two different languages.")

    elif len(input_text) > 450:
        st.warning("Please enter fewer than 450 characters.")

    else:
        try:
            with st.spinner("Translating..."):

                translated_text = translate_text(
                    input_text,
                    LANGUAGES[source_language],
                    LANGUAGES[target_language]
                )

            st.success("Translation successful!")

            st.subheader("Translated Text")

            st.text_area(
                "Result",
                value=translated_text,
                height=150
            )

            st.code(translated_text, language=None)

            st.caption(
                f"{source_language} → {target_language}"
            )

        except requests.exceptions.RequestException:
            st.error(
                "Unable to connect to the translation API. "
                "Check your internet connection."
            )

        except (ValueError, KeyError):
            st.error("Translation failed. Please try again.")

st.divider()

st.caption(
    "Built with Python, Streamlit and MyMemory Translation API."
)
