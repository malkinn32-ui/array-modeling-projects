# array-modeling-projects
## 📦 Установка зависимостей
```bash
pip install -r requirements.txt
```

## 💻 Пример использования модуля `array_utils`
```python
from src.array_utils import binary_search, insertion_sort, simulate_galton_board

sorted_data = insertion_sort([42, 7, 19, 3, 25])
idx = binary_search(sorted_data, 19)
print(f"Отсортированный массив: {sorted_data}, индекс 19: {idx}")

bins = simulate_galton_board(rows=12, balls=1000)
print(f"Распределение по ячейкам: {bins}")
```

## ✅ Прогресс выполнения
- [x] **Блок 1 (Задания 1–9):** Базовые операции с одномерными массивами
- [x] **Блок 2 (Задания 10–18):** Поиск и сортировка
- [x] **Блок 3 (Задания 19–27):** Проект «Доска Гальтона»
- [x] **Блок 4 (Задания 28–36):** Проект «Безопасный эксперимент с фейерверком»
- [x] **Блок 5 (Задания 37–45):** Векторизация NumPy, тесты, рефакторинг и релиз v1.0
