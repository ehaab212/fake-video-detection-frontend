import streamlit as st
import base64

# ---- Header ----
st.markdown("""
<div class="header">
    <div class="nav">
        <h2 class="logo">Deepfake Detector</h2>
        <ul class="nav-links">
            <li><a href="/" target="_self">Home</a></li>
            <li><a href="/About" target="_self">About</a></li>
            <li><a href="/Services" target="_self">Services</a></li>
            <li><a href="/Projects" target="_self">Projects</a></li>
            <li><a href="/Contact" target="_self">Contact</a></li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- Load CSS ----
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---- Load services image ----
with open("services.jpg", "rb") as img_file:
    img_base64 = base64.b64encode(img_file.read()).decode()

# ---- Services Section ----
st.markdown(f"""
<div class="services-wrapper">
    <div class="services-section">
        <div class="text-column fade-in">
            <h1 class="services-heading">Our Services</h1>
            <ul class="services-list">
                <li><strong>Deepfake Detection:</strong> AI to identify manipulated videos.</li>
                <li><strong>Model Integration:</strong> Embed detection into your system easily.</li>
                <li><strong>Custom Tools:</strong> Video forensic tools for real-world use.</li>
            </ul>
        </div>
        <div class="image-column fade-in">
            <img src="data:image/jpeg;base64,{img_base64}" alt="Service Image" class="services-image">
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- Footer (DO NOT CHANGE) ----
st.markdown("""
<!-- Load Font Awesome -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

<style>
.footer {
    padding: 15px 20px;
    background-color: #555879;
    color: #F4EBD3;
    text-align: center;
    border-top: 2px solid #DED3C4;
    margin-top: 40px;
}

.footer a {
    margin: 0 12px;
    color: #F4EBD3;
    font-size: 22px;
    text-decoration: none;
    transition: color 0.3s ease;
}

.footer a:hover {
    color: #DED3C4;
}
</style>

<div class="footer">
    <p>© 2025 Deepfake Detection. All rights reserved.</p>
    <div>
        <a href="https://www.linkedin.com/in/your-profile" target="_blank"><i class="fab fa-linkedin"></i></a>
        <a href="https://www.instagram.com/your-profile" target="_blank"><i class="fab fa-instagram"></i></a>
        <a href="https://www.facebook.com/your-profile" target="_blank"><i class="fab fa-facebook"></i></a>
    </div>
</div>
""", unsafe_allow_html=True)
