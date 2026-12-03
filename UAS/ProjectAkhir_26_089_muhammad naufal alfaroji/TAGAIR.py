# ===== TAGAIR: Program Pencatatan Meter dan Tagihan Air PDAM =====

#  KONSTANTA (angka & tuple) 
PASSWORD_ADMIN = "admin123"
BIAYA_ADMIN = 5000
TARIF = ((10, 3000), (20, 4500), (float("inf"), 6000))                 # (batas atas m3, tarif/m3)
TARIF_DENDA = ((7, 5000), (14, 10000), (30, 15000), (float("inf"), 25000))   # (batas hari, denda)
BANK = ("BCA", "BRI", "Mandiri", "BNI")
PECAHAN = (100000, 50000, 20000, 10000, 5000, 2000, 1000, 500, 100)    # untuk kembalian

#  SET 
GOLONGAN_VALID = {"rumah tangga", "sosial", "kantor", "sekolah"}
EWALLET = {"GoPay", "DANA", "OVO", "ShopeePay"}
sudah_ditagih = set()          # berisi tuple (id, periode)

#  DICTIONARY 
METODE_BAYAR = {"1": "Tunai", "2": "Transfer Bank", "3": "GoPay",
                "4": "DANA", "5": "OVO", "6": "ShopeePay"}

pelanggan = {}

#  LIST 
riwayat = []                   # berisi dictionary tagihan

