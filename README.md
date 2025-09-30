# factor-analysis-app

# Визначення пріоритетності факторів за методом ранжування

Цей застосунок дозволяє визначати пріоритетність факторів за методом ранжування з використанням інтерфейсу на базі Tkinter. Користувач може ввести кількість факторів, внести дані, отримати результати розрахунків і побачити їхню візуалізацію.

## Особливості

- Введення кількості факторів
- Таблиця для ручного введення даних
- Автоматичний розрахунок показників (X1j, X2j, X3j, X4j, XFj, ранг, пріоритет)
- Візуалізація результатів у вигляді стовпчастої діаграми
- Зручна навігація по таблиці (стрілки, Tab, Enter)

## Використання

1. Запустіть файл `Ranks.py`:
    ```bash
    python Ranks.py
    ```
2. Введіть кількість факторів та натисніть "Створити таблицю".
3. Внесіть необхідні дані у таблицю.
4. Натисніть "Розрахувати", щоб отримати результати.
5. Для перегляду діаграми натисніть "Візуалізувати пріоритетність факторів".

## Вимоги

- Python 3.x
- Бібліотеки: `tkinter`, `matplotlib`

## Встановлення залежностей

Tkinter зазвичай входить до стандартної бібліотеки Python. Для matplotlib:
```bash
pip install matplotlib
```

## Ліцензія

Цей проєкт розповсюджується під MIT ліцензією.

---

# Factor Prioritization by Ranking Method

This app determines the prioritization of factors using the ranking method with a Tkinter-based GUI. Users can input the number of factors, enter data, calculate results, and visualize them.

## Features

- Enter the number of factors
- Table for manual data entry
- Automatic calculation of indicators (X1j, X2j, X3j, X4j, XFj, rank, priority)
- Visualization as a bar chart
- Convenient navigation in the table (arrows, Tab, Enter)

## Usage

1. Run the `Ranks.py` file:
    ```bash
    python Ranks.py
    ```
2. Enter the number of factors and click "Створити таблицю" ("Create Table").
3. Fill in the necessary data in the table.
4. Click "Розрахувати" ("Calculate") to get the results.
5. Click "Візуалізувати пріоритетність факторів" ("Visualize factor priorities") to view the chart.

## Requirements

- Python 3.x
- Libraries: `tkinter`, `matplotlib`

## Install dependencies

Tkinter is usually included in Python. For matplotlib:
```bash
pip install matplotlib
```

## License

This project is distributed under the MIT License.
