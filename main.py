from mahasiswa import Mahasiswa, DatabaseMahasiswa

db = DatabaseMahasiswa()

while True:
    print("\n=== Sistem Data Mahasiswa ===")
    print("1. Tambah Mahasiswa")
    print("2. Lihat Data Mahasiswa")
    print("3. Hapus Mahasiswa")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nim = input("Masukkan NIM: ")
        nama = input("Masukkan Nama: ")
        jurusan = input("Masukkan Jurusan: ")
        db.tambah_mahasiswa(Mahasiswa(nim, nama, jurusan))
        print("✅ Data berhasil ditambahkan!")
        
    elif pilihan == "2":
        data = db.lihat_semua()
        if not data:
            print("❌ Belum ada data mahasiswa.")
        else:
            print("\nDaftar Mahasiswa:")
            print("NIM\tNama\tJurusan")
            for nim, nama, jurusan in data:
                print(f"{nim}\t{nama}\t{jurusan}")
                
    elif pilihan == "3":
        nim = input("Masukkan NIM yang akan dihapus: ")
        if db.hapus_mahasiswa(nim):
            print("🗑️ Data dihapus!")
        else:
            print("❌ NIM tidak ditemukan.")
            
    elif pilihan == "4":
        print("Keluar dari program...")
        break
    else:
        print("Pilihan tidak valid!")
