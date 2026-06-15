import os
file_name = 'text.txt'
if not os.path.exists(file_name):
    with open(file_name, 'w', encoding='utf-8') as f:
        f.write("яблоко груша банан\n")
        f.write("яблоко апельсин киви\n")
        f.write("банан банан манго")
search_word = input("Введите слово для поиска: ")
found_lines = []
count = 0
with open(file_name, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        words_in_line = line.split()
        matches = words_in_line.count(search_word)
        if matches > 0:
            count += matches
            found_lines.append(i)
if count > 0:
    result = (f"Слово '{search_word}' найдено {count} раз(а).\n"
              f"Встречается в строках: {found_lines}")
else:
    result = f"Слово '{search_word}' не найдено."
print(result)
with open('search_results.txt', 'w', encoding='utf-8') as f:
    f.write(result)