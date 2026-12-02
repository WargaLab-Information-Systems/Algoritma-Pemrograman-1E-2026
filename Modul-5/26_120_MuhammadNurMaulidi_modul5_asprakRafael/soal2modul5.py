def palindorm():
    while True:
        kata = input("Masukkan kata: ")
        if kata.isalpha():
            return kata
        else:
            print("Nama haruf berupa huruf bukan angka. Coba lagi!")

def cek_palindrom():
    kata = palindorm()
    if kata == kata[::-1]:
        return True
    else:
        return False

if cek_palindrom():
    print("Kata tersebut adalah palindrom")
else:
    print("Kata tersebut bukan palindrom")