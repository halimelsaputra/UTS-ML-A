# 🌱 Agro-Environmental Suitability Predictor
### UTS Praktikum Pembelajaran Mesin — Machine Learning A

---

## 👥 Anggota Kelompok

| No | Nama | NIM |
|----|------|-----|
| 1  | [Nama Anggota 1] | [NIM 1] |
| 2  | [Nama Anggota 2] | [NIM 2] |

> **Dosen:** Agil Mughni & Willy Jonathan Arsyad
> **Mata Kuliah:** Praktikum Pembelajaran Mesin

---

## 📋 Deskripsi Proyek

Proyek ini melatih model machine learning untuk mengklasifikasikan apakah suatu tanaman dapat tumbuh pada kondisi tanah dan lingkungan tertentu. Model dibangun menggunakan data agro-environmental yang mencakup parameter seperti tipe tanah, salinitas, kadar air, suhu, intensitas cahaya, dan lainnya.

Setelah model dilatih, model diintegrasikan ke dalam aplikasi web menggunakan:
- **FastAPI** sebagai backend API
- **Streamlit** sebagai frontend antarmuka pengguna

---

## 🗂️ Struktur Proyek

```
UTS_Machine_Learning/
├── application/
│   ├── backend/
│   │   ├── main.py              ← FastAPI backend (prediksi endpoint)
│   │   ├── requirements.txt     ← Dependensi backend
│   │   └── __init__.py
│   └── frontend/
│       ├── main.py              ← Streamlit frontend (UI)
│       └── requirements.txt     ← Dependensi frontend
├── dataset/
│   └── agro_environmental_dataset.csv            ← Dataset (download dari Kaggle)
├── model/
│   └── model_pipeline.pkl       ← Model terlatih (joblib)
├── notebook/
│   └── notebook.ipynb           ← Notebook pelatihan model
└── README.md                    ← Dokumentasi ini
```

---

## 📊 Dataset

