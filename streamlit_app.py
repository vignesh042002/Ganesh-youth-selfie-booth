import streamlit as st
from PIL import Image, ImageDraw, ImageFont
from rembg import remove
from io import BytesIO

st.set_page_config(
    page_title="🙏 Ganesh AI Selfie Booth",
    page_icon="🙏",
    layout="centered"
)

st.title("🙏 Ganesh AI Selfie Booth")
st.write("Upload your selfie and become part of the Ganesh Chaturthi celebration!")

uploaded = st.file_uploader(
    "Upload Selfie",
    type=["jpg", "jpeg", "png"]
)

if uploaded:

    with st.spinner("Removing background..."):

        input_image = Image.open(uploaded).convert("RGBA")

        output = remove(input_image)

        person = Image.open(BytesIO(output)).convert("RGBA")

    background = Image.open("background.jpg").convert("RGBA")

    background = background.resize((1080, 1080))

    # Resize person
    max_height = 800

    ratio = max_height / person.height

    new_width = int(person.width * ratio)

    person = person.resize((new_width, max_height))

    # Position person
    x = (background.width - person.width) // 2

    y = background.height - person.height - 50

    background.paste(person, (x, y), person)

    draw = ImageDraw.Draw(background)

    try:
        font = ImageFont.truetype("arial.ttf", 55)
    except:
        font = ImageFont.load_default()

    text = "🙏 Happy Ganesh Chaturthi 2026 🙏"

    bbox = draw.textbbox((0, 0), text, font=font)

    text_width = bbox[2] - bbox[0]

    draw.rectangle(
        (
            0,
            0,
            background.width,
            90
        ),
        fill=(255, 140, 0, 210)
    )

    draw.text(
        (
            (background.width-text_width)//2,
            18
        ),
        text,
        fill="white",
        font=font
    )

    st.success("Image Generated!")

    st.image(background, use_container_width=True)

    buf = BytesIO()

    background.save(buf, format="PNG")

    st.download_button(
        "📥 Download",
        buf.getvalue(),
        "Ganesh_AI_Selfie.png",
        "image/png"
    )

    st.balloons()
