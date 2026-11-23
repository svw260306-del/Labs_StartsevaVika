import pandas as pd
import numpy as np

# ---------- ТЕСТОВЫЕ ДАННЫЕ ----------
data = {
    'name': ['Анна', 'Борис', 'Виктория', 'Глеб', 'Дарья', 'Егор', 'Жанна', 'Захар', 'Ирина', 'Кирилл', 'Лена', 'Максим'],
    'department': ['IT', 'IT', 'HR', 'IT', 'Sales', 'HR', 'Sales', 'IT', 'Sales', 'HR', 'IT', 'Sales'],
    'salary': [85000, 92000, 50000, 78000, np.nan, 52000, 61000, 120000, 58000, 48000, 73000, 64000],
    'bonus': [10000, np.nan, 5000, 15000, 8000, np.nan, 3000, 25000, 4000, 2000, 9000, np.nan],
    'hire_date': ['2021-03-15', '2020-07-01', '2022-01-10', '2019-11-20', '2023-02-28', '2021-08-05', '2020-04-12', '2018-06-30', '2022-09-17', '2023-05-21', '2021-01-15', '2019-02-14']
}
df = pd.DataFrame(data)

# ---------- ЗАДАЧА 1 ----------
s = pd.Series([10, 25, 33, 47, 52], index=['a', 'b', 'c', 'd', 'e'])
print('Подзадача 1.1 - Создайте Series из списка чисел с произвольным индексом:')
print(s)
print('\nПодзадача 1.2 - Создайте DataFrame из словаря:')
print(df)
print('\nПодзадача 1.3 - Выведите первые и последние строки, информацию о типах данных, статистику\nПервые строки:')
print(df.head())
print('\nПоследние строки:')
print(df.tail())
print('\nТипы данных:')
print(df.dtypes)
print('\nСтатистика:')
print(df.describe())

# ---------- ЗАДАЧА 2 ----------
print('\nПодзадача 2.1 - Выберите столбец name и salary для сотрудников из IT:')
print(df.loc[df['department'] == 'IT', ['name', 'salary']])
print('\n2.2 - Используя iloc, выведите первые 3 строки и первые 2 столбца:')
print(df.iloc[:3, :2])
print('\nПодзадача 2.3 - Отфильтруйте сотрудников с зарплатой выше 70000:')
print(df[df['salary'] > 70000])
df['total_comp'] = df['salary'] + df['bonus'].fillna(0)
print('\nПодзадача 2.4 - Создайте новый столбец total_comp = salary + bonus (пропуски в bonus считать нулём):')
print(df)
df = df.drop(columns='hire_date')
print('\nПодзадача 2.5 - Удалите столбец hire_date:')
print(df.head())

# ---------- ЗАДАЧА 3 ----------
print('\nПодзадача 3.1 - Подсчитайте количество пропусков в каждом столбце:')
print(df.isna().sum())
df['salary'] = df.groupby('department')['salary'].transform(
    lambda x: x.fillna(x.mean())
)
print('\nПодзадача 3.2 - Заполните пропуски в salary средним значением по отделу:')
print(df)
df['bonus'] = df['bonus'].fillna(0)
print('\nПодзадача 3.3 - Заполните пропуски в bonus нулём:')
print(df)
df = df.dropna(subset=['salary'])
print('\nПодзадача 3.4 - Удалите строки, где salary всё ещё пропущен (если остались):')
print(df)

# ---------- ЗАДАЧА 4 ----------
print('\nПодзадача 4.1 - Найдите среднюю зарплату по каждому отделу:')
print(df.groupby('department')['salary'].mean())
print('\nПодзадача 4.2 - Для каждого отдела вычислите: среднюю зарплату, максимальный бонус, количество сотрудников:')
print(df.groupby('department').agg(
    mean_salary=('salary', 'mean'),
    max_bonus=('bonus', 'max'),
    n_employees=('name', 'count')
))
pivot = df.pivot_table(index='department', values='salary', aggfunc='mean')
print('\nПодзадачи 4.3 - Создайте сводную таблицу: индекс - отдел, значения - средняя зарплата; 4.4 - Отсортируйте отделы по средней зарплате по убыванию:')
print(pivot.sort_values('salary', ascending=False))

# ---------- ЗАДАЧА 5 ----------
managers = pd.DataFrame({
    'department': ['IT', 'HR', 'Sales', 'Marketing'],
    'manager': ['Смирнов', 'Орлова', 'Волков', 'Петрова']
})
print('\nПодзадача 5.1 - Создайте DataFrame managers с отделами и руководителями :')
print(managers)
# 5.2 Объедините df с managers по столбцу department (left join)
df_merged = df.merge(managers, on='department', how='left')
print('\nПодзадача 5.2 - Объедините df с managers по столбцу department (left join) :')
print(df_merged)
# 5.3 Создайте новую строку с данными о сотруднике и добавьте её к df через concat
new_row = pd.DataFrame([{
    'name': 'Павел', 'department': 'IT', 'salary': 90000,
    'bonus': 10000, 'total_comp': 100000
}])
df_ext = pd.concat([df, new_row], ignore_index=True)
print('\nПодзадача 5.3 - Создайте новую строку с данными о сотруднике и добавьте её к df через concat :')
print(df_ext.tail(3))
# 5.4 Сбросьте индекс после объединения
df_ext = df_ext.reset_index(drop=True)
print('\nПодзадача 5.4 - Сбросьте индекс после объединения:')
print(df_ext.tail(3))

# ---------- ЗАДАЧА 6 ----------
print('\nПодзадача 6.1 - Найдите топ-3 сотрудников по общей компенсации (total_comp):')
print(df_ext.nlargest(3, 'total_comp'))
print('\nПодзадача 6.2 -Выведите среднюю зарплату и средний бонус по отделам в одном DataFrame :')
print(df_ext.groupby('department')[['salary', 'bonus']].mean())
print('\nПодзадача 6.3 - Для каждого отдела определите долю сотрудников с зарплатой выше 75000:')
print(df_ext.groupby('department')['salary'].apply(lambda x: (x > 75000).mean()))
