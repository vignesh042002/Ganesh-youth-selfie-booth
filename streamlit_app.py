import streamlit as st
from PIL import Image

st.set_page_config(page_title="Ganesh Selfie Booth", page_icon="🙏")

st.title("🙏 Ganesh Chaturthi AI Selfie Booth")
st.write("Upload your selfie and get a beautiful Ganesh-themed photo!")

uploaded_file = st.file_uploader(
    "Upload your selfie",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    user_img = Image.open(uploaded_file).convert("RGBA")

    frame = Image.open("frame.png").convert("RGBA")

    # Resize selfie
    user_img = user_img.resize((700, 700))

    # Create background
    background = Image.new("RGBA", frame.size, (255, 255, 255, 255))

    # Center selfie
    x = (frame.width - user_img.width) // 2
    y = (frame.height - user_img.height) // 2

    background.paste(user_img, (x, y))

    # Overlay frame
    final = Image.alpha_composite(background, frame)

    st.image(final)

    st.download_button(
        "📥 Download",
        data=final.tobytes(),
        file_name="Ganesh_Selfie.png"
    )
