undangan = set()
webinar_A = set()
webinar_B = set()

print("=== DATA UNDANGAN ===")
undangan = set(map(str.strip, input("Masukkan nama undangan (pisahkan dengan koma): ").split(",")))

print("\n=== PESERTA WEBINAR A ===")
webinar_A = set(map(str.strip, input("Masukkan nama peserta (pisahkan dengan koma): ").split(",")))

print("\n=== PESERTA WEBINAR B ===")
webinar_B = set(map(str.strip, input("Masukkan nama peserta (pisahkan dengan koma): ").split(",")))

semua_peserta = webinar_A.union(webinar_B)

kedua_webinar = webinar_A.intersection(webinar_B)

satu_webinar = webinar_A.symmetric_difference(webinar_B)

tidak_hadir = undangan.difference(semua_peserta)

print("\n=== HASIL PENGOLAHAN DATA ===")
print("Semua peserta:", semua_peserta)
print("Peserta kedua webinar:", kedua_webinar)
print("Peserta hanya satu webinar:", satu_webinar)
print("Undangan tidak hadir:", tidak_hadir)