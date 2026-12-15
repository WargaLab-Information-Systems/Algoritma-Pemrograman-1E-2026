suhu=float(input("masukkan_suhu_reaktor(celcius):"))
tekanan = float(input("masukkan_tekanan_gas(bar):"))

print("suhu_reaktor:",suhu,"celcius")
print("tekanan_gas:",tekanan,"bar")

if suhu > 1000:
    if tekanan > 50:
        print("MELTDOWN ! SEGERA EVAKUASI")
    else :
        print("Bahaya_Suhu_Segera_Turunkan_Daya !")
elif suhu > 500:
    if tekanan > 30:
        print("Tekanan_Tidak_Stabil")
    else:
        print("Operasi_Reaktor_Normal")
else:
    print("Reaktor_Belum_Cukup_Panas")
status_pompa="pompa_maksimal" if suhu  > 800 else "Pompa_normal"
print("status_pompa:",status_pompa)
