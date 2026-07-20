import streamlit as st
import cv2
import numpy as np
from keras.models import load_model
import tempfile
import time
import base64
# Load CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---- Header ----
st.markdown("""
<div class="header">
    <div class="nav">
        <h2 class="logo">Deepfake Detector</h2>
        <ul class="nav-links">
            <li><a href="/" target="_self">Home</a></li>
            <li><a href="/About" target="_self">About</a></li>
            <li><a href="/Services" target="_self">Services</a></li>
            <li><a href="/Project" target="_self">Projects</a></li>
            <li><a href="/Contact" target="_self">Contact</a></li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- Hero Section ----
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

img_base64 = get_base64_image("img.jpg")

st.markdown(f"""
<div class="hero">
    <div class="hero-text">
        <h1 class="slide-top">Deepfake Video Detection System</h1>
        <p>Upload a video and let our system detect whether it's REAL or FAKE using AI.</p>
    </div>
    <div class="hero-image">
        <img src="data:image/jpeg;base64,{img_base64}" alt="Deepfake Detection" style="max-width:100%; border-radius:10px;">
    </div>
</div>
""", unsafe_allow_html=True)


# Load model
model = load_model('dfd_testcode.h5')
img_height = model.input_shape[1]
img_width = model.input_shape[2]

def predict_frame(frame):
    frame_resized = cv2.resize(frame, (img_width, img_height))
    frame_array = np.array(frame_resized) / 255.0
    frame_array = np.expand_dims(frame_array, axis=0)
    prediction = model.predict(frame_array)
    return prediction[0][0]

# ---- Upload Section ----
st.markdown('<div class="upload-section"><h3>Upload a video file (MP4)</h3>', unsafe_allow_html=True)
uploaded_file = st.file_uploader("", type=["mp4"])

if uploaded_file:
    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(uploaded_file.read())

    if st.button("🔍 Predict"):
        cap = cv2.VideoCapture(tfile.name)
        frame_count, real_score, fake_score = 0, 0, 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            frame_count += 1
            if frame_count % 8 == 0:
                pred = predict_frame(frame)
                fake_score += int(pred >= 0.5)
                real_score += int(pred < 0.5)

        cap.release()
        time.sleep(0.5)

        st.markdown(f"<h3 class='stats'>Length of video: {frame_count // 30} sec</h3>", unsafe_allow_html=True)
        st.markdown(f"<h3 class='stats'>No of Frames: {frame_count // 8}</h3>", unsafe_allow_html=True)

        result = "Fake" if fake_score > real_score else "Real"
        st.markdown(f"<div class='result-box {'error' if result == 'Fake' else 'success'}'>"
                    f"{'❌' if result == 'Fake' else '✅'} Prediction: <strong>{result} Video Detected!</strong>"
                    "</div>", unsafe_allow_html=True)


# # ---- Load Images for Sections ----
# import base64

# def get_base64_image(path):
#     with open(path, "rb") as img_file:
#         return base64.b64encode(img_file.read()).decode()

# # Load section images (make sure files exist in same folder)
# about_img = get_base64_image("about.jpg")
# services_img = get_base64_image("services.jpg")
# project_img = get_base64_image("project.jpg")
# contact_img = get_base64_image("contact.jpg")


# st.markdown(f"""
# <div class="about-container slide-in">
#     <div class="about-text">
#         <h1>About Us</h1>
#         <p>
#             This project is focused on detecting deepfake videos using a convolutional neural network.<br>
#             We aim to help users identify fake media with the power of AI.
#         </p>
#     </div>
#     <div class="about-image">
#         <img src="data:image/jpeg;base64,{img_base64}" alt="Deepfake Illustration">
#     </div>
# </div>
# """, unsafe_allow_html=True)


# # ---- Section: Services ----
# st.markdown(f"""
# <div class="services-wrapper">
#     <div class="services-section">
#         <div class="text-column fade-in">
#             <h1 class="services-heading">Our Services</h1>
#             <ul class="services-list">
#                 <li><strong>Deepfake Detection:</strong> AI to identify manipulated videos.</li>
#                 <li><strong>Model Integration:</strong> Embed detection into your system easily.</li>
#                 <li><strong>Custom Tools:</strong> Video forensic tools for real-world use.</li>
#             </ul>
#         </div>
#         <div class="image-column fade-in">
#             <img src="data:image/jpeg;base64,{img_base64}" alt="Service Image" class="services-image">
#         </div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # ---- Section: Projects ----
# st.markdown(f"""
# <div class="projects-wrapper">
#     <div class="content-section slide-in">
#         <div class="text-column">
#             <h1 class="project-heading">Our Current Projects</h1>
#             <ul class="project-list">
#                 <li><strong>Real-time Deepfake Monitoring:</strong> Continuously scans for suspicious content.</li>
#                 <li><strong>Video Platform Integration:</strong> Embeds into content-sharing websites.</li>
#                 <li><strong>Dataset Expansion:</strong> Collecting and labeling deepfake vs real samples at scale.</li>
#             </ul>
#         </div>
#         <div class="image-column">
#             <img src="data:image/jpeg;base64,{img_base64}" alt="Deepfake Detection" class="project-image">
#         </div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # ---- Section: Contact ----
# st.markdown(f"""
# <div class="contact-container">
#     <div class="contact-box">
#         <div class="contact-info">
#             <h2>Contact Us</h2>
#             <p>📧 <strong>Email 1:</strong> <a href="mailto:ehaabullah912@gmail.com">ehaabullah912@gmail.com</a></p>
#             <p>📧 <strong>Email 2:</strong> <a href="mailto:hypermalik18@gmail.com">hypermalik18@gmail.com</a></p>
#         </div>
#         <div class="contact-image">
#             <img src="data:image/jpeg;base64,{img_base64}" alt="Contact">
#         </div>
#     </div>
# </div>
# """, unsafe_allow_html=True)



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