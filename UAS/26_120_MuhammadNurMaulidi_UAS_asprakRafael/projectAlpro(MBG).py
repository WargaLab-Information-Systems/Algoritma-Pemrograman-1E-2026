      #Sistem Pelaporan Dan penanganan keluhan penerima manfaat program MBG#

#6List dan Tuple
KATEGORI = ("Keracunan", "Makanan basi", "Porsi kurang", "Lainnya")
STATUS = ("Diterima", "Diproses", "Selesai")
PELAPOR = ("Pihak Sekolah", "Penerima MBG")
PRIORITAS = ("DARURAT", "TINGGI", "SEDANG")

laporan = []
sudah_ada = set()

#1Operator aritmatika
def garis(karakter="="):
    print(karakter * 45)


def judul(teks):
    print()
    garis()
    print(teks.center(45))
    garis()


def input_angka(pesan, kecil, besar):
    while True:
        try:
            angka = int(input(pesan))
            if kecil <= angka <= besar:
                return angka
            print(f"Masukkan angka {kecil}-{besar}")
        except ValueError:
            print("Input harus angka")

#3Perulangan
def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("Input tidak boleh kosong")

#2Penyeleksian kondisi
def tentukan_prioritas(kategori, korban):
    if kategori == "Keracunan" or korban >= 50:
        return "DARURAT"
    elif kategori == "Makanan basi" or korban >= 20:
        return "TINGGI"
    else:
        return "SEDANG"


def pilih_role():
    judul("LOGIN")
    print("Masuk sebagai:")
    print("1. Pelapor")
    print("2. Pihak MBG")
    print("0. Keluar")
    garis("-")
    pilihan = input_angka("Pilih role: ", 0, 2)
    if pilihan == 0:
        return None
    if pilihan == 1:
        return "pelapor"
    return "mbg"

#CREATE
#5Function
#7: Dictionary, set, dan try-except
def tambah_laporan():
    judul("TAMBAH LAPORAN")
    print("Laporan dari pihak:")
    for i in range(len(PELAPOR)):
        print(i + 1, PELAPOR[i])
    pelapor = PELAPOR[input_angka("Pilih pihak pelapor: ", 1, len(PELAPOR)) - 1]

    print()
    if pelapor == PELAPOR[0]:
        nama = input_teks("Nama sekolah: ")
    else:
        nama = input_teks("Nama penerima: ")

    print()
    print("Kategori keluhan:")
    for i in range(len(KATEGORI)):
        print(i + 1, KATEGORI[i])
    kategori = KATEGORI[input_angka("Pilih kategori: ", 1, len(KATEGORI)) - 1]

    print()
    korban = input_angka("Jumlah korban: ", 1, 10000)

    print()
    garis("-")
    kunci = (nama.lower(), kategori)#kecil
    if kunci in sudah_ada:
        print("Laporan ganda, tidak disimpan")
        return
    sudah_ada.add(kunci)
    laporan.append({
        "id": max((lap["id"] for lap in laporan), default=0) + 1,
        "pelapor": pelapor,
        "nama": nama,
        "kategori": kategori,
        "korban": korban,
        "prioritas": tentukan_prioritas(kategori, korban),
        "status": STATUS[0],
    })
    print("Laporan tersimpan")

#Read
def tampilkan_laporan():
    judul("DAFTAR LAPORAN")
    if not laporan:
        print("Belum ada laporan")
        return
    for lap in laporan:
        print("ID        : " + str(lap["id"]))
        print("Pelapor   : " + lap["pelapor"])
        print("Nama      : " + lap["nama"])
        print("Kategori  : " + lap["kategori"])
        print("Korban    : " + str(lap["korban"]) + " Orang")
        print("Prioritas : " + lap["prioritas"])
        print("Status    : " + lap["status"])
        garis("-")
    print("Total laporan: " + str(len(laporan)))

