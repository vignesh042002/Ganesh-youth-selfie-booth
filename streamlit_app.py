import streamlit as st
from PIL import Image
from io import BytesIO
import os

st.set_page_config(page_title="Ganesh Selfie Booth", page_icon="🙏")

st.title("🙏 Ganesh Chaturthi AI Selfie Booth")
st.write("Upload your selfie and get a beautiful Ganesh-themed photo!")

uploaded_file = st.file_uploader(
    "Upload your selfie",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    # Load uploaded image
    user_img = Image.open(uploaded_file).convert("RGBA")

    # Resize selfie
    user_img.thumbnail((700, 700))

    # Check whether frame exists
    if os.path.exists("frame.png"):

        frame = Image.open("frame.png").convert("RGBA")

        background = Image.new("RGBA", frame.size, (255, 255, 255, 255))

        x = (frame.width - user_img.width) // 2
        y = (frame.height - user_img.height) // 2

        background.paste(user_img, (x, y), user_img)

        final = Image.alpha_composite(background, frame)

    else:
        st.warning("⚠ frame.png not found. Showing uploaded image only.")
        final = user_img

    st.image(final, use_container_width=True)

    # Save image to bytes
    buf = BytesIO()
    final.save(buf, format="PNG")
    byte_im = buf.getvalue()

    st.download_button(
        label="📥 Download Image",
        data=byte_im,
        file_name="Ganesh_Selfie.png",
        mime="image/png"
    )
