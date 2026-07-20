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

# ---- Load image as base64 ----
with open("contact.jpg", "rb") as img_file:
    img_base64 = base64.b64encode(img_file.read()).decode()

# ---- Contact Section ----
st.markdown(f"""
<div class="contact-container">
    <div class="contact-box">
        <div class="contact-info">
            <h2>Contact Us</h2>
            <p>📧 <strong>Email 1:</strong> <a href="mailto:ehaabullah912@gmail.com">ehaabullah912@gmail.com</a></p>
            <p>📧 <strong>Email 2:</strong> <a href="mailto:hypermalik18@gmail.com">hypermalik18@gmail.com</a></p>
            <div class="social-icons">
                <a href="https://linkedin.com" target="_blank"><i class="fab fa-linkedin"></i></a>
                <a href="https://instagram.com" target="_blank"><i class="fab fa-instagram"></i></a>
                <a href="https://facebook.com" target="_blank"><i class="fab fa-facebook"></i></a>
            </div>
        </div>
        <div class="contact-image">
            <img src="data:image/jpeg;base64,{img_base64}" alt="Contact">
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- Footer ----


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