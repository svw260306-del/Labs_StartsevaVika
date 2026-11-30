import pandas as pd
import numpy as np
import sqlite3
import os
import time
import io

rng = np.random.default_rng(42)
n = 100_000

df = pd.DataFrame({
    'id': np.arange(1, n + 1),
    'name': rng.choice(['Анна', 'Борис', 'Вера', 'Глеб', 'Дарья', 'Егор'], n),
    'age': rng.integers(20, 65, n),
    'salary': np.round(rng.uniform(30_000, 250_000, n), 2),
    'department': rng.choice(['IT', 'Sales', 'HR', 'Finance', 'Logistics'], n),
    'hiredate': pd.to_datetime('2015-01-01') + pd.to_timedelta(rng.integers(0, 4000, n), unit='D'),
    'is_active': rng.choice([True, False], n, p=[0.85, 0.15]),
})
print('Задача 1 - Создайте DataFrame, который будет содержать следующие\nзначения: id, name, age, salary, department, hiredate, is_active')
print('==================================================================')
print(f'Размер: {df.shape[0]} строк, {df.shape[1]} столбцов')
print('------------------------------------------------------------------')
print(df.head(3).to_string())
print('==================================================================')
print('Типы данных:')
print('------------------------------------------------------------------')
print(df.dtypes.to_string())





import os, time
print('\n\nПодзадача 2.1 - Сохраните DataFrame в CSV двумя способами: обыч-\nным и с параметром index = False')
print('==================================================================')
df.to_csv('emp_with_index.csv')
df.to_csv('emp.csv', index=False)
print('Файлы emp_with_index.csv и emp.csv сохранены')
print('------------------------------------------------------------------')
print('Подзадача 2.2 - Прочитайте файл обратно и проверьте типы данных')
print('==================================================================')
df_csv = pd.read_csv('emp.csv')
print('Типы после чтения CSV:')
print(df_csv.dtypes.to_string())
print('------------------------------------------------------------------')
print('Подзадача 2.3 - Сравните размеры файлов (с index и без)')
print('==================================================================')
s_idx = os.path.getsize('emp_with_index.csv') / 1024
s_no  = os.path.getsize('emp.csv') / 1024
print(f'CSV с индексом:  {s_idx:.0f} КБ')
print(f'CSV без индекса: {s_no:.0f} КБ')
print(f'Индекс добавил {(s_idx - s_no) / s_idx * 100:.1f}% веса')
print('------------------------------------------------------------------')
print('Подзадача 2.4 - Изучите параметры dtype, parse_dates, usecols\nпри чтении - они ускоряют загрузку')
print('==================================================================')
t0 = time.perf_counter(); df_a = pd.read_csv('emp.csv'); t_a = time.perf_counter() - t0
t0 = time.perf_counter()
df_b = pd.read_csv(
    'emp.csv',
    dtype={'id': 'int32', 'age': 'int32', 'is_active': 'bool'},
    parse_dates=['hiredate'],
    usecols=['id', 'name', 'age', 'salary', 'department', 'hiredate', 'is_active'],
)
t_b = time.perf_counter() - t0
print(f'Чтение без параметров: {t_a:.3f} с')
print(f'Чтение с параметрами:  {t_b:.3f} с')
print('------------------------------------------------------------------')
print('Типы после чтения с параметрами:')
print(df_b.dtypes.to_string())




print('\n\nПодзадача 3.1 - Создайте небольшой DataFrame с вложен. столбцом\n(например, список навыков сотрудника)')
print('==================================================================')
df_nested = pd.DataFrame({
    'id': [1, 2, 3, 4],
    'name': ['Анна', 'Борис', 'Вера', 'Глеб'],
    'skills': [['SQL', 'Python'], ['Excel'],
               ['SQL', 'Tableau', 'A/B-тесты'], ['Python', 'Docker', 'Git']],
})
print('Исходный DataFrame:')
print(df_nested.to_string())
print('------------------------------------------------------------------')
print('Подзадача 3.2 - Сохраните в JSON в разных ориентациях: records,\ncolumns, index, split')
print('==================================================================')
for orient in ['records', 'columns', 'index', 'split']:
    df_nested.to_json(f'nested_{orient}.json', orient=orient, force_ascii=False)
print('Сохранены 4 файла (records, columns, index, split)')
print('------------------------------------------------------------------')
print('Подзадача 3.3 - Сравните размеры и структуру файлов')
print('==================================================================')
print('Размеры JSON-файлов:')
for orient in ['records', 'columns', 'index', 'split']:
    print(f'     {orient:8s}: {os.path.getsize(f"nested_{orient}.json")} байт')
print('------------------------------------------------------------------')
print('Пример records:')
with open('nested_records.json', encoding='utf-8') as f:
    print(f.read()[:120], '...')
