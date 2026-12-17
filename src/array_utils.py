import random
from typing import List, Optional, Tuple
import numpy as np


def sum_and_avg(arr: List[float]) -> Tuple[float, float]:
  """Вычисляет сумму и среднее арифметическое элементов списка."""
  if not arr:
    return 0.0, 0.0
  total = sum(arr)
  return total, total / len(arr)


def find_min_max(arr: List[int]) -> Tuple[int, int, int, int]:
  """Находит минимальный и максимальный элементы массива и их индексы вручную."""
  if not arr:
    raise ValueError("Массив не должен быть пустым")
  min_val = max_val = arr[0]
  min_idx = max_idx = 0
  for i in range(1, len(arr)):
    if arr[i] < min_val:
      min_val, min_idx = arr[i], i
    if arr[i] > max_val:
      max_val, max_idx = arr[i], i
  return min_val, min_idx, max_val, max_idx


def binary_search(arr: List[int], target: int) -> int:
  """Выполняет бинарный поиск target в отсортированном по возрастанию списке.

  Возвращает индекс элемента или -1, если элемент не найден.
  """
  left, right = 0, len(arr) - 1
  while left <= right:
    mid = (left + right) // 2
    if arr[mid] == target:
      return mid
    elif arr[mid] < target:
      left = mid + 1
    else:
      right = mid - 1
  return -1


def insertion_sort(arr: List[int]) -> List[int]:
  """Сортирует копию списка по возрастанию методом вставок (Insertion Sort)."""
  a = arr.copy()
  for i in range(1, len(a)):
    key = a[i]
    j = i - 1
    while j >= 0 and a[j] > key:
      a[j + 1] = a[j]
      j -= 1
    a[j + 1] = key
  return a


def simulate_galton_board(
    rows: int, balls: int, p_right: float = 0.5
) -> List[int]:
  """Симулирует падение заданного числа шариков на Доске Гальтона."""
  bins = [0] * (rows + 1)
  for _ in range(balls):
    col = sum(1 for _ in range(rows) if random.random() < p_right)
    bins[col] += 1
  return bins


def filter_even_numpy(arr: np.ndarray) -> np.ndarray:
  """Векторно фильтрует чётные числа в массиве NumPy."""
  return arr[arr % 2 == 0]
