import streamlit as st
import streamlit.components.v1 as components
import time
import base64
import os
from datetime import datetime
import pandas as pd
import plotly.express as px
import requests

page_icon_asset = "logo.png" if os.path.exists("logo.png") else "📊"

st.set_page_config(
    page_title="BASTARMETER - Digital Measurement, Analytics & Live Bastar Insights",
    page_icon=page_icon_asset,
    layout="wide",
    initial_sidebar_state="expanded"
)

def get_logo_base64():
    if os.path.exists("logo.png"):
        with open("logo.png", "rb") as f:
            data = base64.b64encode(f.read()).decode()
            return f'<img src="data:image/png;base64,{data}" style="height: 54px; border-radius: 8px; object-fit: contain; background: #07192c; padding: 4px 10px;">'
    return '<div style="background:#07192c;color:#38bdf8;font-weight:900;padding:10px 14px;border-radius:8px;font-size:18px;letter-spacing:1px;">📊 BASTARMETER</div>'

logo_html = get_logo_base64()

@st.cache_data(ttl=600)
def get_bastar_live_weather():
    try:
        url = "https://open-meteo.com"
        res = requests.get(url, timeout=5).json()
        curr = res["current"]
        temp = curr["temperature_2m"]
        humidity = curr["relative_humidity_2m"]
        wind = curr["wind_speed_10m"]
        precip = curr["precipitation"]
        code = curr["weather_code"]
        rain_codes = [51, 53, 55, 61, 63, 65, 80, 81, 82, 95, 96, 99]
        if precip > 0 or code in rain_codes:
            auto_season = "Monsoon"
        elif temp >= 29:
            auto_season = "Summer"
        else:
            auto_season = "Winter"
        return temp, humidity, wind, auto_season
    except Exception:
        return 21.5, 62, 8.4, "Winter"

live_temp, live_humidity, live_wind, detected_season = get_bastar_live_weather()

if os.path.exists("logo.png"):
    st.sidebar.image("logo.png", use_container_width=True)
else:
    st.sidebar.title("📊 BASTARMETER")

st.sidebar.success(f"📍 जगदलपुर लाइव: {live_temp}°C | नमी: {live_humidity}% | हवा: {live_wind} km/h")

theme_choice = st.sidebar.radio(
    "🌦️ बस्तर मौसम थीम (Theme):",
    ["🤖 Auto (Live Bastar Weather)", "❄️ Winter (सर्दी)", "🌧️ Monsoon (मानसून)", "☀️ Summer (गर्मी)"]
)

if "Auto" in theme_choice:
    active_season = detected_season
elif "Winter" in theme_choice:
    active_season = "Winter"
elif "Monsoon" in theme_choice:
    active_season = "Monsoon"
else:
    active_season = "Summer"

menu = st.sidebar.radio(
    "📌 बस्तर डैशबोर्ड मेनू:",
    [
        "📊 बस्तर लाइव मीटर (Live Bastar)",
        "🗺️ बस्तर के 7 जिलों का डेटा (Districts)",
        "🏞️ पर्यटन और वन उपज (Tourism & Forest)"
    ]
)

if active_season == "Winter":
    theme_bg = "linear-gradient(135deg, #07192c 0%, #1e3e62 100%)"
    card_bg = "rgba(255, 255, 255, 0.94)"
    text_color = "#ffffff"
    banner_title = f"Garma-garam Bastar Winter! ({live_temp}°C) ❄️"
    banner_sub = "चित्रकोट की धुंध और जगदलपुर की ठंड के साथ बस्तर के प्रति सेकंड लाइव आंकड़े।"
    particle_type = "snow"
elif active_season == "Monsoon":
    theme_bg = "linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%)"
    card_bg = "rgba(240, 248, 255, 0.94)"
    text_color = "#ffffff"
    banner_title = f"Bastar Monsoon Live! ({live_temp}°C) 🌧️"
    banner_sub = "इंद्रावती नदी की लहरें, तीरथगढ़ का झरना और बस्तर का रियल-टाइम लाइव डेटा।"
    particle_type = "rain"
else:
    theme_bg = "linear-gradient(135deg, #ff7e5f 0%, #feb47b 100%)"
    card_bg = "rgba(255, 252, 245, 0.95)"
    text_color = "#2d1400"
    banner_title = f"Bright Bastar Summer! ({live_temp}°C) ☀️"
    banner_sub = "कांगेर घाटी की धूप और बस्तर संभाग के लाइव मीटर — माउस घुमाकर इफेक्ट देखें।"
    particle_type = "sun"

st.markdown(f"""
<style>
    .stApp {{
        background: {theme_bg};
        transition: background 0.8s ease;
    }}
    div[data-testid="stMetric"] {{
        background-color: {card_bg};
        border-radius: 14px;
        padding: 15px 20px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.18);
        border: 1px solid rgba(255,255,255,0.4);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }}
    div[data-testid="stMetric"]:hover {{
        transform: translateY(-6px) scale(1.02);
        box-shadow: 0 12px 25px rgba(0,0,0,0.28);
    }}
    h1, h2, h3, .stCaption {{
        color: {text_color} !important;
    }}
</style>
""", unsafe_allow_html=True)

hero_bg_color = "#07192c" if particle_type == "snow" else ("#162c38" if particle_type == "rain" else "#e65c00")
weather_emoji = "⛄" if particle_type == "snow" else ("⛈️" if particle_type == "rain" else "🌞")

