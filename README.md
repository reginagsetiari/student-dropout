# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding
Berdiri sejak tahun 2000, Jaya Jaya Institut merupakan salah satu institusi pendidikan tinggi ternama yang telah mencetak banyak lulusan dengan reputasi yang sangat baik. Di sisi lain, banyak pula mahasiswa yang tidak menyelesaikan pendidikannya alias dropout.

Tingginya tingkat dropout mahasiswa ini merupakan tantangan besar bagi sebuah institusi pendidikan. Deteksi dini mahasiswa yang berpotensi melakukan dropout merupakan fokus utama dalam proyek ini.

### Permasalahan Bisnis
1. Berapa tingkat dropout mahasiswa setelah melewati semester pertama?
2. Faktor apa saja yang paling memengaruhi tingkat dropout mahasiswa setelah melewati semester pertama, khususnya dari aspek akademik dan finansial?
3. Berapa proporsi mahasiswa yang teridentifikasi berisiko tinggi dropout di masa mendatang berdasarkan model prediksi?
4. Bagaimana karakteristik dan profil mahasiswa dengan risiko dropout tinggi di masa mendatang?
5. Bagaimana institusi dapat melakukan deteksi dini (early warning) terhadap mahasiswa berisiko dropout di masa mendatang?

### Cakupan Proyek
Proyek ini mencakup beberapa tahapan utama, yaitu:

1. **Data Understanding**
   - Memahami struktur dataset
   - Menganalisis pola dropout berdasarkan berbagai faktor:
     - Demografi (usia masuk, gender, status pernikahan)
     - Kualifikasi pendaftaran (nilai, jalur masuk, urutan prioritas)
     - Performa akademik (SKS terdaftar, SKS lulus, SKS tanpa penilaian)
     - Finansial (tunggakan, ketepatan pembayaran, beasiswa)
     - Ekonomi global (GDP, inflasi, tingkat pengangguran)
     - Background lain (pekerjaan orang tua)

2. **Data Preparation / Preprocessing**
   - Melakukan seleksi fitur yang akan digunakan dalam modeling 
   - Memisahkan antara data test dan data training
   - Melakukan transformasi data yang diperlukan (standarisasi atau encoding)

3. **Modeling & Evaluation**
   - Menyusun model machine learning untuk memprediksi risiko dropout
   - Melakukan evaluasi terhadap model machine learning
   - Memberikan penyesuaian terhadap model machine learning 
   - Menyajikan insight terkait faktor yang mempengaruhi risiko dropout
   - Menyimpan model machine learning ke dalam format `.pkl`

4. **Dashboard Development**
   - Membuat script Python sederhana (`predict-upload.py`) untuk melakukan prediksi pada data mahasiswa yang masih terdaftar dan mengunggah data ke dalam Metabase
   - Membangun dashboard interaktif menggunakan Metabase
   - Menyajikan insight utama terkait dropout risk detection

5. **Prototype Machine Learning**
   - Membuat script Python sederhana (`preprocessing.py`, `prediction.py`, `app.py`) untuk melakukan prediksi pada data mahasiswa baru
   - Menghasilkan output berupa probabilitas dropout
   - Mengunggah prototype machine learning ke dalam Streamlit Cloud

6. **Insight & Recommendation**
   - Mengidentifikasi faktor utama penyebab dropout
   - Memberikan rekomendasi berbasis data untuk menurunkan tingkat dropout mahasiswa

### Persiapan

Sumber data:
 [Student Performance Dataset](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv)

Setup environment:
1. Clone atau download repository ini.
2. Pastikan Python sudah terinstal.
3. Buat dan aktifkan Virtual Environment:
    ```
    python -m venv venv
    .\venv\Scripts\activate
    ```
4. Instal semua library yang dibutuhkan:
    ```
    pip install -r requirements.txt
    ```

Menjalankan Model & Prediksi:
1. Pastikan file berikut tersedia:
   - model_dropout.pkl
   - features.pkl
   - threshold.pkl
2. Jalankan script prediksi:
    ```
    python predict-upload.py
    ```
   
