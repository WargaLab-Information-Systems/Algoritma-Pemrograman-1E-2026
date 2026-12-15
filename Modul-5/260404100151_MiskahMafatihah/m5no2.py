cek_palindrom = lambda kata: kata.lower().replace(" ", "") == kata.lower().replace(" ", "")[::-1]

kata = input("Masukkan Sebuah Kata: ")

if cek_palindrom(kata):
    print("Kata Tersebut Merupakan Palindrom!")
else:
    print("Kata Tersebut Bukan Palindrom!")

# lower() digunakan untuk mengubah huruf menjadi huruf kecil
# replace(" ", "") untuk menghilangkan spasi
# [::-1] untuk membalik urutan huruf
# == untuk membandingkan kata asli dengan kata yang sudah dibalik