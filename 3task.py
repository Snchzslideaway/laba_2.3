import os
files = ['file1.txt', 'file2.txt', 'file3.txt']
for i, filename in enumerate(files, 1):
    if not os.path.exists(filename):
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Это содержимое файла номер {i}.")
with open('combined.txt', 'w', encoding='utf-8') as outfile:
    for filename in files:
        outfile.write(f"=== Содержимое {filename} ===\n")
        with open(filename, 'r', encoding='utf-8') as infile:
            outfile.write(infile.read() + "\n\n")
print("Файлы успешно объединены в combined.txt")