Menjalankan Dashboard (Metabase):
1. Jalankan Metabase (Docker). Pastikan Anda berada di dalam folder proyek ini, lalu jalankan:
    ```
    # Jika menggunakan CMD:
    docker run -d -p 3001:3000 --name metabase -v "%cd%:/data" -e "MB_DB_FILE=/data/metabase.db" metabase/metabase
    ```
   atau
    ```
    # Jika menggunakan PowerShell/Terminal:
   docker run -d -p 3001:3000 --name metabase -v "$(pwd):/data" -e "MB_DB_FILE=/data/metabase.db" metabase/metabase
    ```

2. Buka browser dan akses:
    ```
    http://localhost:3001
    ```

3. Login Metabase:
    - **Username:** root@mail.com  
    - **Password:** root123

## Business Dashboard
Dashboard ini dirancang sebagai alat analitik interaktif untuk membantu memahami faktor penyebab tingginya tingkat dropout mahasiswa setelah melewati semester 1 perkuliahan dan memonitor mahasiswa yang berisiko dropout di masa mendatang.

Secara umum, dashboard terdiri dari tiga bagian utama:
1. Executive Summary
   Menampilkan total keseluruhan mahasiswa, tingkat dropout, dan persentase mahasiswa berisiko untuk dropout.

2. Dropout Risk (Prediction)
   Berbasis model Machine Learning (Logistic Regression) untuk deteksi dini:
   - Distribusi risiko mahasiswa yang terbagi ke dalam kategori high, moderate, dan low risk berdasarkan threshold yang telah ditentukan.
   - Tersedia pula daftar mahasiswa berisiko dropout untuk penanganan segera.

3. Dropout Analysis (Historical)
   Mengidentifikasi faktor penyebab dropout:
   - Performa akademik seperti jumlah SKS yang berhasil diselesaikan.
   - Ketepatan pembayaran biaya kuliah yang menunjukkan tingkat dropout mahasiswa.
   - Menampilkan pula daftar 6 jurusan dan 6 mode pendaftaran dengan tingkat dropout tertinggi.

## Menjalankan Sistem Machine Learning
Prototype sistem machine learning dapat dijalankan menggunakan Streamlit.

Langkah-langkah:
1. Jalankan aplikasi:
    ```
    streamlit run app.py
    ```

2. Buka browser dan akses:
    ```
    http://localhost:8501
    ```
        
3. Masukkan data mahasiswa pada form yang tersedia untuk mendapatkan prediksi risiko dropout.
4. Prototype juga dapat diakses secara online melalui:
   https://student-dropout-prediction-risk.streamlit.app/


## Conclusion
Berdasarkan hasil analisis dan pemodelan yang dilakukan, ditemukan beberapa temuan:
 - Tingkat dropout mahasiswa setelah semester pertama cukup signifikan dan dipengaruhi oleh beberapa faktor utama seperti akademik dan finansial.
 - Faktor akademik seperti jumlah SKS yang berhasil diselesaikan memiliki pengaruh paling besar terhadap kemungkinan dropout. Selain itu, faktor finansial seperti keterlambatan pembayaran juga menunjukkan korelasi yang kuat terhadap tingginya risiko dropout.
 - Model machine learning yang dibangun mampu mengidentifikasi mahasiswa dengan risiko dropout secara cukup akurat, sehingga dapat digunakan sebagai sistem deteksi dini (early warning system) untuk membantu institusi dalam melakukan intervensi lebih cepat.

### Rekomendasi Action Items
Beberapa rekomendasi action items yang dapat dilakukan institusi guna menyelesaikan permasalahan tingginya tingkat dropout, ialah :

- Mengembangkan sistem early warning berbasis model prediksi untuk mengidentifikasi mahasiswa berisiko sejak semester pertama
- Memberikan program bimbingan akademik tambahan bagi mahasiswa dengan jumlah SKS lulus rendah
- Meningkatkan fleksibilitas dan monitoring pembayaran biaya kuliah untuk mahasiswa dengan riwayat keterlambatan
- Melakukan intervensi khusus pada jurusan atau jalur masuk dengan tingkat dropout tinggi
- Mengintegrasikan dashboard ke dalam proses pengambilan keputusan oleh pihak akademik dan manajemen