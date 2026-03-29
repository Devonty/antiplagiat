import csv
import os
import shutil
import sys
import statistics
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QListWidget, QFileDialog, QTableWidget,
    QTableWidgetItem, QMessageBox
)
from algorithms.ASTAnalyzer import ASTAnalyzer
from algorithms.TextAnalyzer import TextAnalyzer
from algorithms.TokenAnalyzer import TokenAnalyzer


class PlagiarismApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Проверка заимствований в исходном коде")
        self.resize(800, 600)

        # --- Список файлов ---
        self.file_list = QListWidget()
        # files = [
        #     "C:/Users/smurf/PycharmProjects/antiplagiat/codes/harmonic_original.py",
        #     "C:/Users/smurf/PycharmProjects/antiplagiat/codes/harmonic_no_comment.py",
        #     "C:/Users/smurf/PycharmProjects/antiplagiat/codes/harmonic_with_ranames.py",
        #     "C:/Users/smurf/PycharmProjects/antiplagiat/codes/harmonic_extract_functions.py",
        #     "C:/Users/smurf/PycharmProjects/antiplagiat/codes/harmonic_useless_constructions.py",
        # ]

        files = []

        # Читаем строки и проверяем существование файла
        with open("py_files.txt", "r", encoding="utf-8") as f:
            for line in f:
                path = line.strip()  # убираем переносы строк
                if os.path.isfile(path):
                    files.append(path)

        self.file_list.addItems(files)
        # --- Кнопки ---
        self.btn_add = QPushButton("Добавить файл")
        self.btn_remove = QPushButton("Удалить файл")
        self.btn_run = QPushButton("Запуск")

        # --- Алгоритмы ---
        self.algorithms = [
            TextAnalyzer(),
            TokenAnalyzer(),
            ASTAnalyzer(),
        ]

        # --- Таблица результатов ---
        self.table = QTableWidget()
        self.table.setColumnCount(5)

        # --- Layout ---
        layout = QVBoxLayout()
        hbox = QHBoxLayout()
        hbox.addWidget(self.btn_add)
        hbox.addWidget(self.btn_remove)
        hbox.addWidget(self.btn_run)

        layout.addWidget(self.file_list)
        layout.addLayout(hbox)
        layout.addWidget(self.table)

        self.setLayout(layout)

        # --- События ---
        self.btn_add.clicked.connect(self.add_file)
        self.btn_remove.clicked.connect(self.remove_file)
        self.btn_run.clicked.connect(self.run_analysis)

    def add_file(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Выберите файлы", "", "Python files (*.py)"
        )

        for f in files:
            if f not in [self.file_list.item(i).text() for i in range(self.file_list.count())]:
                self.file_list.addItem(f)

    def remove_file(self):
        for item in self.file_list.selectedItems():
            self.file_list.takeItem(self.file_list.row(item))

    def run_analysis(self):
        files = [self.file_list.item(i).text() for i in range(self.file_list.count())]

        if len(files) < 2:
            QMessageBox.warning(self, "Ошибка", "Нужно как минимум 2 файла для анализа")
            return

        self.table.setRowCount(0)

        # формируем заголовки таблицы динамически
        headers = ["Файл1", "Файл2"] + [algo.getName() for algo in self.algorithms] + ["Среднее", "Медианное"]
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)

        # запускаем алгоритмы для каждой пары файлов
        for i in range(min(len(files), 15)):
            for j in range(i + 1, min(len(files), 15)):
                f1, f2 = files[i], files[j]
                results = []

                for algo in self.algorithms:
                    try:
                        score = algo.analyze(f1, f2)
                    except Exception as e:
                        score = 0.0
                        print(f"Ошибка в {algo.getName()}: {e}")
                    results.append(score)

                avg = sum(results) / len(results)
                med = statistics.median(results)

                row = self.table.rowCount()
                self.table.insertRow(row)

                # файл1 и файл2
                self.table.setItem(row, 0, QTableWidgetItem(f"{f1}"))
                self.table.setItem(row, 1, QTableWidgetItem(f"{f2}"))

                # результаты алгоритмов
                for col, score in enumerate(results, start=2):
                    self.table.setItem(row, col, QTableWidgetItem(f"{score:.2f}"))

                # среднее и медианное
                self.table.setItem(row, len(results) + 2, QTableWidgetItem(f"{avg:.2f}"))
                self.table.setItem(row, len(results) + 3, QTableWidgetItem(f"{med:.2f}"))

        # отдельное сохранение после основного цикла
        csv_file = "result.csv"
        with open(csv_file, "w", newline="", encoding="utf-8") as csvf:
            writer = csv.writer(csvf)
            writer.writerow(headers)

            for row in range(self.table.rowCount()):
                row_data = []
                for col in range(self.table.columnCount()):
                    item = self.table.item(row, col)
                    row_data.append(item.text() if item else "")
                writer.writerow(row_data)

def clearRuntime():
    runtime_dir = 'runtime'

    if os.path.exists(runtime_dir):
        shutil.rmtree(runtime_dir)  # удаляем папку со всем содержимым

    os.makedirs(runtime_dir, exist_ok=True)  # создаём пустую папку заново


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = PlagiarismApp()
    win.show()
    sys.exit(app.exec_())
