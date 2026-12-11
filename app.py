
import streamlit as st
import os
from PIL import Image

st.set_page_config(
    page_title="Birthday Surprise ❤️",
    page_icon="🎂",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@400;600;700&display=swap');

.stApp {
    background: linear-gradient(135deg, #fff0f5, #ffe4ec, #fff5f8);
}

h1, h2, h3, p, div, label {
    font-family: 'Dancing Script', cursive !important;
}

.main-title {
    text-align: center;
    color: #c2185b;
    font-size: 45px;
    font-style: italic;
    font-weight: bold;
}

.question {
    text-align: center;
    color: #ad1457;
    font-size: 35px;
    font-style: italic;
}

.birthday {
    text-align: center;
    color: #d81b60;
    font-size: 45px;
    font-style: italic;
    font-weight: bold;
    padding: 15px;
}

.message {
    text-align: center;
    color: #ad1457;
    font-size: 25px;
    font-style: italic;
}

.stButton > button {
    width: 100%;
    background-color: #e91e63;
    color: white;
    border-radius: 15px;
    border: none;
    padding: 12px;
    font-size: 22px;
    font-style: italic;
}

.stButton > button:hover {
    background-color: #ad1457;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Main heading
st.markdown(
    '<div class="main-title">A Little Birthday Surprise ❤️</div>',
    unsafe_allow_html=True
)

st.write("")

# Session state
if "choice" not in st.session_state:
    st.session_state.choice = None

# First page
if st.session_state.choice is None:

    st.markdown(
        '<div class="question">What is your name? 💗</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("A) Moyna 💕"):
            st.session_state.choice = "Moyna"
            st.rerun()

    with col2:
        if st.button("B) Cutuputu 💕"):
            st.session_state.choice = "Cutuputu"
            st.rerun()

# Birthday page
else:

    if st.session_state.choice == "Moyna":
        birthday_name = "Cutuputu"
    else:
        birthday_name = "Moyna"

    st.balloons()

    st.markdown(
        f'<div class="birthday">Happy Birthday {birthday_name}! 🎂</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="message">May your life always be filled with '
        'love, happiness and beautiful moments! ❤️</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # Display uploaded photos
    photo_folder = "photos"

    photos = []

    if os.path.exists(photo_folder):
        photos = sorted([
            f for f in os.listdir(photo_folder)
            if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
        ])

    if photos:

        st.markdown(
            '<div class="message">Some beautiful memories ❤️</div>',
            unsafe_allow_html=True
        )

        columns = st.columns(2)

        for i, photo in enumerate(photos):
            image_path = os.path.join(photo_folder, photo)

            with columns[i % 2]:
                image = Image.open(image_path)
                st.image(image, use_container_width=True)

    st.write("")

    st.markdown(
        '<div class="message">Lots of love! 💖</div>',
        unsafe_allow_html=True
    )

    if st.button("See Again ❤️"):
        st.session_state.choice = None
        st.rerun()
