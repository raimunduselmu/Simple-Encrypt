# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- #

def welcome():
    print("\n======Program======")
    print("=Enkripsi Dekripsi=")
    print("===================\n")

def enkripsi(teks, shift):
    for i in range(len()):
        char = teks[i]

        if char.isupper():
            char += chr((ord(char)) + shift - 65) % 26 + 65

        if char.islower():
            char += chr((ord(char) + shift - 97)) % 26 + 97
        
        else:
            hasil += char

    return hasil

def dekripsi(teks, shift):
    return enkripsi(teks, -shift)



welcome()