def hitung_nilai(nama, tugas, uts, uas):
    nilai_akhir = (tugas * 30 / 100) + (uts * 30 / 100) + (uas * 40 / 100)

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "A" or grade == "B" or grade == "C":
        status = "Lulus"
    else:
        status = "Tidak Lulus"

    print("\n=== HASIL NILAI MAHASISWA ===")
    print("Nama Mahasiswa :", nama)
    print("Nilai Tugas    :", tugas)
    print("Nilai UTS      :", uts)
    print("Nilai UAS      :", uas)
    print("Nilai Akhir    :", nilai_akhir)
    print("Grade          :", grade)
    print("Status         :", status)


# Input nama mahasiswa
while True:
    nama = input("Masukkan nama mahasiswa: ")

    ada_angka = False
    for huruf in nama:
        if huruf.isdigit():
            ada_angka = True

    if nama == "" or nama.replace(" ", "") == "":
        print("Nama tidak boleh kosong!")
    elif ada_angka:
        print("Nama tidak boleh menggunakan angka!")
    else:
        break


# Input nilai tugas
tugas = int(input("Masukkan nilai tugas: "))

if tugas < 1 or tugas > 100:
    print("Nilai tugas harus 1 sampai 100!")
else:
    uts = int(input("Masukkan nilai UTS: "))

    if uts < 1 or uts > 100:
        print("Nilai UTS harus 1 sampai 100!")
    else:
        uas = int(input("Masukkan nilai UAS: "))

        if uas < 1 or uas > 100:
            print("Nilai UAS harus 1 sampai 100!")
        else:
            hitung_nilai(nama, tugas, uts, uas)