print('------------------------------------------------------------------')
print('Подзадача 3.4 - Прочитайте JSON обратно, примените json_normalize\nдля «разворачивания» вложенности')
print('==================================================================')
df_back = pd.read_json('nested_records.json')
flat = df_back.explode('skills').reset_index(drop=True)
print('explode() — навык в отдельной строке:')
print(flat.to_string())

df_dict = pd.DataFrame({
    'id': [1, 2], 'name': ['Анна', 'Борис'],
    'contacts': [{'phone': '+7-111', 'email': 'a@x.ru'},
                 {'phone': '+7-222', 'email': 'b@x.ru'}],
})
norm = pd.json_normalize(df_dict.to_dict(orient='records'))
print('json_normalize() — вложенный словарь развёрнут в столбцы:')
print(f'{list(norm.columns)}')
print('------------------------------------------------------------------')
print(norm.to_string())




print('Подзадача 4.1 - Сохраните основной DataFrame в Parquet с разными\nалгоритмами сжатия (snappy, gzip, brotli)')
print('==================================================================')
df.to_parquet('emp_snappy.parquet', compression='snappy', index=False)
df.to_parquet('emp_gzip.parquet',  compression='gzip',   index=False)
brotli_ok = True
try:
    df.to_parquet('emp_brotli.parquet', compression='brotli', index=False)
except Exception as e:
    brotli_ok = False
    print(f'brotli недоступен в этом окружении: {type(e).__name__}')
print('Сохранены emp_snappy.parquet, emp_gzip.parquet' + (', emp_brotli.parquet' if brotli_ok else ''))
print('------------------------------------------------------------------')
print('Подзадача 4.2 - Сравните размеры полученных файлов с CSV')
print('==================================================================')
s_csv = os.path.getsize('emp.csv') / 1024 / 1024
print(f'CSV: {s_csv:.2f} МБ')
for name, path in [('snappy', 'emp_snappy.parquet'), ('gzip', 'emp_gzip.parquet')] + \
                  ([('brotli', 'emp_brotli.parquet')] if brotli_ok else []):
    s = os.path.getsize(path) / 1024 / 1024
    print(f'Parquet ({name}): {s:.2f} МБ  (в {s_csv / s:.1f} раза меньше CSV)')
print('------------------------------------------------------------------')
print('Подзадача 4.3 - Сравните время чтения Parquet и CSV')
print('==================================================================')
t0 = time.perf_counter(); df_csv = pd.read_csv('emp.csv');
t_csv = time.perf_counter() - t0
t0 = time.perf_counter(); df_pq  = pd.read_parquet('emp_snappy.parquet');
t_pq = time.perf_counter() - t0
print(f'Чтение CSV:     {t_csv:.3f} с')
print(f'Чтение Parquet: {t_pq:.3f} с  (в {t_csv / t_pq:.1f} раза быстрее)')
print('------------------------------------------------------------------')
print('Подзадача 4.4 - Выборочное чтение столбцов (column pruning)')
print('==================================================================')
t0 = time.perf_counter()
df_two = pd.read_parquet('emp_snappy.parquet', columns=['id', 'salary'])
t_two = time.perf_counter() - t0
print(f'Полное чтение Parquet:        {t_pq:.3f} с, {df_pq.shape[1]} столбцов')
print(f'Только id и salary:           {t_two:.3f} с, {df_two.shape[1]} столбцов')
print('В CSV пришлось бы читать весь файл целиком - столбцы не выбираются')
print('------------------------------------------------------------------')
print('Подзадача 4.5 - Проверьте сохранение типов данных')
print('==================================================================')
print('Типы исходного DataFrame:')
print(df.dtypes.to_string())
print('------------------------------------------------------------------')
print('Типы после записи и чтения Parquet:')
print(df_pq.dtypes.to_string())
print('------------------------------------------------------------------')
same = (df.dtypes == df_pq.dtypes).all()
print(f'Все типы совпали: {same} - Parquet хранит типы, CSV нет')




import sqlite3
import pandas as pd
import os

conn = sqlite3.connect(':memory:')
agg = df.groupby('department', as_index=False).agg(
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max'),
    headcount=('id', 'count')
)
agg['avg_salary'] = agg['avg_salary'].round(2)

