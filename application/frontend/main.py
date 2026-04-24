import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="🌱 Agro-Environmental Predictor",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS dengan styling yang lebih baik
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1a472a, #2d8653);
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        text-align: center;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .main-header h1 {
        margin: 0;
        font-size: 2.5em;
    }
    .main-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1em;
        opacity: 0.95;
    }
    .result-success {
        background: linear-gradient(135deg, #d4edda, #a8d5b5);
        border: 2px solid #28a745;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(40, 167, 69, 0.2);
    }
    .result-fail {
        background: linear-gradient(135deg, #f8d7da, #f5c6cb);
        border: 2px solid #dc3545;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(220, 53, 69, 0.2);
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 1.05em;
        font-weight: 600;
    }
    .info-box {
        background-color: #f0f8ff;
        border-left: 4px solid #2d8653;
        padding: 1rem;
        border-radius: 5px;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🌱 Agro-Environmental Suitability Predictor</h1>
    <p>Prediksi kesesuaian kondisi tanah dan lingkungan untuk pertumbuhan tanaman</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Info Penting
with st.sidebar:
    st.markdown("### 📋 Panduan Penggunaan")
    st.markdown("""
    1. **Isi formulir** dengan kondisi tanah dan lingkungan Anda
    2. **Klik tombol Prediksi** untuk mendapatkan hasil
    3. **Lihat hasil** dengan tingkat keyakinan model
    
    ---
    
    ### 🎯 Nilai Optimal
    """)
    
    with st.expander("🪨 Properti Tanah Ideal"):
        st.markdown("""
        - **Soil pH:** 5.5 – 7.5
        - **Organic Matter:** > 2%
        - **Bulk Density:** < 1.7 g/cm³
        - **Salinity:** < 4 dS/m
        - **Soil Moisture:** 20% – 60%
        """)
    
    with st.expander("🌤️ Kondisi Lingkungan Ideal"):
        st.markdown("""
        - **Soil Temp:** 15°C – 30°C
        - **Air Temp:** 20°C – 35°C
        - **Light Intensity:** 500 – 1500 μmol/m²/s
        - **Moisture Regime:** Optimal
        - **Thermal Regime:** Optimal
        """)
    
    with st.expander("🌿 Tipe Tanah"):
        st.markdown("""
        - **Loamy** ⭐ – Terbaik, balanced
        - **Silty** ⭐ – Cocok, mudah padat
        - **Clayey** – Subur, drainase buruk
        - **Sandy** – Drainase baik, miskin nutrisi
        - **Peaty** – Asam, kaya organik
        """)

# Main Form Area
st.markdown("### 📝 Formulir Input Data Tanah & Lingkungan")

with st.form("prediction_form"):
    # Tabs untuk mengorganisir input
    tab1, tab2, tab3 = st.tabs(["🪨 Properti Tanah", "🌤️ Kondisi Lingkungan", "📊 Kategori Tanaman"])
    
    # TAB 1: PROPERTI TANAH
    with tab1:
        st.markdown("**Masukkan parameter fisik dan kimia tanah:**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            soil_type = st.selectbox(
                "Tipe Tanah", 
                ["Clayey", "Alluvial", "Chalky", "Silty", "Loamy", "Sandy", "Laterite", "Peaty", "Saline"],
                help="Pilih tipe tanah utama di lokasi Anda"
            )
            
            bulk_density = st.number_input(
                "Bulk Density (g/cm³)",
                min_value=0.5, max_value=2.5, value=1.3, step=0.01,
                help="Kerapatan tanah (ideal < 1.7)"
            )
            
            organic_matter_pct = st.number_input(
                "Organic Matter (%)",
                min_value=0.0, max_value=20.0, value=5.0, step=0.1,
                help="Kandungan bahan organik (ideal > 2%)"
            )
        
        with col2:
            cec = st.number_input(
                "Cation Exchange Capacity",
                min_value=0.0, max_value=60.0, value=15.0, step=0.5,
                help="Kapasitas tukar kation"
            )
            
            salinity_ec = st.number_input(
                "Salinity (dS/m)",
                min_value=0.0, max_value=20.0, value=1.5, step=0.1,
                help="Tingkat salinitas (ideal < 4)"
            )
            
            buffering = st.number_input(
                "Buffering Capacity",
                min_value=0.0, max_value=30.0, value=7.0, step=0.5,
                help="Kapasitas penyangga pH"
            )
        
        soil_ph = st.slider(
            "Soil pH",
            min_value=3.0, max_value=10.0, value=6.5, step=0.1,
            help="pH tanah (ideal 5.5-7.5)"
        )
    
    # TAB 2: KONDISI LINGKUNGAN
    with tab2:
        st.markdown("**Masukkan kondisi cuaca dan lingkungan:**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            soil_moisture_pct = st.slider(
                "Soil Moisture (%)",
                min_value=0.0, max_value=100.0, value=35.0, step=1.0,
                help="Kadar air tanah (ideal 20-60%)"
            )
            
            soil_temp_c = st.number_input(
                "Soil Temperature (°C)",
                min_value=0.0, max_value=60.0, value=25.0, step=0.5,
                help="Suhu tanah (ideal 15-30°C)"
            )
        
        with col2:
            air_temp_c = st.number_input(
                "Air Temperature (°C)",
                min_value=0.0, max_value=60.0, value=28.0, step=0.5,
                help="Suhu udara (ideal 20-35°C)"
            )
            
            light_intensity_par = st.number_input(
                "Light Intensity (μmol/m²/s)",
                min_value=0.0, max_value=2500.0, value=900.0, step=50.0,
                help="Intensitas cahaya (ideal 500-1500)"
            )
        
        # Regime selections
        col1, col2, col3 = st.columns(3)
        
        with col1:
            moisture_regime = st.selectbox(
                "Moisture Regime",
                ["dry", "optimal", "waterlogged"],
                help="Rezim kelembapan tanah"
            )
        
        with col2:
            thermal_regime = st.selectbox(
                "Thermal Regime",
                ["optimal", "heat_stress", "cold"],
                help="Rezim temperatur"
            )
        
        with col3:
            nutrient_balance = st.selectbox(
                "Nutrient Balance",
                ["excessive", "optimal", "deficient"],
                help="Keseimbangan nutrisi"
            )
    
    # TAB 3: KATEGORI TANAMAN
    with tab3:
        st.markdown("**Pilih kategori tanaman yang ingin ditanam:**")
        
        plant_category = st.selectbox(
            "Kategori Tanaman",
            ["vegetable", "cereal", "legume"],
            format_func=lambda x: {
                "vegetable": "🥬 Sayuran",
                "cereal": "🌾 Sereal/Padi",
                "legume": "🫘 Kacang-kacangan"
            }[x],
            help="Pilih jenis tanaman yang akan ditanam"
        )
        
        st.info("""
        **Deskripsi Kategori:**
        - **Sayuran**: Tomat, wortel, kubis, dll.
        - **Sereal**: Padi, gandum, jagung, dll.
        - **Kacang-kacangan**: Kedelai, kacang tanah, dll.
        """)
    
    # Submit Button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        submit = st.form_submit_button("🔍 Prediksi Kesesuaian", use_container_width=True)

# === Handle Prediction ===
if submit:
    payload = {
        "soil_type": soil_type,
        "bulk_density": bulk_density,
        "organic_matter_pct": organic_matter_pct,
        "cation_exchange_capacity": cec,
        "salinity_ec": salinity_ec,
        "buffering_capacity": buffering,
        "soil_moisture_pct": soil_moisture_pct,
        "moisture_limit_dry": 20,
        "moisture_limit_wet": 80,
        "moisture_regime": moisture_regime,
        "soil_temp_c": soil_temp_c,
        "air_temp_c": air_temp_c,
        "thermal_regime": thermal_regime,
        "light_intensity_par": light_intensity_par,
        "soil_ph": soil_ph,
        "ph_stress_flag": 0,
        "nitrogen_ppm": 50.0,
        "phosphorus_ppm": 30.0,
        "potassium_ppm": 200.0,
        "nutrient_balance": nutrient_balance,
        "plant_category": plant_category,
        "suitability_score": 0.5,
        "stress_level": 1
    }

    try:
        with st.spinner("⏳ Memproses prediksi... Mohon tunggu sebentar"):
            response = requests.post(API_URL, json=payload, timeout=10)

        if response.status_code == 200:
            result = response.json()

            if "error" in result:
                st.error(f"❌ Error: {result['error']}")
            else:
                st.markdown("---")
                st.markdown("### 📊 Hasil Prediksi")

                pred = result["prediction"]
                interp = result["interpretation"]
                conf = result.get("confidence", {})

                if pred == 1:
                    st.markdown(f"""
                    <div class="result-success">
                        <h2 style="color: #1a472a;">✅ {interp}</h2>
                        <p style="color: #155724; font-size: 1.1em; margin-top: 1rem;">
                            Kondisi tanah dan lingkungan <strong>SESUAI</strong> untuk pertumbuhan tanaman di kategori {plant_category.upper()}.
                        </p>
                        <p style="color: #155724; font-size: 0.95em;">
                            Lanjutkan dengan persiapan lahan dan penanaman.
                        </p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="result-fail">
                        <h2 style="color: #721c24;">❌ {interp}</h2>
                        <p style="color: #721c24; font-size: 1.1em; margin-top: 1rem;">
                            Kondisi tanah dan lingkungan <strong>TIDAK SESUAI</strong> untuk pertumbuhan tanaman di kategori {plant_category.upper()}.
                        </p>
                        <p style="color: #721c24; font-size: 0.95em;">
                            Pertimbangkan untuk menyesuaikan kondisi atau memilih tanaman lain.
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

                if conf:
                    st.markdown("#### 📈 Tingkat Keyakinan Model")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("🔴 Tidak Cocok", f"{conf.get('not_suitable', 0):.1f}%", delta=None)
                    with col_b:
                        st.metric("🟢 Cocok", f"{conf.get('suitable', 0):.1f}%", delta=None)

                    # Progress bar
                    suitable_pct = int(conf.get('suitable', 0))
                    st.progress(suitable_pct / 100.0, text=f"Confidence: {suitable_pct}%")

        else:
            st.error(f"❌ Gagal menghubungi backend. Status: {response.status_code}")

    except requests.exceptions.ConnectionError:
        st.error("""
        ❌ **Tidak dapat terhubung ke backend!**
        
        Pastikan server FastAPI sudah berjalan dengan perintah:
        """)
        st.code("cd application/backend && uvicorn main:app --reload", language="bash")
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
