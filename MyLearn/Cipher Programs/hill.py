def hill_encrypt(P,K):
    P = P.upper().replace(" ","")
    text_index = [ord(char)-65 for char in P]
    result = ""
    n = len(K)
    for i in range(0,len(text_index,n)):
        block = text_index[i:i+n]