import time
from openpyxl import Workbook

def fib_classic(n):
    if n <= 1:
        return n
    return fib_classic(n - 1) + fib_classic(n - 2)

def fib_optimize(n, cache=None):
    if cache is None:
        cache = {}
    if n in cache:
        return cache[n]
    if n <= 1:
        cache[n] = n
        return n
    cache[n] = fib_optimize(n - 1, cache) + fib_optimize(n - 2, cache)
    return cache[n]

def time_function(func, n):
    start = time.perf_counter()
    result = func(n)
    end = time.perf_counter()
    return end - start, result

def save_to_excel(max_n=35):
    print(f"Вычисляем времена для n от 1 до {max_n}...")

    wb = Workbook()
    ws = wb.active
    ws.title = "Время Фибоначчи"

    ws['A1'] = 'n'
    ws['B1'] = 'Классическая (сек)'
    ws['C1'] = 'Оптимизированная (сек)'

    cache = {}

    for row, n in enumerate(range(1, max_n + 1), start=2):
        print(f"  Fib({n})...", end=' ')

        if n <= 35:
            classic_time, _ = time_function(fib_classic, n)
        else:
            classic_time = None

        optimize_time, _ = time_function(lambda x: fib_optimize(x, cache), n)

        ws[f'A{row}'] = n
        ws[f'B{row}'] = classic_time
        ws[f'C{row}'] = optimize_time

        print(f"Классика: {classic_time}s | Оптимизация: {optimize_time:.6f}s")

    filename = "fibonacci_times.xlsx"
    wb.save(filename)
    print(f"\nДанные сохранены в '{filename}'")

if __name__ == "__main__":
    save_to_excel(max_n=35)