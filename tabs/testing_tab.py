import customtkinter as ctk

class TestingTab(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.main_area = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        ctk.CTkLabel(self.main_area, text="Меню тестирования зрения",
                     font=("Roboto", 32, "bold")).pack(anchor="w", pady=(10, 30))

        self.create_test_card(
            title="Полихроматические таблицы Рабкина",
            description="Классический метод диагностики дальтонизма. Определение цифр и фигур на цветном фоне.",
            color="#4682B4",
            command=lambda: self.show_stub("Таблицы Рабкина")
        )

        self.create_test_card(
            title="Тест Ишихары",
            description="Международный стандарт проверки цветового зрения. Серия пластин с точками.",
            color="#CD5C5C",
            command=lambda: self.show_stub("Тест Ишихары")
        )

        self.create_test_card(
            title="Тест Фарнсворта-Манселла",
            description="Глубокий анализ цветовосприятия. Необходимо расположить цветовые фишки в порядке плавного перехода оттенка.",
            color="#DAA520",
            command=lambda: self.show_stub("Тест Фарнсворта-Манселла")
        )

    def create_test_card(self, title, description, color, command):
        card = ctk.CTkFrame(self.main_area, fg_color=("#3a3a3a", "#333333"))
        card.pack(fill="x", pady=10)

        text_block = ctk.CTkFrame(card, fg_color="transparent")
        text_block.pack(side="left", fill="both", expand=True, padx=20, pady=15)

        ctk.CTkLabel(text_block, text=title, font=("Roboto", 20, "bold")).pack(anchor="w")
        ctk.CTkLabel(text_block, text=description, font=("Roboto", 14),
                     justify="left", text_color="silver").pack(anchor="w", pady=5)

        ctk.CTkButton(card, text="НАЧАТЬ", command=command,
                      fg_color="#707070", hover_color="#606060",
                      font=("Roboto", 12, "bold"), height=40).pack(side="right", padx=20)

    def show_stub(self, test_name):
        window = ctk.CTkToplevel(self)
        window.title(test_name)
        window.geometry("400x250")
        window.attributes("-topmost", True)

        ctk.CTkLabel(window, text=f"Запуск модуля:\n{test_name}",
                     font=("Roboto", 20, "bold")).pack(pady=(40, 20))

        ctk.CTkLabel(window, text="Этот функционал находится\nв стадии разработки.",
                     text_color="gray", font=("Roboto", 14)).pack(pady=10)