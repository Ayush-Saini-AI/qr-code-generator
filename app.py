import streamlit as st
import qrcode
from io import BytesIO

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="QR Code Generator",
    page_icon="🔳",
    layout="centered"
)

st.markdown("""
<style>

/* HIDE STREAMLIT TOP BAR, MENU, AND TOOLBAR */
header { visibility: hidden; }
#MainMenu { visibility: hidden; }
[data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
.block-container { padding-top: 0rem !important; background: transparent !important; }
.stApp { margin-top: 0px !important; }

/* BACKGROUND */
body {
    background: linear-gradient(135deg, #f8f9fa, #eef2ff);
}

/* MAIN CARD */
.main-card {
    background: white;
    padding: 2rem;
    border-radius: 16px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.08);
    max-width: 760px;
    margin: 2rem auto;
    width: calc(100% - 2rem);
}

/* Make images responsive */
.main-card img { max-width: 100%; height: auto; display: block; margin: 0 auto; }

/* Columns: use flex and allow wrapping */
.main-card div[role="group"] { display: flex; gap: 1rem; align-items: flex-start; }
.main-card div[role="group"] > div { flex: 1; min-width: 0; }

/* TEXT */
.title {
    font-size: 2.2rem;
    font-weight: 700;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #6c757d;
    margin-bottom: 1.5rem;
}

/* WIDGETS: ensure full width on small screens */
[data-testid="stTextArea"] textarea { width: 100% !important; box-sizing: border-box; }
[data-testid="stSlider"] { width: 100% !important; }
[data-testid="stColorPicker"] { width: auto !important; }
.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 3rem;
    font-size: 16px;
    background: linear-gradient(90deg, #6366f1, #4f46e5);
    color: white;
    border: none;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4f46e5, #4338ca);
}

.stDownloadButton > button {
    width: 100%;
    border-radius: 12px;
    height: 3rem;
}

/* FOOTER */
.footer {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    text-align: center;
    padding: 10px;
    font-size: 14px;
    color: #6c757d;
}

/* RESPONSIVE ADJUSTMENTS */
@media (max-width: 900px) {
    .main-card { padding: 1.5rem; }
    .title { font-size: 1.9rem; }
}

@media (max-width: 600px) {
    .main-card { padding: 1rem; border-radius: 12px; margin: 1rem; }
    .title { font-size: 1.4rem; }
    .subtitle { font-size: 0.95rem; }
    .main-card div[role="group"] { flex-direction: column; }
    .stButton > button, .stDownloadButton > button { height: 2.6rem; font-size: 14px; }
    [data-testid="stTextArea"] textarea { min-height: 100px; }
    .footer { font-size: 13px; padding: 8px; position: relative; }
}

</style>
""", unsafe_allow_html=True)


# ------------------ UI ------------------
st.markdown('<div class="main-card">', unsafe_allow_html=True)

st.markdown('<div class="title">QR Code Generator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Generate beautiful QR codes instantly</div>',
    unsafe_allow_html=True
)

# Input
text = st.text_area(
    "Enter text ",
    height=140,
    placeholder="Type your text here..."
)

# Customization
col1, col2 = st.columns(2)

with col1:
    size = st.slider("QR Size", 5, 20, 10)

with col2:
    border = st.slider("Border", 1, 8, 4)

fill_color = st.color_picker("QR Color", "#111827")
bg_color = st.color_picker("Background Color", "#FFFFFF")

# Generate button
if st.button("Generate QR Code"):
    if text.strip() == "":
        st.warning("Please enter some text")
    else:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=size,
            border=border,
        )
        qr.add_data(text)
        qr.make(fit=True)

        img = qr.make_image(
            fill_color=fill_color,
            back_color=bg_color
        )

        buffer = BytesIO()
        img.save(buffer, format="PNG")

        st.image(buffer.getvalue(), caption="Generated QR Code")

        st.download_button(
            label="⬇ Download QR Code",
            data=buffer.getvalue(),
            file_name="qr_code.png",
            mime="image/png"
        )

st.markdown('</div>', unsafe_allow_html=True)

# ------------------ FOOTER ------------------
st.markdown("""
<div class="footer">
    Made by <strong>Ayush Saini</strong>
</div>
""", unsafe_allow_html=True)
