
def evaluasi_kelayakan(data_pc):
  hasil_evaluasi = []
  for pc in data_pc:
    nama_pc = pc[0]
    status_input = pc[1]
    ram_input = pc[2]
    try:
      ram_val = int(ram_input)

      if status_input.lower() == "normal" and ram_val >= 8:
        kelayakan = "Layak"
      else:
        kelayakan = "Tidak Layak"
    except ValueError:
      status_input = "Format RAM Kacau"
      kelayakan = "Tidak Layak"

    hasil_str = f'{{"PC": "{nama_pc}", "Status": "{kelayakan}"}}'
    hasil_evaluasi.append(hasil_str)

  return hasil_evaluasi

jumlah_pc = int(input("Masukkan jumlah unit PC yang ingin didata: "))
inventaris_pc = []

for i in range(jumlah_pc):
  print(f"\n--- Data PC ke-{i+1} ---")
  nama_pc = input("Masukkan Nama PC: ")
  status_pc = input("Masukkan Status (Normal/Rusak): ")
  ram_pc = input("Masukkan Kapasitas RAM (GB): ")
  inventaris_pc.append([nama_pc, status_pc, ram_pc])

print("\n=== Hasil Evaluasi Seluruh PC ===")
hasil_akhir = evaluasi_kelayakan(inventaris_pc)

for item in hasil_akhir:
  print(item)