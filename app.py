
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

PHONE = "8348432221"
WHATSAPP = "91" + PHONE

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Soubik Bhunia | Professional Optometrist</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background: #07172e;
    color: white;
    line-height: 1.7;
}

nav {
    position: sticky;
    top: 0;
    z-index: 100;
    background: #091e3a;
    padding: 18px 7%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    border-bottom: 1px solid #183d60;
}

.logo {
    font-size: 23px;
    font-weight: bold;
    color: #36d6e7;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 8px;
    font-size: 14px;
}

nav a:hover {
    color: #36d6e7;
}

.hero {
    min-height: 620px;
    padding: 100px 8%;
    display: flex;
    align-items: center;
    background:
    radial-gradient(circle at 85% 40%, #145078 0%, transparent 35%),
    linear-gradient(120deg, #07172e, #102e50);
}

.hero-content {
    max-width: 750px;
}

.tag {
    color: #36d6e7;
    letter-spacing: 3px;
    font-size: 13px;
    font-weight: bold;
}

.hero h1 {
    font-size: clamp(40px, 7vw, 72px);
    line-height: 1.15;
    margin: 20px 0;
}

.hero h1 span {
    color: #36d6e7;
}

.hero p {
    color: #c4d5e7;
    font-size: 18px;
    max-width: 650px;
    margin-bottom: 30px;
}

.btn {
    display: inline-block;
    background: #22c9dc;
    color: #07172e;
    text-decoration: none;
    padding: 13px 25px;
    border-radius: 7px;
    font-weight: bold;
    margin: 7px 5px 7px 0;
    transition: 0.3s;
}

.btn:hover {
    background: white;
    transform: translateY(-3px);
}

.btn-outline {
    background: transparent;
    border: 1px solid #36d6e7;
    color: white;
}

section {
    padding: 85px 8%;
}

.section-title {
    text-align: center;
    font-size: 35px;
    margin-bottom: 15px;
}

.section-title span {
    color: #36d6e7;
}

.subtitle {
    text-align: center;
    color: #a9bfd3;
    max-width: 650px;
    margin: 0 auto 45px;
}

.about {
    background: #0b203b;
}

.about-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 35px;
    align-items: center;
}

.profile {
    background: linear-gradient(145deg, #123c60, #0a203a);
    border: 1px solid #235578;
    border-radius: 20px;
    padding: 45px 25px;
    text-align: center;
}

.profile-icon {
    font-size: 85px;
    margin-bottom: 15px;
}

.profile h3 {
    color: #36d6e7;
    font-size: 25px;
}

.about-text h3 {
    font-size: 25px;
    margin-bottom: 15px;
    color: #36d6e7;
}

.about-text p {
    color: #c4d5e7;
    margin-bottom: 15px;
}

.job {
    background: #102c4c;
    padding: 18px;
    border-left: 4px solid #36d6e7;
    margin: 15px 0;
    border-radius: 5px;
}

.job strong {
    color: #36d6e7;
}

.services {
    background: #07172e;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 22px;
}

.card {
    background: #102947;
    padding: 30px 25px;
    border-radius: 13px;
    border: 1px solid #1d4868;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-7px);
    border-color: #36d6e7;
}

.card .icon {
    font-size: 38px;
}

.card h3 {
    color: #36d6e7;
    margin: 12px 0;
}

.card p {
    color: #b7cadd;
    font-size: 14px;
}

.career {
    background: #0b203b;
}

.timeline {
    max-width: 750px;
    margin: auto;
    border-left: 3px solid #36d6e7;
    padding-left: 30px;
}

.timeline-item {
    background: #102947;
    padding: 25px;
    margin-bottom: 22px;
    border-radius: 10px;
}

.timeline-item h3 {
    color: #36d6e7;
}

.celebrity {
    background: #07172e;
}

.star {
    text-align: center;
    padding: 30px 15px;
}

.star .star-icon {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    background: linear-gradient(145deg, #17607b, #123151);
    display: grid;
    place-items: center;
    margin: auto auto 15px;
    font-size: 35px;
}

.star h3 {
    color: #36d6e7;
}

.star p {
    color: #b7cadd;
    font-size: 14px;
}

.quote-section {
    background: linear-gradient(120deg, #07516c, #102947);
    text-align: center;
}

.quote {
    max-width: 850px;
    margin: auto;
    padding: 20px;
}

.quote h2 {
    font-size: 30px;
    margin-bottom: 20px;
}

.quote h2 span {
    color: #54e8f1;
}

.quote p {
    color: #d4eaf4;
    font-size: 18px;
}

.appointment {
    background: #0b203b;
    text-align: center;
}

.appointment-box {
    max-width: 750px;
    margin: auto;
    background: #102947;
    padding: 45px 25px;
    border-radius: 17px;
    border: 1px solid #245474;
}

.appointment-box h2 {
    font-size: 32px;
    margin-bottom: 15px;
}

.appointment-box p {
    color: #b7cadd;
    margin-bottom: 20px;
}

.contact {
    background: #07172e;
    text-align: center;
}

.contact h2 {
    font-size: 34px;
    margin-bottom: 20px;
}

.contact p {
    color: #b7cadd;
    margin: 10px;
}

footer {
    background: #041020;
    padding: 25px;
    text-align: center;
    color: #9bb1c6;
    font-size: 13px;
}

footer span {
    color: #36d6e7;
}

@media(max-width: 650px) {
    nav {
        justify-content: center;
        gap: 8px;
    }

    nav a {
        margin: 4px;
        font-size: 12px;
    }

    .hero {
        padding: 75px 7%;
        min-height: 520px;
    }

    section {
        padding: 65px 6%;
    }

    .section-title {
        font-size: 29px;
    }
}
</style>
</head>

<body>

<nav>
    <div class="logo">SB. OPTOMETRY</div>
    <div>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#services">Services</a>
        <a href="#career">Career</a>
        <a href="#contact">Contact</a>
    </div>
</nav>

<!-- HOME -->

<div class="hero" id="home">
    <div class="hero-content">
        <div class="tag">VISION CARE • CLINICAL EXCELLENCE</div>

        <h1>
            See the World<br>
            <span>With Clarity.</span>
        </h1>

        <p>
            Welcome to the professional portfolio of
            <b>Soubik Bhunia</b>, Optometrist.
            Dedicated to eye health, vision care,
            clinical education and making quality
            eye care accessible to everyone.
        </p>

        <a class="btn" href="#appointment">Book an Appointment</a>

        <a class="btn btn-outline" href="tel:8348432221">
            Call Now
        </a>
    </div>
</div>

<!-- ABOUT -->

<section class="about" id="about">

    <h2 class="section-title">About <span>Me</span></h2>

    <p class="subtitle">
        Passion for vision science. Commitment to better eye health.
    </p>

    <div class="about-grid">

        <div class="profile">
            <div class="profile-icon">👨‍⚕️</div>
            <h3>Soubik Bhunia</h3>
            <p>Professional Optometrist</p>
            <p>Clinical Tutor | BLSO</p>
        </div>

        <div class="about-text">
            <h3>Dedicated to Better Vision</h3>

            <p>
                I am Soubik Bhunia, an optometrist with
                an interest in clinical eye care,
                vision assessment and patient education.
            </p>

            <p>
                My professional approach focuses on
                accurate clinical assessment,
                patient-centred care and continuous learning.
            </p>

            <div class="job">
                <strong>Current Professional Role</strong><br>
                Clinical Tutor<br>
                LV Prasad Eye Institute
            </div>

            <div class="job">
                <strong>Additional Designation</strong><br>
                BLSO
            </div>
        </div>

    </div>
</section>

<!-- SERVICES -->

<section class="services" id="services">

    <h2 class="section-title">My <span>Expertise</span></h2>

    <p class="subtitle">
        Supporting healthy vision through clinical
        assessment and eye-care education.
    </p>

    <div class="grid">

        <div class="card">
            <div class="icon">👁️</div>
            <h3>Comprehensive Eye Examination</h3>
            <p>Vision assessment and routine eye health evaluation.</p>
        </div>

        <div class="card">
            <div class="icon">🔍</div>
            <h3>Refraction</h3>
            <p>Assessment of refractive errors and spectacle prescriptions.</p>
        </div>

        <div class="card">
            <div class="icon">🏥</div>
            <h3>Cataract Education</h3>
            <p>Patient education about cataracts, surgical procedures and recovery.</p>
        </div>

        <div class="card">
            <div class="icon">🧬</div>
            <h3>Ophthalmic Diagnostics</h3>
            <p>Interest in clinical diagnostic procedures and eye-care technologies.</p>
        </div>

        <div class="card">
            <div class="icon">📚</div>
            <h3>Clinical Teaching</h3>
            <p>Clinical tutoring, knowledge sharing and professional education.</p>
        </div>

        <div class="card">
            <div class="icon">💙</div>
            <h3>Patient Counselling</h3>
            <p>Promoting awareness, preventive eye care and healthy vision habits.</p>
        </div>

    </div>
</section>

<!-- CAREER -->

<section class="career" id="career">

    <h2 class="section-title">Professional <span>Journey</span></h2>

    <p class="subtitle">
        Learning, teaching and contributing to better eye care.
    </p>

    <div class="timeline">

        <div class="timeline-item">
            <h3>Clinical Tutor</h3>
            <p>LV Prasad Eye Institute</p>
            <p>Current professional profile.</p>
        </div>

        <div class="timeline-item">
            <h3>BLSO</h3>
            <p>Additional professional designation.</p>
        </div>

        <div class="timeline-item">
            <h3>Optometry & Vision Science</h3>
            <p>Committed to continuing education and clinical development.</p>
        </div>

    </div>
</section>

<!-- CELEBRITY INSPIRATION -->

<section class="celebrity">

    <h2 class="section-title">
        Celebrity <span>Style Inspiration</span>
    </h2>

    <p class="subtitle">
        Confidence, personality and the power of expression.
        Inspired by well-known Bollywood and Indian entertainment icons.
        These are personal style inspirations, not professional endorsements.
    </p>

    <div class="grid">

        <div class="card star">
            <div class="star-icon">★</div>
            <h3>Priyanka Chopra</h3>
            <p>Confidence and global personality.</p>
        </div>

        <div class="card star">
            <div class="star-icon">★</div>
            <h3>Deepika Padukone</h3>
            <p>Elegance and individuality.</p>
        </div>

        <div class="card star">
            <div class="star-icon">★</div>
            <h3>Alia Bhatt</h3>
            <p>Freshness and self-expression.</p>
        </div>

        <div class="card star">
            <div class="star-icon">★</div>
            <h3>Shah Rukh Khan</h3>
            <p>Charisma and confidence.</p>
        </div>

        <div class="card star">
            <div class="star-icon">★</div>
            <h3>Amitabh Bachchan</h3>
            <p>Timeless personality and presence.</p>
        </div>

        <div class="card star">
            <div class="star-icon">★</div>
            <h3>Aishwarya Rai Bachchan</h3>
            <p>Grace and elegance.</p>
        </div>

    </div>
</section>

<!-- MOTIVATION -->

<section class="quote-section">

    <div class="quote">
        <h2>
            "Your eyes are the windows to
            <span>your world.</span>"
        </h2>

        <p>
            Protect your vision. Prioritise regular eye examinations.
            Never ignore changes in your eyesight.
        </p>
        <br>
        <h3>See Better. Live Better. Smile Brighter.</h3>
    </div>

</section>

<!-- APPOINTMENT -->

<section class="appointment" id="appointment">

    <div class="appointment-box">
        <h2>Book Your <span style="color:#36d6e7">Appointment</span></h2>

        <p>
            Take the first step towards better vision.
            Contact Soubik Bhunia for appointment enquiries.
        </p>

        <a class="btn" href="tel:8348432221">
            📞 Call to Book
        </a>

        <a class="btn btn-outline"
           href="https://wa.me/91""" + WHATSAPP + """?text=Hello%20Soubik%2C%20I%20would%20like%20to%20enquire%20about%20an%20eye%20examination.">
            WhatsApp Enquiry
        </a>

        <p style="margin-top:20px;">
            Phone: +91 """ + PHONE + """
        </p>

    </div>
</section>

<!-- CONTACT -->

<section class="contact" id="contact">

    <h2>Let's <span style="color:#36d6e7">Connect</span></h2>

    <p>Professional Optometrist: Soubik Bhunia</p>
    <p>Clinical Tutor | LV Prasad Eye Institute</p>
    <p>Additional designation: BLSO</p>
    <p>Phone: +91 """ + PHONE + """</p>

    <a class="btn" href="tel:8348432221">
        Contact Me
    </a>

    <a class="btn btn-outline"
       href="https://wa.me/91""" + WHATSAPP + """">
        WhatsApp
    </a>

</section>

<footer>
    <p>© 2026 <span>Soubik Bhunia</span> | Optometrist Portfolio</p>
    <p>Dedicated to Better Vision and Better Eye Health.</p>
</footer>

</body>
</html>
"""


class PortfolioHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))

    def log_message(self, format, *args):
        print("Website request:", args)


server = HTTPServer(("127.0.0.1", 8000), PortfolioHandler)

print("--------------------------------------")
print(" SOUBIK BHUNIA PORTFOLIO WEBSITE")
print("--------------------------------------")
print("Website running successfully!")
print("Open: http://127.0.0.1:8000")
print("Press CTRL + C to stop the website.")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\\nWebsite stopped.")
    server.server_close()