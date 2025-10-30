import csv
import webbrowser
from pathlib import Path
# Mengimpor kelas inti
from tracker import Mahasiswa, Rekapkelas 
# Mengimpor semua fungsi utilitas laporan dari modul tracker.report
from tracker.report import save_text, build_markdown_report, build_html_report


# --- Utilitas Pemuatan Data ---

def load_csv(path):
    """Helper untuk memuat file CSV menjadi list of dict."""
    try:
        with open(path, encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Error: File '{path}' tidak ditemukan. Pastikan ada di folder data/.")
        return []

def bootstrap_from_csv(rekap, att_path, grd_path):
    """Memuat data kehadiran dan nilai dari CSV ke objek Rekapkelas."""
    att = load_csv(att_path)
    grd = load_csv(grd_path)
    if not att or not grd:
        return

    # 1. Buat Mahasiswa dan hitung kehadiran
    for row in att:
        nim = row["student_id"]
        nama = row.get("name") 
        if not nama: continue
        
        try:
            m = Mahasiswa(nim, nama)
            rekap.tambah_mahasiswa(m)
        except KeyError:
             # Mahasiswa sudah terdaftar, lewati penambahan
            pass

        # Hitung hadir%
        weeks = [k for k in row.keys() if k.startswith("week")]
        if weeks:
            total = len(weeks)
            hadir = sum(int(row[w]) for w in weeks if row[w].strip())
            persen = round(hadir / total * 100.0, 2)
            rekap.set_hadir(nim, persen)
    
    # 2. Isi nilai
    by_nim = {g["student_id"]: g for g in grd}
    for nim in list(rekap._by_nim.keys()):
        g = by_nim.get(nim)
        if g:
            # Menggunakan header CSV: quiz, assignment, mid, final
            rekap.set_penilaian(
                nim,
                quiz=float(g.get("quiz", 0) or 0),
                tugas=float(g.get("assignment", 0) or 0),
                uts=float(g.get("mid", 0) or 0),
                uas=float(g.get("final", 0) or 0),
            )
    print("✅ OK, data dimuat dan diproses.")

# --- Tampilan CLI ---

def tampilkan_rekap(rows):
    """Menampilkan data rekap ke terminal dalam format tabel sederhana."""
    if not rows:
        print("Data rekap kosong.")
        return
        
    print("\n" + "="*50)
    print("{:<10} | {:<14} | {:>5} | {:>5} | {:>8}".format("NIM", "Nama", "Hadir%", "Akhir", "Predikat"))
    print("="*50)

    for r in rows:
        print("{:<10} | {:<14} | {:>5.1f} | {:>5.2f} | {:>8}".format(
            r['nim'], r['nama'], r['hadir'], r['akhir'], r['predikat']
        ))
    print("="*50)


# --- Fungsi Menu Utama ---

def menu():
    """Menu interaktif utama CLI."""
    r = Rekapkelas()

    while True:
        print("\n=== Student Performance Tracker ===")
        print("1) Muat data dari CSV")
        print("2) Tambah mahasiswa")
        print("3) Ubah presensi")
        print("4) Ubah nilai")
        print("5) Lihat rekap")
        print("6) Simpan laporan Markdown (report.md)")
        print("7) Lihat rekap (Nilai < 70)")
        print("8) Simpan laporan HTML") 
        print("9) Keluar")                          
        
        pilih = input("Pilih: ").strip()

        try:
            if pilih == "1":
                bootstrap_from_csv(r, "data/attendance.csv", "data/grades.csv")
            
            elif pilih == "2":
                nim = input("NIM: ").strip()
                nama = input("Nama: ").strip()
                m = Mahasiswa(nim, nama)
                r.tambah_mahasiswa(m)
                print(f"Mahasiswa {nama} ditambah.")
            
            elif pilih == "3":
                nim = input("NIM: ").strip()
                hadir = float(input("Hadir % (0-100): ").strip())
                r.set_hadir(nim, hadir)
                print("Presensi diset.")

            elif pilih == "4":
                nim = input("NIM: ").strip()
                q = float(input("Quiz (0-100): ").strip())
                t = float(input("Tugas (0-100): ").strip())
                u = float(input("UTS (0-100): ").strip())
                a = float(input("UAS (0-100): ").strip())
                r.set_penilaian(nim, quiz=q, tugas=t, uts=u, uas=a) 
                print("Nilai diset.")

            elif pilih == "5":
                tampilkan_rekap(r.rekap())

            elif pilih == "6":
                # SIMPAN MARKDOWN
                rows = r.rekap()
                md_content = build_markdown_report(rows, judul="Laporan Lengkap Mahasiswa")
                save_text("out/report.md", md_content)
                print("\n✅ Laporan berhasil disimpan ke out/report.md.")
                
            elif pilih == "7": 
                # LIHAT REKAP NILAI RENDAH
                filtered = r.filter_nilai_rendah(batas_skor=70) 
                if filtered:
                    print("\n--- Mahasiswa Nilai Akhir < 70 ---")
                    tampilkan_rekap(filtered)
                else:
                    print("Semua mahasiswa memiliki nilai >= 70.")
            
            elif pilih == "8": 
                if not r._by_nim:
                    print("❌ Data mahasiswa kosong. Muat data terlebih dahulu (Opsi 1).")
                    continue
                
                rows = r.rekap()
                html_content = build_html_report(rows, title="Rekap Nilai Mahasiswa (Berwarna)")
                output_path = "out/report.html"
                save_text(output_path, html_content)
                
                # Tambahan: Membuka browser secara otomatis
                try:
                    full_path = Path(output_path).resolve() 
                    webbrowser.open(f'file://{full_path}')
                    print(f"✅ Laporan HTML berhasil disimpan dan ditampilkan.")
                except Exception as e:
                    print(f"✅ Laporan HTML berhasil disimpan ke: {output_path}")
                    print(f"   ❌ Gagal membuka browser otomatis: {e}")
                
            elif pilih == "9":
                # KELUAR
                print("Terima kasih. Sampai jumpa!")
                break 
                 
            else:
                print("Pilihan tidak dikenal.")

        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    menu()