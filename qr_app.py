import streamlit as st
import qrcode
from PIL import Image
from io import BytesIO

# Page config
st.set_page_config(
    page_title="Code QR",
    page_icon="🔷",
    layout="centered"
)

# 🎨 Custom UI Styling (Gradient + Clean Look)
st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #0f172a, #1e3a8a);
        }
        .main {
            background-color: rgba(17, 24, 39, 0.85);
            padding: 20px;
            border-radius: 20px;
        }
        h1 {
            color: #3b82f6;
            text-align: center;
        }
        .subtitle {
            text-align: center;
            color: #9ca3af;
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# 🟦 Header
st.markdown("<h1>Code QR</h1>", unsafe_allow_html=True)
st.markdown('<div class="subtitle">Raghav\'s Project</div>', unsafe_allow_html=True)

# 🔤 Input
data = st.text_input("Enter text / URL / data")

# 🎨 Color Pickers
col1, col2 = st.columns(2)
with col1:
    fg_color = st.color_picker("QR Color", "#000000")
with col2:
    bg_color = st.color_picker("Background Color", "#ffffff")

# 🖼 Logo Upload
logo_file = st.file_uploader("Upload Logo (optional)", type=["png", "jpg", "jpeg"])

# ⚡ QR Generation
def generate_qr(data, fg, bg, logo_file):
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fg, back_color=bg).convert("RGBA")

    if logo_file:
        logo = Image.open(logo_file).convert("RGBA")
        size = img.size[0] // 4
        logo = logo.resize((size, size))

        pos = ((img.size[0] - size) // 2, (img.size[1] - size) // 2)
        img.paste(logo, pos, logo)

    return img

# 📌 Preview + Download
if data:
    qr_img = generate_qr(data, fg_color, bg_color, logo_file)

    st.image(qr_img, caption="QR Preview", use_container_width=True)

    # Convert to downloadable file
    buf = BytesIO()
    qr_img.save(buf, format="PNG")
    byte_im = buf.getvalue()

    st.download_button(
        label="Download QR Code",
        data=byte_im,
        file_name="qr_code.png",
        mime="image/png"
    )


    #cd "C:\Users\Raghav\OneDrive\Desktop"
    #streamlit run qr_app.py