import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Tk, Label, Button, filedialog, StringVar, OptionMenu, Entry

class DataVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Візуалізатор Даних")

        self.file_label = Label(root, text="Виберіть CSV файл:")
        self.file_label.pack()

        self.file_path_var = StringVar()
        self.file_entry = Entry(root, textvariable=self.file_path_var, width=40, state="disabled")
        self.file_entry.pack()

        self.browse_button = Button(root, text="Обрати файл", command=self.browse_file)
        self.browse_button.pack()

        self.column_label = Label(root, text="Виберіть стовпець для аналізу:")
        self.column_label.pack()

        self.column_var = StringVar()
        self.column_option_menu = OptionMenu(root, self.column_var, "")
        self.column_option_menu.pack()

        self.plot_type_label = Label(root, text="Виберіть тип графіка:")
        self.plot_type_label.pack()

        self.plot_type_var = StringVar()
        self.plot_type_var.set("Лінійний")
        self.plot_type_option_menu = OptionMenu(root, self.plot_type_var, "Лінійний", "Баровий", "Пироговий")
        self.plot_type_option_menu.pack()

        self.visualize_button = Button(root, text="Візуалізувати", command=self.visualize_data)
        self.visualize_button.pack()

    def browse_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        self.file_path_var.set(file_path)

        # Завантаження унікальних стовпців з CSV файлу для вибору
        if file_path:
            df = pd.read_csv(file_path)
            columns = df.columns.tolist()
            self.column_option_menu['menu'].delete(0, 'end')
            for column in columns:
                self.column_option_menu['menu'].add_command(label=column, command=lambda col=column: self.column_var.set(col))

    def visualize_data(self):
        file_path = self.file_path_var.get()
        selected_column = self.column_var.get()
        plot_type = self.plot_type_var.get()

        if file_path and selected_column:
            df = pd.read_csv(file_path)
            plt.figure(figsize=(8, 6))

            if plot_type == "Лінійний":
                plt.plot(df[selected_column])
            elif plot_type == "Баровий":
                plt.bar(df.index, df[selected_column])
            elif plot_type == "Пироговий":
                plt.pie(df[selected_column], labels=df.index, autopct="%1.1f%%")

            plt.title(f'{plot_type} графік для стовпця "{selected_column}"')
            plt.xlabel("Значення")
            plt.ylabel(selected_column)
            plt.show()

if __name__ == "__main__":
    root = Tk()
    app = DataVisualizer(root)
    root.mainloop()
