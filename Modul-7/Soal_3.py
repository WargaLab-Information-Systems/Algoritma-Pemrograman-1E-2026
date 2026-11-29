undangan = set()
webinar_A = set()
webinar_B = set()

jumlah_undangan = int(input("Masukkan jumlah undangan: "))

for i in range(jumlah_undangan):
    nama_undangan = input(f"Masukkan nama undangan ke-{i+1}: ")
    undangan.add(nama_undangan)

jumlah_peserta_A = int(input("Masukkan jumlah peserta webinar A: "))

for i in range(jumlah_peserta_A):
    nama_peserta_A = input(f"Masukkan nama peserta webinar A ke-{i+1}: ")
    webinar_A.add(nama_peserta_A)

jumlah_peserta_B = int(input("Masukkan jumlah peserta webinar B: "))

for i in range(jumlah_peserta_B):
    nama_peserta_B = input(f"Masukkan nama peserta webinar B ke-{i+1}: ")
    webinar_B.add(nama_peserta_B)

semua_peserta = webinar_A.union(webinar_B)
peserta_ikut_2 = webinar_A.intersection(webinar_B)
peserta_ikut_1 = webinar_A.symmetric_difference(webinar_B)
tidak_hadir = undangan.difference(semua_peserta)

print("\nDaftar seluruh peserta kedua webinar:")
print(semua_peserta)

print("\nDaftar peserta yang hadir di kedua webinar:")
print(peserta_ikut_2)

print("\nDaftar peserta yang hanya hadir di salah satu webinar:")
print(peserta_ikut_1)

print("\nDaftar undangan yang tidak hadir:")
print(tidak_hadir)
