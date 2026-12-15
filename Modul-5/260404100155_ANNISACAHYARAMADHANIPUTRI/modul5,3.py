def hitung_nilai_mahasiswa(nama, nilai_tugas, nilai_uts, nilai_uas):
    if nilai_tugas < 0 or nilai_tugas > 100 or nilai_uts < 0 or nilai_uts > 100 or nilai_uas < 0 or nilai_uas > 100:
        print("false (nilai harus berada di rentang 0 - 100)")
        return False

    nilai_akhir = (nilai_tugas * 0.30) + (nilai_uts * 0.30) + (nilai_uas * 0.40)

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade in ["A", "B", "C"]:
        status = "Lulus"
    else:
        status = " Tidak Lulus"

    print("nama mahasiswa:", nama)
    print("nilai akhir", nilai_akhir)
    print("grade", grade)
    print("status", status)
while True:
    nama = input("masukkan nama mahasiswa: ").strip()
    if nama.isnumeric():
        print("nama tidak boleh berupa angka, coba lagi")
    else:
        break
while True:
    try:
        tugas = float(input("masukkan nilai tugas: "))
        uts = float(input("masukkan nilai UTS: "))
        uas = float(input("masukkannilai UAS: "))
        break
    except ValueError:
        print("nilai harus berupa angka, coba lagi!")

hitung_nilai_mahasiswa(nama, tugas, uts, uas)