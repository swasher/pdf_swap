import sys
import pikepdf
from pathlib import Path

# Работаем с текущей папкой
folder_path = Path(".")
pdf_files = list(folder_path.glob("*.pdf"))

if not pdf_files:
    print(f"PDF файлы не обнаружены в папке '{folder_path}'")
    sys.exit(0)

for pdf_file in pdf_files:
    try:
        with pikepdf.open(pdf_file, allow_overwriting_input=True) as pdf:
            num_pages = len(pdf.pages)
            if num_pages == 2:
                # Перестановка страниц
                pdf.pages.reverse()
                # Сохраняем на месте
                pdf.save(pdf_file)
                print(f"Файл обработан: {pdf_file.name}")
            elif num_pages == 4:
                # pdf.pages[0], pdf.pages[1], pdf.pages[2], pdf.pages[3] = pdf.pages[2], pdf.pages[3], pdf.pages[0], pdf.pages[1]
                ...
            else:
                print(f"Пропущен файл '{pdf_file.name}': {num_pages} страниц (требуется 2).")
    except Exception as e:
        print(f"Ошибка при обработке файла {pdf_file.name}: {e}")

print("\nГотово. Обработка завершена.")
