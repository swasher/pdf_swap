import sys
import pikepdf
from pathlib import Path

# Работаем с текущей папкой
folder_path = Path(".")
pdf_files = list(folder_path.glob("*.pdf"))

# Сначала проверяем все PDF
invalid_files = []

if not pdf_files:
    print(f"PDF файлы не обнаружены в папке '{folder_path}'")
    sys.exit(0)

for pdf_file in pdf_files:
    try:
        with pikepdf.open(pdf_file, allow_overwriting_input=False) as pdf:
            if len(pdf.pages) != 2:
                invalid_files.append(pdf_file.name)
    except Exception as e:
        invalid_files.append(pdf_file.name)
        print(f"Ошибка при открытии {pdf_file.name}: {e}")

if invalid_files:
    print("Обнаружены файлы, которые не соответствуют требованиям (не 2 страницы или повреждены):")
    for f in invalid_files:
        print(f" - {f}")
    print("Перестановка страниц не выполняется, исправьте файлы и запустите скрипт снова.")
else:
    # Все файлы корректные — выполняем перестановку
    for pdf_file in pdf_files:
        try:
            with pikepdf.open(pdf_file, allow_overwriting_input=True) as pdf:
                # Перестановка страниц
                pdf.pages[0], pdf.pages[1] = pdf.pages[1], pdf.pages[0]
                
                # Сохраняем на месте
                pdf.save(pdf_file)
                print(f"Файл обработан: {pdf_file.name}")

        except Exception as e:
            print(f"Ошибка при обработке {pdf_file.name}: {e}")

    print("Готово. Все файлы обработаны успешно.")
