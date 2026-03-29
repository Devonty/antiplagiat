import os
import zipfile
import tarfile
import rarfile

def extract_archive(file_path, extract_to):
    """Распаковывает архив в папку extract_to"""
    try:
        if file_path.endswith(".zip"):
            with zipfile.ZipFile(file_path, 'r') as zf:
                zf.extractall(extract_to)
        elif file_path.endswith(".tar") or file_path.endswith(".tar.gz") or file_path.endswith(".tgz"):
            with tarfile.open(file_path, 'r:*') as tf:
                tf.extractall(extract_to)
        elif file_path.endswith(".rar"):
            with rarfile.RarFile(file_path) as rf:
                rf.extractall(extract_to)
        else:
            print(f"⚠️ Формат архива не поддержан: {file_path}")
            return
        print(f"✅ Распакован: {file_path}")
    except Exception as e:
        print(f"❌ Ошибка при распаковке {file_path}: {e}")

def collect_py_files(root_dir):
    """Обходит папку, распаковывает архивы и собирает пути к .py файлам"""
    py_files = []
    for dirpath, _, filenames in os.walk(root_dir):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)

            # Если нашли архив → распаковать
            if filename.endswith((".zip", ".tar", ".tar.gz", ".tgz")): # , ".rar"
                extract_archive(file_path, dirpath)

            # Если нашли .py → добавить в список
            elif filename.endswith(".py"):
                py_files.append(file_path)

    return py_files

if __name__ == "__main__":
    root_folder = "./test_data"  # 👉 замени на свою папку
    result = collect_py_files(root_folder)

    output_file = "py_files.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        for path in result:
            f.write(path + "\n")

    print(f"✅ Сохранено {len(result)} файлов в {output_file}")