class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self._hadir_persen = 0.0 

    @property
    def hadir_persen(self):
        """Mengembalikan persentase kehadiran."""
        return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, v):
        """Memvalidasi dan mengatur persentase kehadiran (0-100)."""
        if not (0 <= v <= 100):
            raise ValueError("hadir_persen harus 0..100")
        self._hadir_persen = float(v)

    def info(self):
        """Menampilkan profil singkat mahasiswa."""
        return f"[{self.nim}] {self.nama} | Hadir: {self.hadir_persen:.2f}%" 

    def __repr__(self):

        return f"<Mahasiswa {self.nim} | Hadir: {self.hadir_persen:.2f}%>"
