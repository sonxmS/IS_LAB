def hill_encrypt(plain_text, key_matrix):
    plain_text = plain_text.upper().replace(" ", "")
    
    # Convert letters to numbers (A=0, B=1, ..., Z=25)
    text_vector = [ord(char) - 65 for char in plain_text]

    cipher_text = ""
    n = len(key_matrix)

    # Process text in blocks
    for i in range(0, len(text_vector), n):
        block = text_vector[i:i+n]

        # If block is shorter, pad with 'X'
        while len(block) < n:
            block.append(ord('X') - 65)

        result = []

        for row in key_matrix:
            value = sum(row[j] * block[j] for j in range(n)) % 26
            result.append(value)

        # Convert numbers back to letters
        for num in result:
            cipher_text += chr(num + 65)

    return cipher_text


message = "HELLO"
key_matrix = [
    [3, 3],
    [2, 5]
]

encrypted_message = hill_encrypt(message, key_matrix)``
print("Encrypted message:", encrypted_message)