#Update
def ubah_status():
    judul("UBAH STATUS")
    if not laporan:
        print("Belum ada laporan")
        return

    id_cari = input_angka("ID laporan: ", 1, 1000000)
    for lap in laporan:
        if lap["id"] == id_cari:
            posisi = STATUS.index(lap["status"])#posisi
            print("Status saat ini: " + lap["status"])

            pilihan = STATUS[posisi + 1:]
            if not pilihan:
                print("Laporan sudah selesai, status tidak bisa diubah lagi")
                return

            print()
            for i in range(len(pilihan)):
                print(i + 1, pilihan[i])
            lap["status"] = pilihan[input_angka("Status baru: ", 1, len(pilihan)) - 1]
            print()
            garis("-")
            print("Status diubah")
            return
    print("ID tidak ditemukan")

#Delete
def hapus_laporan():
    judul("HAPUS LAPORAN")
    if not laporan:
        print("Belum ada laporan")
        return

    id_hapus = input_angka("ID laporan yang dihapus: ", 1, 1000000)
    for lap in laporan:
        if lap["id"] == id_hapus:
            while True:
                yakin = input(f"Hapus laporan {lap['nama']} ({lap['kategori']})? (y/n): ").strip().lower()
                if yakin in ("y", "n"):
                    break
                print("Ketik y atau n")
            if yakin == "y":
                laporan.remove(lap)
                sudah_ada.discard((lap["nama"].lower(), lap["kategori"])) #yg sama alfa kecil atau besar
                print("Laporan dihapus")
            else:
                print("Penghapusan dibatalkan")
            return
    print("ID tidak ditemukan")


def rekap():
    judul("REKAP LAPORAN")
    total = len(laporan)
    if total == 0:
        print("Belum ada laporan")
        return

    selesai = sum(1 for lap in laporan if lap["status"] == "Selesai")#menjumlahkan
    total_korban = sum(lap["korban"] for lap in laporan)
    print(f"Total laporan : {total}")
    print(f"Total korban  : {total_korban} orang")
    print(f"Selesai       : {selesai} ({selesai / total * 100:.1f}%)")

    print()
    garis("-")
    print("Berdasarkan pelapor:")
    for p in PELAPOR:
        jumlah = sum(1 for lap in laporan if lap["pelapor"] == p)
        print(f"  {p:<14}: {jumlah} laporan")

    print()
    print("Berdasarkan status:")
    for s in STATUS:
        jumlah = sum(1 for lap in laporan if lap["status"] == s)
        print(f"  {s:<14}: {jumlah} laporan")

    print()
    print("Berdasarkan prioritas:")
    for p in PRIORITAS:
        jumlah = sum(1 for lap in laporan if lap["prioritas"] == p)
        print(f"  {p:<14}: {jumlah} laporan")

    print()
    garis("-")
    print("Grafik per kategori:")
    for k in KATEGORI:
        jumlah = sum(1 for lap in laporan if lap["kategori"] == k)
        print(f"{k:<14}: {'*' * jumlah} ({jumlah})")

    print()
    garis("-")
    sisa = total - selesai
    if sisa == 0:
        print("Semua laporan sudah selesai")
    else:
        print(f"Laporan belum selesai: {sisa}")
        petugas = input_angka("Jumlah petugas untuk menangani: ", 1, 1000)
        print(f"Tiap petugas menangani {sisa // petugas} laporan, sisa {sisa % petugas}")

#4Pola dan Struktur perulangan
while True:
    role = pilih_role()
    if role is None:
        print("Selesai")
        break

    while True:
        judul("SISTEM KELUHAN MBG")
        if role == "pelapor":
            print("Login sebagai: Pelapor")
            garis("-")
            print("1. Tambah laporan")
        else:
            print("Login sebagai: Pihak MBG")
            garis("-")
            print("2. Lihat laporan")
            print("3. Ubah status")
            print("4. Rekap")
            print("5. Hapus laporan")
        print("0. Logout")
        garis("-")
        menu = input_angka("Pilih menu: ", 0, 5)

        if menu == 0:
            break
        elif menu == 1 and role == "pelapor":
            tambah_laporan()
        elif menu == 2 and role == "mbg":
            tampilkan_laporan()
        elif menu == 3 and role == "mbg":
            ubah_status()
        elif menu == 4 and role == "mbg":
            rekap()
        elif menu == 5 and role == "mbg":
            hapus_laporan()
        else:
            print("Akses ditolak, menu tidak tersedia untuk role ini")