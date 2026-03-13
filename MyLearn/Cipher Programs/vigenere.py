def vignere_encrypt(text,key):
    result = ""
    key = key.upper()
    key_index=0
    for char in text:
        if char.isalpha():
            char = char.upper()
            shift = ord(key[key_index%len(key)])-65
            res = chr((ord(char)+shift-65)%26+65)
            result+=res
        else:
            result+=res
    return result

def vignere_decrypt(text,key):
    result = ""
    key = key.upper()
    key_index=0
    for char in text:
        if char.isalpha():
            char = char.upper()
            shift = ord(key[key_index%len(key)])-65
            res = chr((ord(char)-shift-65)%26+65)
            result+=res
        else:
            result+=res
    return result

string = input("Enter the string:")
key = "monarchy"
encrypted = vignere_encrypt(string,key)
print("Encryotion:  ",encrypted)
print("Decryption:  ",vignere_decrypt(encrypted,key))