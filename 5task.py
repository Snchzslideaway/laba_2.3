import os
file_name = 'words.txt'
if not os.path.exists(file_name):
    with open(file_name, 'w', encoding='utf-8') as f:
        f.write("apple\nbanana\ncherry\ndate")
with open(file_name, 'r', encoding='utf-8') as f:
    words = [line.strip() for line in f]
with open('sorted_alphabetically.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(sorted(words)))
with open('sorted_by_length.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(sorted(words, key=len)))
with open('sorted_reverse.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(sorted(words, reverse=True)))
print("Сортировка завершена. Созданы 3 файла с результатами.")