def hitung_nilai(nama, tugas, uts, uas):
    nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

    if nilai_akhir >= 85:
        grade = "A"
        status = "Lulus"
    elif nilai_akhir >= 70:
        grade = "B"
        status = "Lulus"
    elif nilai_akhir >= 55:
        grade = "C"
        status = "Lulus"
    else:
        grade = "D"
        status = "Tidak Lulus"

    print("\n===== HASIL NILAI MAHASISWA =====")
    print("Nama        :", nama)
    print("Nilai Tugas :", tugas)
    print("Nilai UTS   :", uts)
    print("Nilai UAS   :", uas)
    print("Nilai Akhir :", nilai_akhir)
    print("Grade       :", grade)
    print("Status      :", status)


nama = input("Masukkan nama mahasiswa: ")

tugas = float(input("Masukkan nilai tugas: "))
while tugas < 0 or tugas > 100:
    print("Nilai harus berada di antara 0 sampai 100!")
    tugas = float(input("Masukkan nilai tugas kembali: "))

uts = float(input("Masukkan nilai UTS: "))
while uts < 0 or uts > 100:
    print("Nilai harus berada di antara 0 sampai 100!")
    uts = float(input("Masukkan nilai UTS kembali: "))

uas = float(input("Masukkan nilai UAS: "))
while uas < 0 or uas > 100:
    print("Nilai harus berada di antara 0 sampai 100!")
    uas = float(input("Masukkan nilai UAS kembali: "))

hitung_nilai(nama, tugas, uts, uas)