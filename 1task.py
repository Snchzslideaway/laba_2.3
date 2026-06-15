import os
file_name = 'input.txt'
if not os.path.exists(file_name):
    print(f"Файл {file_name} не найден. Создаю новый...")
    with open(file_name, 'w', encoding='utf-8') as f:
        f.write("Привет мир\n")
        f.write("Это тестовая строка номер два\n")
        f.write("Python — это удобно и просто")
    print("Файл успешно создан.")
with open(file_name, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    line_count = len(lines)
    word_count = sum(len(line.split()) for line in lines)
with open('statistics.txt', 'w', encoding='utf-8') as f:
    f.write(f"Количество строк: {line_count}\n")
    f.write(f"Количество слов: {word_count}\n")
print(f"Результат записан в statistics.txt: {line_count} строк, {word_count} слов.")