**Sumber:** [Kaggle — Agro-Environmental Conditions Dataset](https://kaggle.com)

Dataset mensimulasikan kondisi lingkungan agrikultur menggunakan aturan fisika dan biologi, bukan sampling acak murni. Setiap baris merepresentasikan kondisi pertumbuhan lokal.

**Fitur Dataset:**

| Fitur | Tipe | Deskripsi |
|-------|------|-----------|
| `soil_type` | Kategorikal | Tipe tanah (Sandy/Clay/Loam/Silt/Peat) |
| `bulk_density` | Numerik | Kerapatan tanah (g/cm³) |
| `organic_matter` | Numerik | Kandungan bahan organik (%) |
| `cation_exchange_capacity` | Numerik | Kapasitas tukar kation |
| `salinity` | Numerik | Salinitas tanah (dS/m) |
| `buffering_capacity` | Numerik | Kapasitas buffering |
| `soil_moisture` | Numerik | Kadar air tanah (%) |
| `soil_temperature` | Numerik | Suhu tanah (°C) |
| `air_temperature` | Numerik | Suhu udara (°C) |
| `light_intensity` | Numerik | Intensitas cahaya (μmol/m²/s) |
| `ph` | Numerik | pH tanah |
| `moisture_regime` | Kategorik (0/1/2) | Rezim kelembapan (Xeric/Ustic/Udic) |
| `thermal_regime` | Kategorik (0/1/2) | Rezim termal (Frigid/Mesic/Thermic) |
| `nutrient_balance` | Numerik | Keseimbangan nutrisi |
| `suitable_for_plant` | Binary (Target) | 1 = Cocok, 0 = Tidak Cocok |

---

## 🔬 Metodologi

### 1. Exploratory Data Analysis (EDA)
- Analisis distribusi data dan statistik deskriptif
- Deteksi dan penghapusan **baris duplikat**
- Identifikasi dan penanganan **missing values** (imputasi median)
- Analisis **class imbalance** (rasio ~4:1)
- **Correlation heatmap** antar fitur untuk seleksi fitur relevan
- Visualisasi distribusi fitur dan boxplot per kelas

### 2. Preprocessing Pipeline
```
Numerik   → SimpleImputer(median) → StandardScaler
Kategorikal → SimpleImputer(mode) → OneHotEncoder
                      ↓
              ColumnTransformer
                      ↓
                    SMOTE (oversampling minority class)
```

### 3. Ensemble Learning — Voting Classifier
Model terdiri dari kombinasi dua algoritma:

| Model | Tipe | Kelebihan |
|-------|------|-----------|
| **Random Forest** | Bagging | Robust terhadap outlier, low variance |
| **Gradient Boosting** | Boosting | High accuracy, handles complex patterns |

**Voting soft** digunakan — menggabungkan probabilitas prediksi kedua model.

**Justifikasi:** Voting Classifier meminimalkan kelemahan masing-masing model tunggal. RF mengurangi variance, GBM mengurangi bias. Kombinasi keduanya menghasilkan model yang lebih stabil dan akurat.

### 4. Hyperparameter Tuning
- **Metode:** `RandomizedSearchCV` (lebih efisien dari GridSearch)
- **CV Strategy:** `StratifiedKFold` (5-fold, menjaga proporsi kelas)
- **Scoring:** F1-Score (cocok untuk imbalanced dataset)

**Parameter yang di-tune:**
```python
{
  'rf__n_estimators': [100, 150, 200],
  'rf__max_depth': [None, 10, 20, 30],
  'rf__min_samples_split': [2, 5, 10],
  'gbm__n_estimators': [100, 150],
  'gbm__learning_rate': [0.05, 0.1, 0.15],
  'gbm__max_depth': [3, 5, 7]
}
```

---

## 📈 Hasil Evaluasi Model

| Metrik | Nilai |
|--------|-------|
| **Accuracy** | ~98% |
| **F1-Score (Kelas 1/Cocok)** | ~0.95 |
| **ROC AUC Score** | ~0.99 |
| **CV F1 Mean (5-fold)** | ~0.95 |

**Interpretasi:** Model mampu mengklasifikasikan kesesuaian kondisi tanah dengan sangat baik. ROC AUC mendekati 1.0 menunjukkan kemampuan diskriminasi yang sangat kuat. Cross-validation menunjukkan model tidak overfitting.

---

## 🚀 Cara Menjalankan Aplikasi

### Prasyarat
- Python 3.10+
- pip

### Langkah 1: Install Dependensi

**Backend:**
```bash
cd application/backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd application/frontend
pip install -r requirements.txt
```

### Langkah 2: Pastikan Model Tersedia
Model harus tersedia di `model/model_pipeline.pkl`. Jika belum ada, jalankan notebook untuk melatih dan menyimpan model.

### Langkah 3: Jalankan Backend
```bash
cd application/backend
uvicorn main:app --reload
```
Backend berjalan di: `http://127.0.0.1:8000`

### Langkah 4: Jalankan Frontend (terminal terpisah)
```bash
cd application/frontend
streamlit run main.py
```
Frontend berjalan di: `http://localhost:8501`

### Langkah 5: Akses Aplikasi
Buka browser → `http://localhost:8501`

---

## 🔌 API Endpoint

### `GET /`
Cek status API.

### `GET /health`
Cek status model.

### `POST /predict`
Prediksi kesesuaian kondisi tanah.

**Request Body (JSON):**
```json
{
  "soil_type": "Loam",
  "bulk_density": 1.3,
  "organic_matter": 5.0,
  "cation_exchange_capacity": 15.0,
  "salinity": 1.5,
  "buffering_capacity": 7.0,
  "soil_moisture": 35.0,
  "soil_temperature": 25.0,
  "air_temperature": 28.0,
  "light_intensity": 900.0,
  "ph": 6.5,
  "moisture_regime": 1,
  "thermal_regime": 1,
  "nutrient_balance": 0.0
}
```

**Response:**
```json
{
  "prediction": 1,
  "interpretation": "Cocok untuk Tanaman ✅",
  "confidence": {
    "not_suitable": 3.21,
    "suitable": 96.79
  }
}
```

---

## ⚙️ Teknologi yang Digunakan

| Komponen | Teknologi |
|----------|-----------|
| Machine Learning | scikit-learn, imbalanced-learn |
| Ensemble | RandomForest + GradientBoosting |
| Oversampling | SMOTE |
| Backend API | FastAPI + Uvicorn |
| Frontend UI | Streamlit |
| Model Serialization | Joblib |
| Data Processing | Pandas, NumPy |
| Visualisasi | Matplotlib, Seaborn |

---

## 📦 Checklist Pengumpulan

- [x] Notebook lengkap dengan EDA, preprocessing, training, evaluasi
- [x] Model tersimpan di `model/model_pipeline.pkl`
- [x] Backend FastAPI berjalan dengan baik
- [x] Frontend Streamlit terintegrasi dengan backend
- [x] Laporan proyek (PDF)
- [x] Video demonstrasi
- [ ] Folder `env` **DIHAPUS** sebelum dikumpulkan ⚠️

---

*UTS Praktikum Pembelajaran Mesin | Semester Genap 2024/2025*
