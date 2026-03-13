def caesar_encrypt(text,key):
    result = ""
    for i in text:
        if i.isalpha():
            i = i.upper()
            result_char = chr((ord(i)+key-65)%26+65)
            result+=result_char
        else:
            result+=result_char
    return result

def caesar_decrypt(text,key):
    result = ""
    for i in text:
        if i.isalpha():
            i = i.upper()
            result_char = chr((ord(i)-key-65)%26+65)
            result+=result_char
        else:
            result+=result_char
    return result

string = input("Enter a string:")
print("Encryption:  ",caesar_encrypt(string,3))
print("SDecryption:  ",caesar_decrypt(caesar_encrypt(string,3),3))