key = "TEKKOM"  # semakin panjang plaintext semakin panjang kemungkinan key
num_column = len(key)
ciphertext = [''] * num_column

key_sorted = sorted(range(len(key)), key = lambda k: (key[k], k))
        
def transposition_encrypt(text):
    text = text.replace(" ", "")
    for column in range(num_column):
        currentIndex = column
        while currentIndex < len(text):
            ciphertext[column] += text[currentIndex]
            # print(ciphertext)
            currentIndex += num_column
            
    result = ""
    for i in key_sorted:
        result += ciphertext[i]
    print("Plaintext yang digunakan:", text)        
    print("Hasil plaintext yang sudah encrypt:", result )
transposition_encrypt("KEAMANANSISTEMTELKOMUNIVERSITY")

print("\n")

def transposition_decrypt(text):
    num_row = (len(text) + len(key) - 1) // len(key)
    column = [''] * num_column
    
    index = 0
    for i in key_sorted:
        column[i] = text[index : index + num_row]
        index += num_row
            
    result = ""
    for c in range(num_row):
        for r in range(num_column):
            if c < len(column[r]):
                result += column[r][c] 
    print("Ciphertext yang digunakan:", text)        
    print("Hasil ciphertext yang sudah decrypt:", result)          
transposition_decrypt("ENMMRASTUSMIENINTKVYASLITKAEOE")