
reguler = 40000
vip = 75000
vvip = 100000
print("Tiket ada tiga macam kategori yaitu")
print("Reguler dengan Harga = Rp", reguler)
print("VIP dengan harga = Rp", vip)
print("VVIP dengan harga = Rp", vvip)

print("dari kategori yang tertera tiket apa yang anda mau beli")
tiket = int(input("Tiket apa yang anda beli ="))

while tiket:
    if reguler:
        print("Selamat anda sudah membelinya yang kategori Reguler ")
    if vip:
        print("selamat anda sudah membeli yang kategori VIP")
    if vvip:
        print("selamat anda sudah membeli yang kategori VVIP")
else:
    ("Selamat tiket anda berhasil di dapatkan")
