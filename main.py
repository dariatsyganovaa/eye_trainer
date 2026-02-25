import customtkinter as ctk
from tabs.testing_tab import TestingTab
from tabs.diagnosis_tab import DiagnosisTab
from tabs.training_tab import TrainingTab

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class EyeHealthApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Система диагностики зрения")
        self.state('zoomed')
        self.bind("<Escape>", lambda event: self.destroy())

        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=20)

        self.tabview.add("Тестирование")
        self.tabview.add("Диагностика")
        self.tabview.add("Тренировка")

        self.tab_testing = TestingTab(master=self.tabview.tab("Тестирование"))
        self.tab_testing.pack(fill="both", expand=True)

        self.tab_diagnosis = DiagnosisTab(master=self.tabview.tab("Диагностика"))
        self.tab_diagnosis.pack(fill="both", expand=True)

        self.tab_training = TrainingTab(master=self.tabview.tab("Тренировка"))
        self.tab_training.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = EyeHealthApp()
    app.mainloop()