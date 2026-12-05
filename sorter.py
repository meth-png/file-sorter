from pathlib import Path
import shutil

# Указываем путь к папке "Загрузки" текущего пользователя
downloads_path = Path.home() / "Downloads"

# Словарь: в какую папку какие расширения отправлять
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".xlsx", ".txt", ".pptx"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"],
    "Video_Audio": [".mp4", ".mkv", ".mp3", ".wav"],
}


def sort_files():
  if not downloads_path.exists():
    print("Папка Загрузки не найдена.")
    return

  moved_count = 0

  # Проходим по всем элементам в папке Загрузки
  for item in downloads_path.iterdir():
    # Пропускаем папки, работаем только с файлами
    if item.is_dir():
      continue

    file_ext = item.suffix.lower()
    target_folder_name = "Other"  # Папка по умолчанию для остальных файлов

    # Ищем подходящую категорию по расширению
    for category, extensions in CATEGORIES.items():
      if file_ext in extensions:
        target_folder_name = category
        break

    # Создаём целевую папку, если её ещё нет
    target_folder = downloads_path / target_folder_name
    target_folder.mkdir(exist_ok=True)

    # Перемещаем файл
    shutil.move(str(item), str(target_folder / item.name))
    print(f"Перемещён: {item.name} -> {target_folder_name}/")
    moved_count += 1

  print(f"\nГотово! Отсортировано файлов: {moved_count}")


if __name__ == "__main__":
  sort_files()