class Mahasiswa:
    def __init__(self, nim, nama, jurusan):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan

class DatabaseMahasiswa:
    def __init__(self):
        self.data = []

    def tambah_mahasiswa(self, mahasiswa):
        """Menambahkan mahasiswa ke database"""
        self.data.append(mahasiswa)
        return True

    def lihat_semua(self):
        """Mengembalikan list tuple (nim, nama, jurusan)"""
        return [(m.nim, m.nama, m.jurusan) for m in self.data]

    def hapus_mahasiswa(self, nim):
        """Menghapus mahasiswa berdasarkan NIM"""
        for m in self.data:
            if m.nim == nim:
                self.data.remove(m)
                return True
        return False
