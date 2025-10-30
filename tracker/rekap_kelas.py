from .mahasiswa import Mahasiswa
from .penilaian import Penilaian

class Rekapkelas: # <-- PASTIKAN NAMA KELAS DAN INDENTASI INI BENAR

    def __init__(self):
        # Menyimpan relasi {nim: {'mhs': Mahasiswa_obj, 'nilai': Penilaian_obj}} 
        self._by_nim = {} 

    def tambah_mahasiswa(self, mhs):
        """Menambahkan objek Mahasiswa baru."""
        if mhs.nim in self._by_nim:
            raise KeyError("NIM sudah terdaftar")
        self._by_nim[mhs.nim] = {'mhs': mhs, 'nilai': Penilaian()} 

    def set_hadir(self, nim, persen):
        """Mengatur persentase kehadiran mahasiswa berdasarkan NIM."""
        item = self._by_nim.get(nim)
        if not item:
            raise KeyError("NIM tidak ditemukan")
        item['mhs'].hadir_persen = persen

    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        """Mengatur komponen nilai mahasiswa berdasarkan NIM."""
        item = self._by_nim.get(nim)
        if not item:
            raise KeyError("NIM tidak ditemukan")
        
        p = item['nilai']
        if quiz is not None: p.quiz = quiz
        if tugas is not None: p.tugas = tugas
        if uts is not None: p.uts = uts
        if uas is not None: p.uas = uas 

    def predikat(self, skor):
        """Menentukan predikat huruf (A-E) berdasarkan skor nilai akhir."""
        if skor >= 85: return "A"
        if skor >= 75: return "B"
        if skor >= 65: return "C"
        if skor >= 50: return "D"
        return "E" 
    
    def rekap(self):
        """
        Membuat list of dict yang berisi rekap lengkap.
        """
        rows = []
        for nim, d in self._by_nim.items():
            m = d['mhs']
            p = d['nilai']
            akhir = p.nilai_akhir()
            rows.append({
                'nim': nim,
                'nama': m.nama,
                'hadir': m.hadir_persen,
                'akhir': akhir,
                'predikat': self.predikat(akhir),
            })
        return rows
    
    def filter_nilai_rendah(self, batas_skor=70):
        """
        Membuat list of dict untuk mahasiswa dengan nilai akhir di bawah batas_skor.
        """
        rows = []
        for nim, d in self._by_nim.items():
            m = d['mhs']
            p = d['nilai']
            
            akhir = p.nilai_akhir()
            
            if akhir < batas_skor:
                rows.append({
                    'nim': nim,
                    'nama': m.nama,
                    'hadir': m.hadir_persen,
                    'akhir': akhir,
                    'predikat': self.predikat(akhir),
                })
        
        return rows