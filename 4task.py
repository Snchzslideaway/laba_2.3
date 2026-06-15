import os
def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr(start + (ord(char) - start + shift) % 26)
        else:
            result += char
    return result
input_file = 'secret.txt'
enc_file = 'encrypted.txt'
dec_file = 'decrypted.txt'
if not os.path.exists(input_file):
    with open(input_file, 'w', encoding='utf-8') as f:
        f.write("Hello World")
with open(input_file, 'r', encoding='utf-8') as f:
    text = f.read()
encrypted_text = caesar_cipher(text, 3)
with open(enc_file, 'w', encoding='utf-8') as f:
    f.write(encrypted_text)
with open(enc_file, 'r', encoding='utf-8') as f:
    encrypted_content = f.read()
decrypted_text = caesar_cipher(encrypted_content, -3)
with open(dec_file, 'w', encoding='utf-8') as f:
    f.write(decrypted_text)
print("Шифрование и расшифровка завершены успешно.")