jumlah_buku = 3
harga_buku = 25000

jumlah_pulpen = 2
harga_pulpen = 8000

jumlah_flashdisk = 1
harga_flashdisk = 75000

total_buku = jumlah_buku * harga_buku
total_pulpen = jumlah_pulpen * harga_pulpen
total_flashdisk = jumlah_flashdisk * harga_flashdisk
total_barang = total_buku + total_pulpen + total_flashdisk

diskon = total_barang * 10 / 100
setelah_diskon = total_barang - diskon

ppn = setelah_diskon * 11 / 100
total_bayar = setelah_diskon + ppn

uang_dibayar = 200000
kembalian = uang_dibayar - total_bayar

print("Total harga buku =", total_buku)
print("Total harga pulpen =", total_pulpen)
print("Total harga flashdisk =", total_flashdisk)
print("Total harga sebelum diskon =", total_barang)
print("Diskon 10% =", diskon)
print("Harga setelah diskon =", setelah_diskon)
print("PPN 11% =", ppn)
print("Total pembayaran =", total_bayar)
print("Uang kembalian =", kembalian)