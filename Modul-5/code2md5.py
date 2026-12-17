



def cek_palindrom(kata):
    kata = kata.lower()
    if kata == kata[::-1]:
        return True
    else:
        return False

kata_input = input("Masukkan sebuah kata: ")

if cek_palindrom(kata_input):
    print("Kata '" + kata_input + "' adalah palindrom")
else:
    print("Kata '" + kata_input + "' bukan palindrom")

