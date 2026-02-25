import customtkinter as ctk

class DiagnosisTab(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.main_area = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        ctk.CTkLabel(self.main_area, text="Диагностика заболеваний глаз",
                     font=("Roboto", 32, "bold")).pack(anchor="w", pady=(10, 30))

        self.create_info_card(
            title="Ожидание данных для анализа",
            description="Здесь будут отображаться результаты, полученные во вкладках 'Тестирование' и 'Тренировка'.",
            note="Для получения заключения начните тестирование или выполните тренировочную программу.",
            color="#FFC107"
        )

    def create_info_card(self, title, description, note, color):
        card = ctk.CTkFrame(self.main_area, fg_color=("#3a3a3a", "#333333"))
        card.pack(fill="x", pady=20, padx=20)

        text_block = ctk.CTkFrame(card, fg_color="transparent")
        text_block.pack(side="left", fill="both", expand=True, padx=20, pady=15)

        ctk.CTkLabel(text_block, text=title, font=("Roboto", 24, "bold"), text_color="silver").pack(anchor="w")

        ctk.CTkLabel(text_block, text=description, font=("Roboto", 16),
                     justify="left", text_color="silver").pack(anchor="w", pady=(10, 5))

        ctk.CTkLabel(text_block, text=note, font=("Roboto", 14, "italic"),
                     justify="left", text_color="gray").pack(anchor="w")