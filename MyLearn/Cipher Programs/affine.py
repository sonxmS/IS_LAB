def inv(a,m):
    for i in range(1,m):
        if a*i%26 == 1:
            return i
    else: 
        return None


def affine_encrypt(text,a,b):
    result = ""
    for char in text:
        if char.isalpha():
            char=char.upper()
            res = chr((a*(ord(char)-65)+b)%26+65)
            result+=res
        else:
            result+=res
    return result

def affine_decrypt(text,a,b):
    result = ""
    ainv = inv(a,26)
    if ainv == None:
        raise ValueError("A does not have an inverse")
    for char in text:
        if char.isalpha():
            char=char.upper()
            res = chr((ainv*((ord(char)-65)-b))%26+65)
            result+=res
        else:
            result+=res
    return result

string = input("Enter a string:")
print("Encryption:  ",affine_encrypt(string,3,8))
print("SDecryption:  ",affine_decrypt(affine_encrypt(string,3,8),3,8))