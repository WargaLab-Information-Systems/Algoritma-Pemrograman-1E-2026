belanja=int(input("masukkan_total_belanja : Rp"))

if belanja % 100000 == 0 :
    diskon = 100
elif belanja % 50000 == 0 :
    diskon = 50
elif belanja  % 10000  == 0 :
    diskon = 20
elif belanja >= 200000 : 
    diskon =  10
else:
    diskon = 0

harga_diskon = belanja * diskon / 100
total_bayar = belanja - harga_diskon

print("total_belanja_awal : Rp",belanja)
print("diskon :",diskon,"%" )
print("total_yang_dibayar : Rp",total_bayar)

status_poin = "poin_bertambah"if total_bayar > 0 else "tidak_ada_poin"
print(status_poin)
