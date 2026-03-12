def vigenere_encrypt(plain_text, key):
    cipher_text = ""
    key = key.upper()
    key_index = 0
    
    for char in plain_text:
        if char.isalpha():
            char = char.upper()
            
            # Get shift from key letter
            shift = ord(key[key_index % len(key)]) - 65
            
            # Apply encryption formula
            cipher_char = chr((ord(char) + shift - 65) % 26 + 65)
            cipher_text += cipher_char
            
            key_index += 1
        else:
            cipher_text += char
            
    return cipher_text


def vigenere_decrypt(cipher_text, key):
    plain_text = ""
    key = key.upper()
    key_index = 0
    
    for char in cipher_text:
        if char.isalpha():
            char = char.upper()
            
            # Get shift from key letter
            shift = ord(key[key_index % len(key)]) - 65
            
            # Apply decryption formula
            plain_char = chr((ord(char) - shift - 65) % 26 + 65)
            plain_text += plain_char
            
            key_index += 1
        else:
            plain_text += char
            
    return plain_text


message = "HELLO WORLD"
key = "KEY"

encrypted_message = vigenere_encrypt(message, key)
print("Encrypted message:", encrypted_message)

decrypted_message = vigenere_decrypt(encrypted_message, key)
print("Decrypted message:", decrypted_message)