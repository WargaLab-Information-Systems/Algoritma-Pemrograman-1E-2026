def hitung_nilai(nama, tugas, uts, uas):  # untuk membuat fungsi
    nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40) # lambda untuk menghitung nilai akhir secara langsung

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "D":
        status = "Tidak Lulus"
    else:
        status = "Lulus"

    print("\n===== HASIL NILAI MAHASISWA =====")
    print("Nama Mahasiswa :", nama)
    print("Nilai Tugas    :", tugas)
    print("Nilai UTS      :", uts)
    print("Nilai UAS      :", uas)
    print("Grade          :", grade)
    print("Status         :", status)

nama = input("Masukkan Nama Mahasiswa: ")

while True:
    tugas = float(input("Masukkan Nilai Tugas: "))
    if tugas < 0:
        print("Nilai tidak boleh negatif!")
    elif tugas > 100:
        print("Nilai tidak boleh lebih dari 100!")
    else:
        break

while True:
    uts = float(input("Masukkan Nilai UTS: "))
    if uts < 0:
        print("Nilai tidak boleh negatif!")
    elif uts > 100:
        print("Nilai tidak boleh lebih dari 100!")
    else:
        break

while True:
    uas = float(input("Masukkan Nilai UAS: "))
    if uas < 0:
        print("Nilai tidak boleh negatif!")
    elif uas > 100:
        print("Nilai tidak boleh lebih dari 100!")
    else:
        break

hitung_nilai(nama, tugas, uts, uas)