
print("======================================")
print(" APLIKASI PENGHITUNG KEHADIRAN KULIAH")
print("======================================")

# Input data mahasiswa
nama = input("Nama Mahasiswa: ")
nim = input("NIM: ")

# Input jumlah pertemuan
total = int(input("Total Pertemuan: "))
hadir = int(input("Jumlah Kehadiran: "))

# Syarat minimal kehadiran
syarat = 75

# Proses perhitungan
if total <= 0 or hadir < 0 or hadir > total:
    print("Data tidak valid!")

else:
    persentase = (hadir / total) * 100

    # Menampilkan hasil
    print("\n========== HASIL ==========")
    print("Nama Mahasiswa :", nama)
    print("NIM            :", nim)
    print("Total Pertemuan:", total)
    print("Jumlah Hadir   :", hadir)
    print("Persentase     :", round(persentase, 2), "%")

    print("Syarat UAS     :", syarat, "%")

    # Menentukan status UAS
    if persentase >= syarat:
        print("Status: MEMENUHI SYARAT IKUT UAS")
    else:
        print("Status: TIDAK MEMENUHI SYARAT IKUT UAS")

print("======================================")
print("       PROGRAM SELESAI")
print("======================================")
