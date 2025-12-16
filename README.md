# Aplikasi Web Model Robertson (Stiff ODE)

Aplikasi ini merupakan demonstrasi numerik untuk **model reaksi kimia Robertson**, contoh klasik dari persamaan diferensial kaku (*stiff ODE*).  
Aplikasi web dibuat menggunakan **Streamlit** dan memanfaatkan `scipy.integrate.solve_ivp` untuk menyelesaikan ODE.

## Struktur Berkas

- `model.ipynb`  
  Notebook asli berisi implementasi model Robertson, metode Euler eksplisit, dan pemanggilan `solve_ivp` dengan metode RK45 dan Radau.
- `app.py`  
  Aplikasi web Streamlit untuk menjalankan simulasi dan menampilkan grafik solusi.
- `requirements.txt`  
  Daftar dependensi Python yang dibutuhkan.

## Cara Menjalankan

1. **Buat dan aktifkan environment (opsional tapi disarankan)**  
   Contoh dengan `venv`:
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```

2. **Install dependensi**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi Streamlit**
   ```bash
   streamlit run app.py
   ```

4. Buka alamat yang muncul di terminal (biasanya `http://localhost:8501`) di browser Anda.

## Fitur Aplikasi

- Mengatur **waktu akhir** simulasi.
- Mengatur **kondisi awal** \\( y_1(0), y_2(0), y_3(0) \\).
- Memilih **metode numerik**:
  - Euler Eksplisit (hanya untuk ilustrasi; sering tidak stabil untuk masalah kaku),
  - RK45 (`solve_ivp`),
  - Radau (`solve_ivp`, solver khusus untuk stiff).
- Menampilkan:
  - Grafik solusi \\( y_1(t), y_2(t), y_3(t) \\),
  - Informasi numerik seperti **status solver**, **jumlah evaluasi fungsi**, dan **waktu komputasi**.


