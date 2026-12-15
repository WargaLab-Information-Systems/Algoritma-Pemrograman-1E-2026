pin = int(input("Masukkan 3 digit PIN :"))
jam =int(input("Masukkan jam kedatangan(0-23):"))

digit1 = pin // 100
digit2 = (pin //10)% 10
digit3 = pin % 10

print("digit pertama :", digit1)
print("Digit kedua :",digit2)
print("digit ketiga:",digit3)

if pin % 5 == 0:
    if jam < 12:
        status = "Garasi pagi Terbuka"
    else :
        status = "Garasi malam terbuka"
elif pin % 2 == 0:
    jumlah = digit1 + digit3

    if jumlah == digit2 :
        status ="Garasi VIP terbuka khusus Bos"
    else :
        status = "kode genap di tolak,alarm berbunyi"
else:
    status = "akses di tolak"

print("status akses :", status)

kamera = "mode malam merekam" if jam> 18 else "Mode siang standby"

print("status CCtv:",kamera)