interactive_banner_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
  body {{
    margin: 0;
    padding: 0;
    overflow: hidden;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }}
  .header-bar {{
    background: #07192c;
    padding: 10px 25px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-radius: 12px 12px 0 0;
    border-bottom: 1px solid rgba(56, 189, 248, 0.25);
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 15px;
  }}
  .brand-loc {{
    font-size: 12px;
    color: #94a3b8;
  }}
  .status-pill {{
    background: #10b981;
    color: white;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
  }}
  .hero-box {{
    position: relative;
    height: 185px;
    background: {hero_bg_color};
    border-radius: 0 0 14px 14px;
    overflow: hidden;
    display: flex;
    align-items: center;
    padding: 0 40px;
    color: white;
    box-shadow: 0 10px 25px rgba(0,0,0,0.25);
  }}
  canvas {{
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
  }}
  .hero-content {{
    position: relative;
    z-index: 2;
    max-width: 68%;
    transition: transform 0.1s ease-out;
  }}
  .hero-title {{
    font-size: 28px;
    font-style: italic;
    font-weight: 700;
    margin: 0 0 8px 0;
    text-shadow: 0 2px 10px rgba(0,0,0,0.3);
  }}
  .hero-sub {{
    font-size: 14px;
    opacity: 0.92;
    margin: 0;
  }}
  .weather-art {{
    position: absolute;
    right: 40px;
    font-size: 82px;
    z-index: 2;
    transition: transform 0.15s ease-out;
    user-select: none;
  }}
</style>
</head>
<body>
<div class="header-bar">
  <div class="brand">
    {logo_html}
    <div class="brand-loc">📍 Jagdalpur, Bastar Division • Live Weather: {live_temp}°C | Wind: {live_wind} km/h</div>
  </div>
  <div class="status-pill">● BASTAR LIVE ACTIVE</div>
</div>
<div class="hero-box" id="heroBox">
  <canvas id="weatherCanvas"></canvas>
  <div class="hero-content" id="heroText">
    <div class="hero-title">{banner_title}</div>
    <p class="hero-sub">{banner_sub}</p>
  </div>
  <div class="weather-art" id="weatherArt">{weather_emoji}</div>
</div>
<script>
  const canvas = document.getElementById('weatherCanvas');
  const ctx = canvas.getContext('2d');
  const heroBox = document.getElementById('heroBox');
  const heroText = document.getElementById('heroText');
  const weatherArt = document.getElementById('weatherArt');
  const mode = "{particle_type}";
  let width = canvas.width = window.innerWidth;
  let height = canvas.height = 185;
  let mouseX = width / 2;
  let mouseY = height / 2;

  heroBox.addEventListener('mousemove', (e) => {{
    const rect = heroBox.getBoundingClientRect();
    mouseX = e.clientX - rect.left;
    mouseY = e.clientY - rect.top;
    const moveX = (mouseX - width / 2) * 0.03;
    const moveY = (mouseY - height / 2) * 0.05;
    heroText.style.transform = `translate(${{moveX}}px, ${{moveY}}px)`;
    weatherArt.style.transform = `translate(${{-moveX * 1.8}}px, ${{-moveY * 1.8}}px) scale(1.08)`;
  }});

  heroBox.addEventListener('mouseleave', () => {{
    heroText.style.transform = 'translate(0px, 0px)';
    weatherArt.style.transform = 'translate(0px, 0px) scale(1)';
  }});

  const particles = [];
  const count = mode === 'rain' ? 140 : (mode === 'snow' ? 90 : 45);
  for (let i = 0; i < count; i++) {{
    particles.push({{
      x: Math.random() * width,
      y: Math.random() * height,
      r: mode === 'snow' ? Math.random() * 3.5 + 1.5 : (mode === 'sun' ? Math.random() * 5 + 2 : 1.5),
      speedY: mode === 'rain' ? Math.random() * 7 + 6 : (mode === 'snow' ? Math.random() * 1.5 + 0.6 : Math.random() * 0.6 - 0.3),
      speedX: Math.random() * 1 - 0.5
    }});
  }}

  function animate() {{
    ctx.clearRect(0, 0, width, height);
    const wind = (mouseX - width / 2) * 0.008;
    for (let p of particles) {{
      ctx.beginPath();
      if (mode === 'snow') {{
        ctx.fillStyle = 'rgba(255, 255, 255, 0.85)';
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }} else if (mode === 'rain') {{
        ctx.strokeStyle = 'rgba(174, 214, 241, 0.75)';
        ctx.lineWidth = 1.4;
        ctx.moveTo(p.x, p.y);
        ctx.lineTo(p.x + wind * 2, p.y + 12);
        ctx.stroke();
      }} else {{
        ctx.fillStyle = 'rgba(255, 243, 176, 0.65)';
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }}
      p.y += p.speedY;
      p.x += p.speedX + wind;
      if (p.y > height) {{ p.y = -10; p.x = Math.random() * width; }}
      if (p.y < -10) {{ p.y = height; }}
      if (p.x > width) {{ p.x = 0; }}
      if (p.x < 0) {{ p.x = width; }}
    }}
    requestAnimationFrame(animate);
  }}
  animate();
</script>
</body>
</html>
"""

components.html(interactive_banner_html, height=265)

now = datetime.now()
start_of_day = datetime(now.year, now.month, now.day)
start_of_year = datetime(now.year, 1, 1)

if "बस्तर लाइव मीटर" in menu:
    placeholder = st.empty()
    while True:
        now = datetime.now()
        sec_today = (now - start_of_day).total_seconds()
        sec_year = (now - start_of_year).total_seconds()

