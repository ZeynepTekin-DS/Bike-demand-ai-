import streamlit as st
import joblib
import pandas as pd
import numpy as np

# Sayfa Ayarları
st.set_page_config(page_title="Washington DC Bisiklet Tahmin", layout="centered")

# Tasarım
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 20px; background-color: #ff4b4b; color: white; font-weight: bold; }
    div.stMarkdown { text-align: center; }
    </style>
    """, unsafe_allow_html=True)

# Görsel ve Başlık
st.image("https://breadforthecity.org/wp-content/uploads/2023/12/Capital-Bike-Share-1.jpg", use_container_width=True)
st.markdown("# 🚲 Bisiklet Kiralama Tahmin Motoru")
st.write("---")

@st.cache_resource
def load_model():
    return joblib.load('bike_model.pkl')

model = load_model()

# --- GİRİŞ ALANLARI ---
col1, col2 = st.columns(2)

with col1:
    temp = st.number_input("Sıcaklık (°C)", value=20.0)
    atemp = st.number_input("Hissedilen Sıcaklık (°C)", value=22.0)
    humidity = st.slider("Nem (%)", 0, 100, 50)
    windspeed = st.slider("Rüzgar Hızı (km/s)", 0, 60, 12)
    hour = st.selectbox("Saat (0-23)", list(range(24)), index=12)
    day = st.slider("Ayın Günü", 1, 31, 15)

with col2:
    month = st.selectbox("Ay", list(range(1, 13)), index=3)
    year = st.selectbox("Yıl", [2011, 2012], index=1)
    dayofweek = st.selectbox("Haftanın Günü (0:Pzt - 6:Paz)", list(range(7)), index=0)
    weather_val = st.selectbox("Hava Durumu", [1, 2, 3, 4], format_func=lambda x: {1:"Açık", 2:"Bulutlu", 3:"Yağmurlu", 4:"Fırtınalı"}[x])
    is_holiday = st.radio("Resmi Tatil mi?", [1, 0], index=1)
    is_workingday = st.radio("İş Günü mü?", [1, 0], index=0)

# --- TAHMİN HESAPLAMA ---
if st.button("HESAPLA VE TAHMİN ET"):
    # 1. Modelin beklediği yan özellikler
    temp_diff = abs(temp - atemp)
    is_peak = 1 if (7 <= hour <= 9) or (16 <= hour <= 19) else 0
    
    # 2. Mevsim ve Hava Durumu One-Hot (Modelin listesine göre)
    summer = 1 if month in [6, 7, 8] else 0
    fall = 1 if month in [9, 10, 11] else 0
    winter = 1 if month in [12, 1, 2] else 0
    
    cloudy = 1 if weather_val == 2 else 0
    rainy = 1 if weather_val == 3 else 0
    heavy_storm = 1 if weather_val == 4 else 0

    # 3. KRİTİK: Senin attığın listeyle BİREBİR AYNI SIRALAMA
    data = {
        'is_holiday': [is_holiday],
        'is_workingday': [is_workingday],
        'temp': [temp],
        'atemp': [atemp],
        'humidity': [humidity],
        'windspeed': [windspeed],
        'hour': [hour],
        'day': [day],
        'dayofweek': [dayofweek],
        'month': [month],
        'year': [year],
        'temp_diff': [temp_diff],
        'is_peak': [is_peak],
        'summer': [summer],
        'fall': [fall],
        'winter': [winter],
        'cloudy': [cloudy],
        'rainy': [rainy],
        'heavy_storm': [heavy_storm],
        'Weather': [weather_val]
    }
    
    input_df = pd.DataFrame(data)

    try:
        prediction = model.predict(input_df)
        result = max(0, int(prediction[0]))
        st.markdown(f"## 🔍 Tahmin Edilen Kiralama: **{result} Adet**")
        
        if is_peak:
            st.warning("⚡ Şu an pik saatlerdeyiz!")
            
    except Exception as e:
        st.error(f"Hata: {e}")
    
   