print('\n\nПодзадача 5.1 - Сохраните два DataFrame (например, df и агреги-\nрованный) в один HDF5-файл под разными ключами')
print('==================================================================')
df.to_sql('employees', conn, if_exists='replace', index=False)
agg.to_sql('departments', conn, if_exists='replace', index=False)
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table'", conn)
print("Созданные таблицы в БД:\n", tables.to_string(index=False))
print('------------------------------------------------------------------')
print('Подзадача 5.2 - Прочитайте только один из них по ключу')
print('==================================================================')
agg_read = pd.read_sql('SELECT * FROM departments', conn)
print(agg_read.to_string(index=False))
print('------------------------------------------------------------------')
print('Подзадача 5.3 - Сравните форматы fixed и table (последний поддер-\nживает запросы через where)')
print('==================================================================')
filtered_df = pd.read_sql('SELECT * FROM employees WHERE salary > 200000', conn)
print(f"Сотрудников с зарплатой > 200000: {len(filtered_df)}")
print('------------------------------------------------------------------')
print("Первые 3 строки:")
print(filtered_df.head(3)[['id', 'name', 'salary']].to_string(index=False))
print('------------------------------------------------------------------')
print('Подзадача 5.4 - Выполните запрос к таблице HDF5 без загрузки всего\nфайла в память')
print('==================================================================')
query = "SELECT department, avg_salary FROM departments WHERE avg_salary > ?"
result = pd.read_sql(query, conn, params=(100000,))
print("Отделы со средней зарплатой > 100000:")
print('------------------------------------------------------------------')
print(result.to_string(index=False))
print('------------------------------------------------------------------')
print('Подзадача 5.5 - Сравните размеры файлов HDF5 и CSV')
print('==================================================================')
db_file = 'emp.db'
if os.path.exists(db_file):
    os.remove(db_file)
    print(f"Старый {db_file} удален.")
conn.execute(f"VACUUM INTO '{db_file}'") 
sqlite_size = os.path.getsize(db_file) / 1024 / 1024

if not os.path.exists('emp.csv'):
    df.to_csv('emp.csv', index=False)
csv_size = os.path.getsize('emp.csv') / 1024 / 1024
print(f"Размер SQLite (emp.db): {sqlite_size:.2f} МБ")
print(f"Размер CSV (emp.csv):   {csv_size:.2f} МБ")
print(f"SQLite компактнее в {csv_size / sqlite_size:.1f} раза!")
conn.close()




print('\n\nПодзадача 6.1 - Программно соберите метрики: размер файла, вре-\nмя записи, время чтения для каждого формата')
print('==================================================================')
results = []
def measure(label, size, write_ms, read_ms):
    results.append({
        'format': label,
        'size_kb': round(size / 1024, 2),
        'write_ms': round(write_ms, 2),
        'read_ms': round(read_ms, 2)
    })

t0 = time.perf_counter()
df.to_csv('report.csv', index=False)
w_csv = (time.perf_counter() - t0) * 1000
t0 = time.perf_counter()
pd.read_csv('report.csv')
r_csv = (time.perf_counter() - t0) * 1000
measure('CSV', os.path.getsize('report.csv'), w_csv, r_csv)

t0 = time.perf_counter()
df.to_json('report.json', orient='records', date_format='iso')
w_json = (time.perf_counter() - t0) * 1000
t0 = time.perf_counter()
pd.read_json('report.json', orient='records')
r_json = (time.perf_counter() - t0) * 1000
measure('JSON', os.path.getsize('report.json'), w_json, r_json)

buf = io.BytesIO()
t0 = time.perf_counter()
df.to_parquet(buf, engine='pyarrow')
w_pq = (time.perf_counter() - t0) * 1000
t0 = time.perf_counter()
pd.read_parquet(buf)
r_pq = (time.perf_counter() - t0) * 1000
measure('Parquet', len(buf.getvalue()), w_pq, r_pq)

conn = sqlite3.connect(':memory:')
t0 = time.perf_counter()
df.to_sql('report', conn, if_exists='replace', index=False)
w_sql = (time.perf_counter() - t0) * 1000
t0 = time.perf_counter()
pd.read_sql('SELECT * FROM report', conn)
r_sql = (time.perf_counter() - t0) * 1000
measure('SQLite (в памяти)', 0, w_sql, r_sql)
report_df = pd.DataFrame(results).set_index('format')
print('------------------------------------------------------------------')
print('Подзадача 6.2 - Постройте итоговый DataFrame-отчёт')
print('==================================================================')
print(report_df.to_string())
conn.close()
print('------------------------------------------------------------------')
print('Подзадача 6.3 - Ответьте на вопросы: какой формат выбрать для ана-\nлитики? Для обмена данными? Для научных расчётов?')
print('==================================================================')
print("1. Для аналитики: Лучше всего подходит **Parquet**. Он самый ком-")
print("   пактный, читается быстрее всех, хранит типы данных (даты, bool)")
print("   и поддерживает колоночное чтение.")
print("2. Для обмена данными: **CSV** и **JSON**. CSV — универсальный стан-")
print("   дарт для Excel и баз данных. JSON — лучший выбор для веб-API и")
print("   вложенных структур.")
print("3. Для научных расчетов: **SQLite** (как альтернатива HDF5) или")
print("   **Parquet**. SQLite позволяет хранить множество таблиц в одном")
print("   файле, делать быстрые SQL-запросы без загрузки всего объема в")
print("   память, а также поддерживает транзакции.")
