def generate_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    used = set()

    # Add key letters
    for char in key:
        if char.isalpha() and char not in used:
            used.add(char)
            matrix.append(char)

    # Add remaining alphabet letters
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used:
            used.add(char)
            matrix.append(char)

    # Convert to 5x5 matrix
    return [matrix[i:i+5] for i in range(0, 25, 5)]


def find_position(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j


def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = "".join([c for c in text if c.isalpha()])

    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = ""

        if i+1 < len(text):
            b = text[i+1]

        if a == b:
            pairs.append(a + "X")
            i += 1
        else:
            if b:
                pairs.append(a + b)
                i += 2
            else:
                pairs.append(a + "X")
                i += 1

    return pairs


def playfair_encrypt(plain_text, key):
    matrix = generate_matrix(key)
    pairs = prepare_text(plain_text)
    cipher_text = ""

    for a, b in pairs:
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:  # Same row
            cipher_text += matrix[r1][(c1+1) % 5]
            cipher_text += matrix[r2][(c2+1) % 5]

        elif c1 == c2:  # Same column
            cipher_text += matrix[(r1+1) % 5][c1]
            cipher_text += matrix[(r2+1) % 5][c2]

        else:  # Rectangle rule
            cipher_text += matrix[r1][c2]
            cipher_text += matrix[r2][c1]

    return cipher_text


def playfair_decrypt(cipher_text, key):
    matrix = generate_matrix(key)
    plain_text = ""

    for i in range(0, len(cipher_text), 2):
        a = cipher_text[i]
        b = cipher_text[i+1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:  # Same row
            plain_text += matrix[r1][(c1-1) % 5]
            plain_text += matrix[r2][(c2-1) % 5]

        elif c1 == c2:  # Same column
            plain_text += matrix[(r1-1) % 5][c1]
            plain_text += matrix[(r2-1) % 5][c2]

        else:  # Rectangle rule
            plain_text += matrix[r1][c2]
            plain_text += matrix[r2][c1]

    return plain_text


message = "HELLO"
key = "MONARCHY"

encrypted_message = playfair_encrypt(message, key)
print("Encrypted message:", encrypted_message)

decrypted_message = playfair_decrypt(encrypted_message, key)
print("Decrypted message:", decrypted_message)