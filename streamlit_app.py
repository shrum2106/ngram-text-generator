
import streamlit as st
import random
from pathlib import Path

from tinygen.ngram import (
    NGramModel,
    clean_corpus,
    generate
)

st.set_page_config(
    page_title="N-Gram Text Generator",
    page_icon="📝",
    layout="centered"
)

st.title("N-Gram Text Generator")
st.write("Generate announcements using an N-Gram language model.")


@st.cache_resource
def load_model():
    data_path = Path(__file__).parent / "data" / "announcements_train.txt"

    with open(data_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    cleaned_lines = clean_corpus(lines)

    model = NGramModel(n=3, k=0.01)
    model.fit(cleaned_lines)

    return model


try:
    model = load_model()
    st.success("N-Gram model loaded successfully!")

    st.subheader("Generation Settings")

    strategy = st.selectbox(
        "Choose decoding strategy",
        ["greedy", "sample"]
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.1,
        max_value=2.0,
        value=1.0,
        step=0.1
    )

    top_k = st.number_input(
        "Top-k (0 means disabled)",
        min_value=0,
        max_value=100,
        value=0
    )

    top_p = st.slider(
        "Top-p",
        min_value=0.0,
        max_value=1.0,
        value=0.0,
        step=0.05
    )

    number = st.slider(
        "Number of announcements",
        min_value=1,
        max_value=10,
        value=3
    )

    if st.button("Generate Text"):
        st.subheader("Generated Announcements")

        rng = random.Random(2027)

        for i in range(number):
            result = generate(
                model,
                rng,
                strategy=strategy,
                temperature=temperature,
                top_k=top_k if top_k > 0 else None,
                top_p=top_p if top_p > 0 else None
            )

            st.write(str(i + 1) + ". " + result)

except Exception as error:
    st.error("Could not load the model.")
    st.exception(error)
