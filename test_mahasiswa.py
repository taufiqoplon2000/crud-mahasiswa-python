import pytest
from mahasiswa import Mahasiswa, DatabaseMahasiswa

def test_tambah_mahasiswa():
    db = DatabaseMahasiswa()
    mhs = Mahasiswa("101", "Ani", "SI")
    assert db.tambah_mahasiswa(mhs) == True
    assert len(db.data) == 1

def test_lihat_semua():
    db = DatabaseMahasiswa()
    db.tambah_mahasiswa(Mahasiswa("101", "Ani", "SI"))
    db.tambah_mahasiswa(Mahasiswa("102", "Budi", "TI"))
    hasil = db.lihat_semua()
    assert hasil == [("101", "Ani", "SI"), ("102", "Budi", "TI")]

def test_hapus_mahasiswa():
    db = DatabaseMahasiswa()
    db.tambah_mahasiswa(Mahasiswa("101", "Ani", "SI"))
    assert db.hapus_mahasiswa("101") == True
    assert len(db.data) == 0
    # Hapus NIM yang tidak ada
    assert db.hapus_mahasiswa("999") == False
