import streamlit as st
import time
import os

# Page configuration
st.set_page_config(page_title="Happy Birthday Princess 💖", page_icon="🎂", layout="centered")

# CSS Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Great+Vibes&family=Poppins:wght@300;400;600;700&display=swap');

    .stApp {
        background: linear-gradient(-45deg, #ff9a9e, #fecfef, #a1c4fd, #c2e9fb, #fbc2eb);
        background-size: 400% 400%;
        animation: gradientBG 12s ease infinite;
        font-family: 'Poppins', sans-serif;
        color: #4a0e17;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    #MainMenu, footer, header {visibility: hidden;}

    .glass-card {
        background: rgba(255, 255, 255, 0.75);
        backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 15px 35px rgba(219, 39, 119, 0.2);
        border: 2px solid rgba(255, 255, 255, 0.8);
        margin: 15px 0;
        text-align: center;
    }

    .countdown-number {
        font-size: 100px;
        font-weight: 800;
        color: #db2777;
    }

    .cursive-title {
        font-family: 'Great Vibes', cursive;
        font-size: 50px;
        color: #9d174d;
    }

    .sub-title {
        font-family: 'Dancing Script', cursive;
        font-size: 30px;
        color: #be185d;
    }

    .stButton > button {
        background: linear-gradient(45deg, #ff416c, #ff4b2b) !important;
        color: white !important;
        border-radius: 50px !important;
        padding: 12px 30px !important;
        font-size: 18px !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: 0 8px 20px rgba(255, 65, 108, 0.4) !important;
    }
    </style>
""", unsafe_allow_html=True)

# Helper function to get image path
def get_image_path(filename_base):
    possible_names = [
        f"{filename_base}.JPG",
        f"{filename_base}.jpg",
        f"{filename_base} .JPG",
        f"{filename_base} .jpg",
        f"{filename_base.lower()}.JPG",
        f"{filename_base.lower()}.jpg"
    ]
    for name in possible_names:
        if os.path.exists(name):
            return name
    return f"{filename_base}.JPG"

# State setup
if 'phase' not in st.session_state:
    st.session_state.phase = 'countdown'
if 'photo_index' not in st.session_state:
    st.session_state.photo_index = 0
if 'cake_cut' not in st.session_state:
    st.session_state.cake_cut = False

# 1. Countdown
if st.session_state.phase == 'countdown':
    placeholder = st.empty()
    for count in [3, 2, 1]:
        placeholder.markdown(f"<div style='text-align: center; margin-top: 140px;'><h1 class='countdown-number'>{count}</h1></div>", unsafe_allow_html=True)
        time.sleep(1)
    placeholder.empty()
    st.session_state.phase = 'welcome'
    st.rerun()

# 2. Welcome Screen
elif st.session_state.phase == 'welcome':
    st.markdown("<div style='text-align: center; margin-top: 20px;'><div style='font-size: 70px;'>👑</div><h1 class='cursive-title'>Happy Birthday Princess</h1></div>", unsafe_allow_html=True)
    
    st.markdown("<div class='glass-card'><p style='font-size: 20px; color: #be185d; font-weight: 600;'>My baby girl was born 20 years ago today 💕</p><p style='font-size: 16px; color: #831843;'>Today is all about celebrating the most lovely and special person! Here is a little surprise journey for you...</p></div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Unfold Surprise ✨", use_container_width=True):
            st.session_state.phase = 'photos'
            st.rerun()

# 3. Photo Gallery
elif st.session_state.phase == 'photos':
    photos = [get_image_path("Pic1"), get_image_path("Pic2"), get_image_path("Pic3"), get_image_path("Pic4"), get_image_path("Pic5")]
    captions = [
        "A smile that brightens up the whole world 🌟",
        "Pure grace and effortless beauty 💕",
        "The sweetest memories we cherish forever 🌸",
        "A precious soul with a heart of gold ✨",
        "Together celebrating the most wonderful day 💖"
    ]
    
    st.markdown("<div style='text-align: center;'><h2 class='cursive-title'>Precious Memories</h2></div>", unsafe_allow_html=True)
    
    current_img = photos[st.session_state.photo_index]
    
    if os.path.exists(current_img):
        st.image(current_img, use_container_width=True)
    else:
        st.warning(f"Image '{current_img}' not found in folder.")
        
    st.markdown(f"<div class='glass-card'><p class='sub-title'>{captions[st.session_state.photo_index]}</p><p style='color: #db2777;'>Photo {st.session_state.photo_index + 1} of 5</p></div>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.session_state.photo_index < 4:
            if st.button("Next Memory ➔", use_container_width=True):
                st.session_state.photo_index += 1
                st.rerun()
        else:
            if st.button("Time To Cut Cake! 🎂", use_container_width=True):
                st.session_state.phase = 'cake'
                st.rerun()

# 4. Interactive Cake Cutting Animation
elif st.session_state.phase == 'cake':
    st.markdown("<div style='text-align: center;'><h1 class='cursive-title'>Cake Cutting Ceremony 🎂</h1></div>", unsafe_allow_html=True)
    
    if not st.session_state.cake_cut:
        st.markdown("<div class='glass-card'><div style='font-size: 100px;'>🎂</div><p style='font-size: 22px; font-weight: 600; color: #be185d;'>Make a wish and click below to cut the cake!</p></div>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔪 Cut The Cake!", use_container_width=True):
                st.session_state.cake_cut = True
                st.balloons()
                st.rerun()
    else:
        st.balloons()
        st.snow()
        st.markdown("<div class='glass-card'><div style='font-size: 100px;'>🍰🎉✨</div><h2 class='sub-title' style='font-size: 36px;'>Happy Birthday, My Girl! 💕</h2><p style='color: #831843;'>Wishing you sweet moments and joy forever!</p></div>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("Read Special Message 💌", use_container_width=True):
                st.session_state.phase = 'message'
                st.rerun()

# 5. Clean Final Message Screen
elif st.session_state.phase == 'message':
    st.balloons()
    st.markdown("<div style='text-align: center;'><h1 class='cursive-title'>A Special Note 💌</h1></div>", unsafe_allow_html=True)
    
    st.markdown("<div class='glass-card'><p style='font-size: 35px;'>💌</p><p style='font-family: \"Dancing Script\", cursive; font-size: 26px; line-height: 1.6; color: #831843;'>Happy Birthday, My Girl! 💖<br><br>You deserve all the happiness, magical smiles, and endless love in the world today and always. Your laugh has a way of making everything around you brighter, and your gentle heart makes everyone feel so special. May this year bring you endless joy, success, and all the sweet things you've ever wished for! ✨</p><hr style='border: none; border-top: 2px dashed #fbcfe8; margin: 20px 0;'><p style='font-size: 16px; color: #db2777; font-weight: 700;'>Crafted with love by suryans ❤️</p></div>", unsafe_allow_html=True)
    
    st.markdown("<div class='glass-card' style='background: rgba(219, 39, 119, 0.15); border: 2px solid #db2777;'><h2 class='cursive-title' style='font-size: 42px;'>Thank You For Being You! 💕</h2><p style='color: #9d174d;'>Hope this brought a huge smile on your face ✨</p></div>", unsafe_allow_html=True)