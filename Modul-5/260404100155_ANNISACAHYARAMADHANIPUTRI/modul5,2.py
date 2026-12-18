def cek_palindrom(kata):
    kata_bersih = kata.lower()

    if kata_bersih == kata_bersih[::-1]:
        return True
    else:
        return False
input_kata = input("masukkan kata: ")
is_palindrom = cek_palindrom(input_kata)
print("hasil pengujian (True/False):", is_palindrom)
if is_palindrom:
    print(f"kata '{input_kata}' merupakan kata PALINDROM.")
else:
    print(f"kata '{input_kata}' BUKAN merupakan kata palindrom.")