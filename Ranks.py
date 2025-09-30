import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib

matplotlib.use('TkAgg')


class FactorAnalysisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Визначення пріоритетності факторів за методом ранжування")
        self.root.geometry("1000x700")

        self.num_factors = 0
        self.entries = {}
        self.results = {}

        self.create_interface()

    def create_interface(self):
        # Основний контейнер
        main_container = ttk.Frame(self.root, padding="10")
        main_container.pack(fill=tk.BOTH, expand=True)

        # Верхня панель - введення кількості факторів
        top_frame = ttk.LabelFrame(main_container, text="Налаштування", padding="10")
        top_frame.pack(fill=tk.X, pady=(0, 10))

        input_frame = ttk.Frame(top_frame)
        input_frame.pack()

        ttk.Label(input_frame, text="Кількість факторів:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)

        self.num_factors_entry = ttk.Entry(input_frame, font=("Arial", 12), width=10)
        self.num_factors_entry.pack(side=tk.LEFT, padx=5)

        create_table_button = ttk.Button(input_frame, text="Створити таблицю", command=self.create_table)
        create_table_button.pack(side=tk.LEFT, padx=5)

        calculate_button = ttk.Button(input_frame, text="Розрахувати", command=self.calculate_results)
        calculate_button.pack(side=tk.LEFT, padx=5)

        visualize_button = ttk.Button(input_frame, text="Візуалізувати пріоритетність факторів",
                                      command=self.show_visualization)
        visualize_button.pack(side=tk.LEFT, padx=5)

        # Прив'язуємо Enter до створення таблиці
        self.root.bind('<Return>', lambda event: self.create_table())

        # Створюємо PanedWindow для розділення таблиці та візуалізації
        paned_window = ttk.PanedWindow(main_container, orient=tk.VERTICAL)
        paned_window.pack(fill=tk.BOTH, expand=True)

        # Середня панель - таблиця
        self.table_frame = ttk.LabelFrame(paned_window, text="Розрахункові дані та ранжування факторів", padding="10")
        paned_window.add(self.table_frame, weight=1)

        # Нижня панель - візуалізація
        self.viz_frame = ttk.LabelFrame(paned_window, text="Візуалізація пріоритетності факторів", padding="10")
        paned_window.add(self.viz_frame, weight=1)

        # Початкове повідомлення
        self.create_initial_message()

        self.num_factors_entry.focus()

    def create_initial_message(self):
        # Повідомлення в таблиці
        initial_label = ttk.Label(self.table_frame, text="Введіть кількість факторів та натисніть 'Створити таблицю'",
                                  font=("Arial", 12), foreground="gray")
        initial_label.pack(pady=30)

        # Повідомлення у візуалізації
        viz_label = ttk.Label(self.viz_frame,
                              text="Після розрахунків натисніть 'Візуалізувати пріоритетність факторів'",
                              font=("Arial", 12), foreground="gray")
        viz_label.pack(pady=30)

    def create_table(self):
        try:
            self.num_factors = int(self.num_factors_entry.get())
            if self.num_factors <= 0:
                raise ValueError("Кількість факторів повинна бути більше 0")
        except ValueError as e:
            messagebox.showerror("Помилка", "Будь ласка, введіть правильне ціле число більше 0")
            return

        # Очищаємо таблицю
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        # Створюємо фрейм для таблиці з прокруткою
        table_container = ttk.Frame(self.table_frame)
        table_container.pack(fill=tk.BOTH, expand=True)

        canvas = tk.Canvas(table_container)
        scrollbar_v = ttk.Scrollbar(table_container, orient="vertical", command=canvas.yview)
        scrollbar_h = ttk.Scrollbar(table_container, orient="horizontal", command=canvas.xview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar_v.set, xscrollcommand=scrollbar_h.set)

        # Створюємо таблицю
        self.build_table(scrollable_frame)

        # Розміщуємо елементи у правильному порядку
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar_v.grid(row=0, column=1, sticky="ns")
        scrollbar_h.grid(row=1, column=0, sticky="ew")

        # Налаштовуємо розширення
        table_container.grid_rowconfigure(0, weight=1)
        table_container.grid_columnconfigure(0, weight=1)

        # Прив'язуємо прокрутку миші
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

    def bind_arrow_navigation(self, entry, row, col):
        """Прив'язуємо навігацію стрілочками до поля введення"""

        def on_key_press(event):
            if event.keysym == 'Up' and row > 1:
                # Переходимо до поля вище
                self.entries[row - 1][f'h{col}j'].focus()
                return "break"
            elif event.keysym == 'Down' and row < self.num_factors:
                # Переходимо до поля нижче
                self.entries[row + 1][f'h{col}j'].focus()
                return "break"
            elif event.keysym == 'Left' and col > 1:
                # Переходимо до поля ліворуч
                self.entries[row][f'h{col - 1}j'].focus()
                return "break"
            elif event.keysym == 'Right' and col < 4:
                # Переходимо до поля праворуч
                self.entries[row][f'h{col + 1}j'].focus()
                return "break"
            elif event.keysym == 'Tab':
                # Tab переходить до наступного поля
                if col < 4:
                    self.entries[row][f'h{col + 1}j'].focus()
                elif row < self.num_factors:
                    self.entries[row + 1]['h1j'].focus()
                return "break"
            elif event.keysym == 'Return':
                # Enter переходить до наступного рядка
                if row < self.num_factors:
                    self.entries[row + 1][f'h{col}j'].focus()
                return "break"

        entry.bind('<Key>', on_key_press)

    def build_table(self, parent):
        # Заголовки стовпців
        headers = ["Фактор", "h1j", "h2j", "h3j", "h4j", "X1j", "X2j", "X3j", "X4j", "XFj", "Ранг",
                   "Пріоритет"]

        # Створюємо заголовки
        for col, header in enumerate(headers):
            label = ttk.Label(parent, text=header, font=("Arial", 10, "bold"),
                              relief="solid", borderwidth=1, width=10, anchor="center")
            label.grid(row=0, column=col, sticky="nsew", padx=1, pady=1)

        # Створюємо рядки
        self.entries = {}
        for row in range(1, self.num_factors + 1):
            # Номер фактора (автоматично)
            factor_label = ttk.Label(parent, text=str(row), relief="solid", borderwidth=1, width=10, anchor="center")
            factor_label.grid(row=row, column=0, sticky="nsew", padx=1, pady=1)

            # Поля для введення h1j, h2j, h3j, h4j
            self.entries[row] = {}
            for col in range(1, 5):  # h1j, h2j, h3j, h4j
                entry = ttk.Entry(parent, width=10, justify="center")
                entry.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)
                self.entries[row][f'h{col}j'] = entry

                # Додаємо навігацію стрілочками
                self.bind_arrow_navigation(entry, row, col)

            # Поля для відображення результатів (X1j-X4j, XFj, ранг, пріоритет)
            for col in range(5, 12):
                result_label = ttk.Label(parent, text="", relief="solid", borderwidth=1, width=10,
                                         background="lightgray", anchor="center")
                result_label.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)

                if col == 5:
                    self.entries[row]['X1j_display'] = result_label
                elif col == 6:
                    self.entries[row]['X2j_display'] = result_label
                elif col == 7:
                    self.entries[row]['X3j_display'] = result_label
                elif col == 8:
                    self.entries[row]['X4j_display'] = result_label
                elif col == 9:
                    self.entries[row]['XFj_display'] = result_label
                elif col == 10:
                    self.entries[row]['rank_display'] = result_label
                elif col == 11:
                    self.entries[row]['priority_display'] = result_label

    def calculate_results(self):
        if not self.entries:
            messagebox.showwarning("Попередження", "Спочатку створіть таблицю!")
            return

        try:
            # Збираємо дані з полів введення
            factor_data = {}

            for row in range(1, self.num_factors + 1):
                factor_data[row] = {}
                for col in range(1, 5):
                    h_val = self.entries[row][f'h{col}j'].get()
                    if h_val == "":
                        h_val = 0
                    factor_data[row][f'h{col}j'] = int(h_val)

            # Розраховуємо X1j, X2j, X3j, X4j
            for row in range(1, self.num_factors + 1):
                factor_data[row]['X1j'] = factor_data[row]['h1j'] * 10
                factor_data[row]['X2j'] = factor_data[row]['h2j'] * 5
                factor_data[row]['X3j'] = factor_data[row]['h3j'] * (-10)
                factor_data[row]['X4j'] = factor_data[row]['h4j'] * (-5)

            # Знаходимо максимальну суму |X3j + X4j|
            max_abs_sum = 0
            for row in range(1, self.num_factors + 1):
                abs_sum = abs(factor_data[row]['X3j'] + factor_data[row]['X4j'])
                if abs_sum > max_abs_sum:
                    max_abs_sum = abs_sum

            # Розраховуємо XFj
            for row in range(1, self.num_factors + 1):
                factor_data[row]['XFj'] = (factor_data[row]['X1j'] +
                                           factor_data[row]['X2j'] +
                                           factor_data[row]['X3j'] +
                                           factor_data[row]['X4j'] +
                                           max_abs_sum)

            # Розраховуємо ранги (максимальне XFj = максимальний ранг)
            xfj_values = [factor_data[row]['XFj'] for row in range(1, self.num_factors + 1)]
            sorted_unique_values = sorted(list(set(xfj_values)))  # Сортуємо по зростанню

            for row in range(1, self.num_factors + 1):
                xfj_val = factor_data[row]['XFj']
                rank = sorted_unique_values.index(xfj_val) + 1  # Мінімальне значення = ранг 1
                factor_data[row]['rank'] = rank

            # Розраховуємо пріоритети (максимальний ранг = пріоритет 1)
            max_rank = max([factor_data[row]['rank'] for row in range(1, self.num_factors + 1)])
            for row in range(1, self.num_factors + 1):
                current_rank = factor_data[row]['rank']
                factor_data[row]['priority'] = max_rank - current_rank + 1

            # Оновлюємо відображення
            for row in range(1, self.num_factors + 1):
                self.entries[row]['X1j_display'].config(text=str(factor_data[row]['X1j']))
                self.entries[row]['X2j_display'].config(text=str(factor_data[row]['X2j']))
                self.entries[row]['X3j_display'].config(text=str(factor_data[row]['X3j']))
                self.entries[row]['X4j_display'].config(text=str(factor_data[row]['X4j']))
                self.entries[row]['XFj_display'].config(text=str(factor_data[row]['XFj']))
                self.entries[row]['rank_display'].config(text=str(factor_data[row]['rank']))
                self.entries[row]['priority_display'].config(text=str(factor_data[row]['priority']))

            # Зберігаємо результати для візуалізації
            self.results = factor_data

            messagebox.showinfo("Успіх", "Розрахунки виконано успішно!")

        except ValueError:
            messagebox.showerror("Помилка", "Будь ласка, введіть правильні цілі числа у всі поля")
        except Exception as e:
            messagebox.showerror("Помилка", f"Сталася помилка: {str(e)}")

    def show_visualization(self):
        if not self.results:
            messagebox.showwarning("Попередження", "Спочатку виконайте розрахунки!")
            return

        # Очищаємо панель візуалізації
        for widget in self.viz_frame.winfo_children():
            widget.destroy()

        # Динамічно налаштовуємо розмір фігури залежно від кількості факторів
        width = max(6, min(8, self.num_factors * 0.8 + 2))
        height = 3.2

        # Створюємо matplotlib фігуру
        fig, ax = plt.subplots(figsize=(width, height))

        # Підготовка даних для діаграми
        factors = list(range(1, self.num_factors + 1))
        priorities = [self.results[factor]['priority'] for factor in factors]

        # Створюємо вертикальну стовпчасту діаграму
        bars = ax.bar([f"Фактор {f}" for f in factors], priorities, color='skyblue', alpha=0.8)

        # Налаштування осей та заголовків
        ax.set_xlabel('Фактори', fontsize=9)
        ax.set_ylabel('Рівні пріоритетності', fontsize=9)
        ax.set_title('Пріоритетність факторів', fontsize=11, fontweight='bold')

        # Додаємо значення на вершини стовпців
        for bar, priority in zip(bars, priorities):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2., height + 0.05,
                    f'{priority}', ha='center', va='bottom', fontsize=8)

        # Налаштування сітки
        ax.grid(True, alpha=0.3, axis='y')
        ax.set_axisbelow(True)

        # Налаштування меж осі Y з додатковим простором зверху
        ax.set_ylim(0, max(priorities) + 0.5)

        # Налаштування підписів осей
        ax.tick_params(axis='x', labelsize=8)
        ax.tick_params(axis='y', labelsize=8)

        # Поворот підписів осі X тільки при великій кількості факторів
        if self.num_factors > 8:
            plt.xticks(rotation=30)
        elif self.num_factors > 5:
            plt.xticks(rotation=0)

        # Оптимізоване налаштування layout з додатковими відступами
        plt.subplots_adjust(left=0.1, right=0.95, top=0.9, bottom=0.15)

        # Вбудовуємо matplotlib в tkinter
        canvas = FigureCanvasTkAgg(fig, self.viz_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


def main():
    root = tk.Tk()
    app = FactorAnalysisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()