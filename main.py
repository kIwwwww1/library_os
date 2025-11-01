import os


# Текущая директория
f'Текущая директория: {os.getcwd()}'

# Создает новый каталог если его нет
if not os.path.isdir('folder'):
    os.mkdir('folder')

# Передвигаемся по каталогам
os.chdir('folder')
os.chdir('..')

# Создать вложеные каталоги
# os.chdir('folder')
# os.makedirs('One/Two/Three')

# переименовать Файл и переместить
file = open('text.txt', 'w')
file.write('Hello world')
os.rename('text.txt', 'new_text.txt')
os.replace('new_text.txt', 'folder/new_text.txt')

# посмотреть что находится в каталогах
# for dirpach, dirnames, filenames in os.walk('.'):
#     for dirname in dirnames:
#         print(f'Каталог: {os.path.join(dirpach, dirname)}')
#     for filename in filenames:
#         print(f'Файл: {os.path.join(dirpach, filename)}')

# Удалить Файл
os.remove('folder/new_text.txt')

# Удалить папку
# os.rmdir('folder/One/Two/Three')

# Удалить каталог с каталогами
# os.removedirs('folder/One/Two')

open('text.txt', 'w').write('Текстовый документ!')
print(os.stat('text.txt'))
print(os.stat('text.txt').st_size)

