print("Format input: pisahkan nama dengan koma (contoh: Andi, Budi, Citra)")
    
und_input = input("Daftar Undangan: ")
undangan = {nama.strip() for nama in und_input.split(',')} if und_input.strip() else set()

wb_input = input("Peserta Webinar A: ")
webinar_a = {nama.strip() for nama in wb_input.split(',')} 
try:
    wb_input.strip() 
except ValueError:
    set()
    
wb_input = input("Peserta Webinar B: ")
webinar_b = {nama.strip() for nama in wb_input.split(',')} if wb_input.strip() else set()
    
print("HASIL ANALISIS HIMPUNAN WEBINAR")
 
semua_peserta = webinar_a.union(webinar_b)
print(f"1. Semua peserta dari kedua webinar: {semua_peserta}")

hadir_keduanya = webinar_a.intersection(webinar_b)
if wb_input in und_input:
    print("tidak ada di dalam list")
else:
    print(f"2. Peserta yang hadir di kedua webinar: {hadir_keduanya}")

hanya_satu = webinar_a.symmetric_difference(webinar_b)
print(f"3. Peserta yang hanya hadir di salah satu webinar: {hanya_satu}")
    
tidak_hadir = undangan - semua_peserta
print(f"4. Undangan yang tidak hadir di webinar mana pun: {tidak_hadir}")
