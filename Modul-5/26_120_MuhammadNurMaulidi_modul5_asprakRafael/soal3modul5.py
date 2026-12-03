def menghitung_nilai_akhir(nama, nilai_tugas, nilai_uts, nilai_uas):
    nilai_akhir = (nilai_tugas * 0.3) + (nilai_uts * 0.3) + (nilai_uas * 0.4)

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "D":
        status = "Tidak lulus"
    else:
        status = "Lulus"

    print("=" * 35)
    print("        HASIL PERHITUNGAN NILAI")
    print("=" * 35)
    print("Nama Mahasiswa  :", nama)
    print("Nilai Tugas     :", nilai_tugas)
    print("Nilai UTS       :", nilai_uts)
    print("Nilai UAS       :", nilai_uas)
    print("Nilai Akhir     :", nilai_akhir)
    print("Grade           :", grade)
    print("Status          :", status)
    print("=" * 35)

while True:
    nama = input("Masukkan Nama Mahasiswa: ")
    kalau_angka = False
    for huruf in nama:
        if huruf.isdigit():
            kalau_angka = True
    if kalau_angka:
        print("Nama nggak boleh ada angka ya, coba lagi!")
    elif nama == "":
        print("Nama nggak boleh kosong, coba lagi!")
    else:
        break

tugas = float(input("Masukkan Nilai Tugas : "))
while tugas < 0:
    print("Nilainya nggak boleh minus, ulangi!")
    tugas = float(input("Masukkan Nilai Tugas : "))


uts = float(input("Masukkan Nilai UTS : "))
while uts < 0:
    print("Nilainya nggak bisa minus, ulangi!")
    uts = float(input("Masukkan Nilai UTS : "))

uas = float(input("Masukkan nilai UAS : "))
while uas < 0:
    print("Nilainya nggak bisa minus, ulangi!")
    uas = float(input("Masukkan nilai UAS : "))

menghitung_nilai_akhir(nama, tugas, uts, uas)