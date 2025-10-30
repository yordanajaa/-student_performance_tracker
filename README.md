# Proyek 2: Student Performance Tracker

Ini adalah implementasi **Tugas Proyek 2 (Integrasi OOP & Modularisasi)** untuk Mata Kuliah Pemrograman Python (MK44).

## Deskripsi

Aplikasi ini adalah alat bantu berbasis **CLI (Command Line Interface)** untuk melacak kinerja akademik mahasiswa. Aplikasi ini menggabungkan konsep **Object-Oriented Programming (OOP)** dengan struktur paket Python yang modular.

---

## Fitur Utama

* **Manajemen Mahasiswa:** Menambah mahasiswa baru (NIM, Nama).
* **Pencatatan Kehadiran:** Mengatur persentase kehadiran dengan validasi 0-100% menggunakan `@property`.
* **Manajemen Penilaian:** Mencatat nilai Quiz, Tugas, UTS, dan UAS dengan validasi 0-100.
* **Kalkulasi Nilai:** Menghitung nilai akhir secara otomatis berdasarkan bobot:
    * Quiz: **15%**
    * Tugas: **25%**
    * UTS: **25%**
    * UAS: **35%**
* **Laporan Otomatis:** Menghasilkan file laporan `out/report.md` dalam format tabel Markdown.

---

## Struktur Proyek

Proyek ini disusun sebagai paket Python modular sesuai spesifikasi Minggu ke-10:

app.py: Titik masuk utama aplikasi (menampilkan menu CLI).tracker/: Paket Python yang berisi semua logika bisnis (OOP).init.py: Menandai tracker sebagai paket dan mengekspor kelas utama.mahasiswa.py: Berisi kelas Mahasiswa.penilaian.py: Berisi kelas Penilaian.rekap_kelas.py: Berisi kelas RekapKelas (manajer data).report.py: Berisi fungsi build_markdown_report dan save_text.out/: Folder untuk menyimpan hasil laporan report.md.README.md: File dokumentasi ini.requirements.txt: Daftar dependensi proyek (untuk poin bonus).
---

## Cara Menjalankan

### Buka Terminal

Buka Terminal (macOS/Linux) atau Command Prompt/PowerShell (Windows) dan arahkan (`cd`) ke folder `student_performance_tracker/` ini.

### Buat Virtual Environment (Sangat Disarankan)

Ini untuk poin bonus dan praktik terbaik.

```bash
python -m venv venv
Aktifkan Virtual EnvironmentSistem OperasiPerintah AktivasiWindows.\venv\Scripts\activatemacOS/Linuxsource venv/bin/activateInstall DependensiInstall rich yang ada di requirements.txt untuk tampilan CLI yang lebih baik.Bashpip install -r requirements.txt
Jalankan AplikasiSetelah dependensi ter-install, jalankan file app.py.Bashpython app.py
Aplikasi akan menampilkan menu interaktif di terminal Anda.