# ==== FUNGSI BANTU ====
def format_rp(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")

def baris(label, nilai):
    print(f"{label:<28}{nilai:>18}")

def input_angka(pesan, minimal=0):
    """Minta angka bulat >= minimal, ulangi sampai benar."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimal:
                raise ValueError
            return nilai
        except ValueError:
            print(f"  Masukkan angka bulat minimal {minimal}.")

def ambil_pelanggan(id_pel):
    """Ambil data pelanggan; jika ID tidak ada, kembalikan None."""
    try:
        return pelanggan[id_pel]
    except KeyError:
        print("ID tidak ditemukan.")
        return None

def periode_valid(periode):
    """Cek format TAHUN-BULAN, contoh 2026-11."""
    try:
        tahun, bulan = periode.split("-")                  # salah format -> ValueError
        return len(tahun) == 4 and len(bulan) == 2 and 1 <= int(bulan) <= 12 and int(tahun) > 0
    except ValueError:                                     # huruf -> ValueError
        return False

def pilih_dari_daftar(daftar, pesan):
    """Minta nomor urut (mulai 1), kembalikan isi daftar pada nomor itu."""
    while True:
        nomor = input_angka(pesan, minimal=1)
        try:
            return daftar[nomor - 1]
        except IndexError:
            print("  Nomor tidak ada dalam daftar.")

def input_golongan(lama=None):
    """Tambah: wajib diisi. Ubah (lama diisi): Enter = golongan tetap."""
    while True:
        teks = f"Golongan [{lama}]: " if lama else "Golongan (rumah tangga/sosial/kantor/sekolah): "
        golongan = input(teks).strip().lower()
        if golongan == "" and lama:
            return lama
        if golongan in GOLONGAN_VALID:
            return golongan
        print("Golongan tidak valid. Pilihan:", ", ".join(sorted(GOLONGAN_VALID)))

# ==== PERHITUNGAN ====
def hitung_tagihan(meter_awal, meter_akhir, golongan):
    if meter_akhir < meter_awal:
        raise ValueError("Meter akhir tidak boleh lebih kecil dari meter awal.")

    pemakaian = meter_akhir - meter_awal
    sisa, batas_lalu, biaya, rincian = pemakaian, 0, 0, []
    for batas, tarif in TARIF:                             # hitung per blok tarif
        if sisa <= 0:
            break
        volume = min(sisa, batas - batas_lalu)
        rincian.append((volume, tarif, volume * tarif))
        biaya += volume * tarif
        sisa -= volume
        batas_lalu = batas

    if golongan == "sosial":
        biaya = biaya // 2                                 # diskon 50%
    elif golongan == "sekolah":
        biaya = biaya * 120 // 100                         # tambah 20%

    return {"pemakaian": pemakaian, "rincian": rincian,
            "biaya_pemakaian": biaya, "total": biaya + BIAYA_ADMIN}

def hitung_denda(hari_telat):
    if hari_telat <= 0:
        return 0
    for batas, denda in TARIF_DENDA:
        if hari_telat <= batas:
            return denda

def rincian_kembalian(kembalian):
    """Pecah kembalian menjadi pecahan uang (operator // dan %)."""
    if kembalian <= 0:
        return
    print("Rincian kembalian:")
    sisa = kembalian
    for pecahan in PECAHAN:
        jumlah = sisa // pecahan                           # berapa lembar/koin
        sisa = sisa % pecahan                              # sisa yang belum dipecah
        if jumlah == 0:
            continue                                       # lewati pecahan tak terpakai
        print(f"  {jumlah} x {format_rp(pecahan)}")
    if sisa > 0:
        print(f"  (sisa receh {format_rp(sisa)})")

# ==== TAMPILAN ====
def cetak_struk(t):
    p = pelanggan[t["id"]]
    lunas = t["status"] == "Lunas"
    print("\n" + "=" * 46)
    print(f"{'STRUK TAGIHAN AIR PDAM':^46}")
    print("=" * 46)
    print(f"ID / Nama   : {t['id']} / {p['nama']}")
    print(f"Golongan    : {p['golongan']}")
    print(f"Periode     : {t['periode']}")
    print(f"Meter       : {t['meter_awal']} -> {t['meter_akhir']} ({t['pemakaian']} m3)")
    print("-" * 46)
    print(f"{'No':<4}{'Volume':>8}{'Tarif':>12}{'Subtotal':>16}")
    for no, (volume, tarif, subtotal) in enumerate(t["rincian"], 1):
        print(f"{no:<4}{str(volume) + ' m3':>8}{tarif:>12}{subtotal:>16}")
    print("-" * 46)
    baris("Biaya pemakaian", format_rp(t["biaya_pemakaian"]))
    baris("Biaya admin", format_rp(BIAYA_ADMIN))
    if lunas:
        baris(f"Denda ({t['hari_telat']} hari telat)", format_rp(t["denda"]))
    print("=" * 46)
    baris("TOTAL BAYAR" if lunas else "TOTAL TAGIHAN", format_rp(t["total"] + t["denda"]))
    if lunas:
        print(f"Metode      : {t['metode']}")
    print(f"Status      : {t['status']}")
    print("=" * 46)


def tabel_tagihan(data, dengan_id):
    """Tabel tagihan; kolom ID hanya untuk Admin."""
    if not data:
        print("Belum ada tagihan.")
        return
    lebar = 66 if dengan_id else 60
    kolom = f"{'ID':<6}" if dengan_id else ""
    print("=" * lebar)
    print(kolom + f"{'Periode':<10}{'m3':>5}{'Total':>16}{'Denda':>10}  Status")
    print("-" * lebar)
    for t in data:
        kolom = f"{t['id']:<6}" if dengan_id else ""
        print(kolom + f"{t['periode']:<10}{t['pemakaian']:>5}{format_rp(t['total']):>16}"
              f"{format_rp(t['denda']):>10}  {t['status']}")
    print("=" * lebar)

# ==== FITUR ADMIN ====
def tambah_pelanggan():
    print("\n--- Tambah Pelanggan ---")

    while True:
        id_pel = input("ID pelanggan: ").strip().upper()

        if len(id_pel) != 4 or not id_pel.startswith("P") or not id_pel[1:].isdigit():
            print("ID tidak valid! Gunakan format P001 dan tidak boleh kosong.")
            continue

        if id_pel in pelanggan:
            print("ID sudah terdaftar.")
            continue

        break

    pelanggan[id_pel] = {
        "nama": input("Nama      : ").strip().title(),
        "alamat": input("Alamat    : ").strip(),
        "golongan": input_golongan(),
        "meter_terakhir": input_angka("Angka meter awal: "),
    }
    print("Pelanggan", id_pel, "berhasil ditambahkan.")

def lihat_pelanggan():                                     # READ
    print("\n--- Data Pelanggan ---")
    if not pelanggan:
        print("Belum ada data.")
        return
    print("=" * 55)
    print(f"{'ID':<6}{'Nama':<15}{'Alamat':<10}{'Golongan':<10}{'Meter':>8}")
    print("-" * 55)
    for id_pel, data in pelanggan.items():
        print(f"{id_pel:<6}{data['nama']:<15}{data['alamat']:<10}{data['golongan']:<10}{data['meter_terakhir']:>8}")
    print("=" * 55)

def ubah_pelanggan():                                      # UPDATE
    print("\n--- Ubah Data Pelanggan ---")
    id_pel = input("ID pelanggan yang diubah: ").strip().upper()
    data = ambil_pelanggan(id_pel)
    if data is None:
        return

    print("Kosongkan input (tekan Enter) jika tidak ingin mengubah.")
    data["nama"] = input(f"Nama [{data['nama']}]: ").strip().title() or data["nama"]
    data["alamat"] = input(f"Alamat [{data['alamat']}]: ").strip() or data["alamat"]
    data["golongan"] = input_golongan(data["golongan"])
    print("Data pelanggan", id_pel, "berhasil diubah.")

def hapus_pelanggan():                                     # DELETE
    print("\n--- Hapus Pelanggan ---")
    id_pel = input("ID pelanggan yang dihapus: ").strip().upper()
    data = ambil_pelanggan(id_pel)
    if data is None:
        return

    if [t for t in riwayat if t["id"] == id_pel and t["status"] == "Belum Bayar"]:
        print("Tidak bisa dihapus: pelanggan masih punya tagihan belum lunas.")
        return

    jml = len([t for t in riwayat if t["id"] == id_pel])
    print(f"Pelanggan : {id_pel} - {data['nama']}")
    print(f"Riwayat tagihan yang ikut terhapus: {jml}")
    if input("Yakin hapus? (y/n): ").strip().lower() != "y":
        print("Penghapusan dibatalkan.")
        return

    del pelanggan[id_pel]
    riwayat[:] = [t for t in riwayat if t["id"] != id_pel]
    sudah_ditagih.difference_update({k for k in sudah_ditagih if k[0] == id_pel})
    print("Pelanggan", id_pel, "berhasil dihapus.")

def catat_meter():                                         # CREATE tagihan
    print("\n--- Catat Meter & Buat Tagihan ---")
    id_pel = input("ID pelanggan: ").strip().upper()
    data = ambil_pelanggan(id_pel)
    if data is None:
        return
    print("Nama       :", data["nama"])
    print("Golongan   :", data["golongan"])
    print("Meter awal :", data["meter_terakhir"])

    periode = input("masukkan periode : ").strip()
    if not periode_valid(periode):
        print("Format periode salah. Gunakan TAHUN-BULAN, contoh 2026-11.")
        return
    if (id_pel, periode) in sudah_ditagih:
        print("Pelanggan ini sudah ditagih untuk periode", periode)
        return

    meter_akhir = input_angka("Meter akhir : ", minimal=data["meter_terakhir"])
    try:
        hasil = hitung_tagihan(data["meter_terakhir"], meter_akhir, data["golongan"])
    except ValueError as e:
        print("Gagal menghitung tagihan:", e)
        return

    tagihan = {"id": id_pel, "periode": periode,
               "meter_awal": data["meter_terakhir"], "meter_akhir": meter_akhir,
               **hasil, "denda": 0, "hari_telat": 0, "metode": "-", "status": "Belum Bayar"}
    riwayat.append(tagihan)
    sudah_ditagih.add((id_pel, periode))
    data["meter_terakhir"] = meter_akhir

    print("Tagihan berhasil dibuat.")
    cetak_struk(tagihan)

def lihat_semua_tagihan():
    print("\n--- Semua Tagihan ---")
    tabel_tagihan(riwayat, True)

def grafik_pemakaian():
    """Grafik batang vertikal pemakaian air (perulangan bersarang)."""
    print("\n--- Grafik Pemakaian Air (m3) ---")
    data = []
    for t in riwayat[-10:]:                                # maksimal 10 tagihan terakhir
        if t["pemakaian"] == 0:
            continue                                       # pemakaian nol tidak digambar
        data.append((t["id"], t["pemakaian"]))
    if not data:
        print("Belum ada data pemakaian.")
        return

    maks = max(pem for _, pem in data)
    skala = max(1, (maks + 9) // 10)                       # 1 baris = 'skala' m3, maks 10 baris
    tinggi = (maks + skala - 1) // skala

    for level in range(tinggi, 0, -1):                     # perulangan luar: baris dari atas
        isi = ""
        for _, pem in data:                                # perulangan dalam: kolom tiap tagihan
            isi += " ### " if (pem + skala - 1) // skala >= level else "     "
        print(f"{level * skala:>4} |{isi}")
    print("     +" + "-" * (5 * len(data)))
    print("      " + "".join(f"{id_pel:^5}" for id_pel, _ in data))
    print(f"(1 baris = {skala} m3)")

def laporan():
    print("\n--- Laporan ---")
    if not riwayat:
        print("Belum ada data tagihan.")
        return

    pendapatan = total_denda = jml_lunas = 0
    per_metode = {}                                        # dictionary: metode -> jumlah transaksi
    penunggak = set()                                      # set: ID unik yang menunggak
    for t in riwayat:
        if t["status"] == "Lunas":
            jml_lunas += 1
            pendapatan += t["total"] + t["denda"]
            total_denda += t["denda"]
            per_metode[t["metode"]] = per_metode.get(t["metode"], 0) + 1
        else:
            penunggak.add(t["id"])

    rata = sum(t["pemakaian"] for t in riwayat) / len(riwayat)       # operator /
    belum_ditagih = set(pelanggan) - {t["id"] for t in riwayat}      # selisih dua set

    print("=" * 46)
    baris("Jumlah tagihan", len(riwayat))
    baris("Sudah lunas", jml_lunas)
    baris("Belum bayar", len(riwayat) - jml_lunas)
    baris("Total pendapatan", format_rp(pendapatan))
    baris("Total denda terkumpul", format_rp(total_denda))
    baris("Rata-rata pemakaian (m3)", f"{rata:.1f}")
    print("-" * 46)
    print("Transaksi per metode bayar:")
    for metode, jumlah in per_metode.items():
        print(f"  {metode:<20}{jumlah:>4}x")
    if not per_metode:
        print("  (belum ada pembayaran)")
    for judul, kumpulan in (("Pelanggan menunggak:", penunggak),
                            ("Pelanggan belum pernah ditagih:", belum_ditagih)):
        print("-" * 46)
        print(judul)
        for id_pel in sorted(kumpulan):
            print(f"  {id_pel} - {pelanggan[id_pel]['nama']}")
        if not kumpulan:
            print("  (tidak ada)")
    print("=" * 46)

# ==== FITUR PELANGGAN ====
def lihat_tagihan_saya(id_pel):
    print("\n--- Tagihan Saya ---")
    tabel_tagihan([t for t in riwayat if t["id"] == id_pel], False)

def pilih_metode():
    print("\nMetode pembayaran:")
    for kode, nama in METODE_BAYAR.items():
        print(f"  {kode}. {nama}")
    while True:
        try:
            return METODE_BAYAR[input("Pilih metode: ").strip()]
        except KeyError:
            print("  Pilihan tidak tersedia.")

def bayar_tagihan(id_pel):
    print("\n--- Bayar Tagihan ---")
    belum = [t for t in riwayat if t["id"] == id_pel and t["status"] == "Belum Bayar"]
    if not belum:
        print("Tidak ada tagihan yang harus dibayar.")
        return
    for no, t in enumerate(belum, 1):
        print(f"{no}. Periode {t['periode']} - {format_rp(t['total'])}")
    t = pilih_dari_daftar(belum, "Pilih nomor tagihan: ")

    hari_telat = input_angka("Terlambat berapa hari dari jatuh tempo? (0 jika tepat waktu): ")
    denda = hitung_denda(hari_telat)
    total_bayar = t["total"] + denda
    print(f"\nTagihan : {format_rp(t['total'])}")
    print(f"Denda   : {format_rp(denda)}")
    print(f"TOTAL   : {format_rp(total_bayar)}")

    metode = pilih_metode()
    detail = metode
    if metode == "Tunai":
        uang = input_angka("Uang diterima: ")
        while uang < total_bayar:
            print(f"  Uang kurang {format_rp(total_bayar - uang)}.")
            uang = input_angka("Uang diterima: ")
        print("Kembalian:", format_rp(uang - total_bayar))
        rincian_kembalian(uang - total_bayar)
    elif metode == "Transfer Bank":
        print("Pilih bank:")
        for no, nama_bank in enumerate(BANK, 1):
            print(f"  {no}. {nama_bank}")
        detail = "Transfer " + pilih_dari_daftar(BANK, "Nomor bank: ")
    elif metode in EWALLET:
        hp = input(f"Nomor HP akun {metode}: ").strip()
        while not (hp.isdigit() and 10 <= len(hp) <= 13):
            print("  Nomor HP harus 10-13 digit angka.")
            hp = input(f"Nomor HP akun {metode}: ").strip()

    if input("Konfirmasi pembayaran? (y/n): ").strip().lower() != "y":
        print("Pembayaran dibatalkan.")
        return

    t.update({"denda": denda, "hari_telat": hari_telat, "metode": detail, "status": "Lunas"})
    print("Pembayaran berhasil!")
    cetak_struk(t)

def lihat_struk(id_pel):
    print("\n--- Cetak Struk ---")
    milik = [t for t in riwayat if t["id"] == id_pel]
    if not milik:
        print("Belum ada tagihan.")
        return
    for no, t in enumerate(milik, 1):
        print(f"{no}. Periode {t['periode']} ({t['status']})")
    cetak_struk(pilih_dari_daftar(milik, "Pilih nomor: "))

# ==== MENU ====
MENU_ADMIN = {
    "1": ("Tambah Pelanggan", tambah_pelanggan),
    "2": ("Lihat Data Pelanggan", lihat_pelanggan),
    "3": ("Ubah Data Pelanggan", ubah_pelanggan),
    "4": ("Hapus Pelanggan", hapus_pelanggan),
    "5": ("Catat Meter & Buat Tagihan", catat_meter),
    "6": ("Lihat Semua Tagihan", lihat_semua_tagihan),
    "7": ("Laporan", laporan),
    "8": ("Grafik Pemakaian Air", grafik_pemakaian),
}
MENU_PELANGGAN = {
    "1": ("Lihat Tagihan Saya", lihat_tagihan_saya),
    "2": ("Bayar Tagihan", bayar_tagihan),
    "3": ("Cetak Struk", lihat_struk),
}

def jalankan_menu(peran, menu, *argumen):
    """Satu fungsi menu untuk Admin dan Pelanggan."""
    while True:
        print(f"\n==== MENU {peran.upper()} =====")
        for kode, (nama, _) in menu.items():
            print(f"{kode}. {nama}")
        print("0. Logout")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            print("Logout", peran + ".")
            break
        try:
            aksi = menu[pilihan][1]
        except KeyError:
            print("Menu tidak tersedia.")
            continue
        aksi(*argumen)

def login_admin():
    for percobaan in range(3):
        if input("Password admin: ") == PASSWORD_ADMIN:
            return True
        print(f"Password salah. Sisa percobaan: {2 - percobaan}")
    return False

def main():
    while True:
        print("\n===== TAGAIR PDAM =====")
        print("Masuk sebagai:\n1. Admin\n2. Pelanggan\n0. Keluar")
        peran = input("Pilih: ").strip()

        if peran == "1":
            if login_admin():
                jalankan_menu("admin", MENU_ADMIN)
            else:
                print("Login gagal.")
        elif peran == "2":
             while True:
                id_login = input("Masukkan ID pelanggan: ").strip().upper()
                data = ambil_pelanggan(id_login)

                if data is not None:
                    print(f"\nSelamat datang, {data['nama']}!")
                    jalankan_menu("pelanggan", MENU_PELANGGAN, id_login)
                    break
        else:
                print("terima kasih sudah menggunakan TAGAIR.")
                break

try:
    main()
except (KeyboardInterrupt, EOFError):
    print("\nProgram dihentikan oleh pengguna. Terima kasih.")