import customtkinter as ctk
import cv2
from PIL import Image
import multiprocessing
from ball_simulation import start_3d_simulation
from datetime import datetime
import os

class TrainingTab(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.save_folder = "recordings"
        if not os.path.exists(self.save_folder):
            os.makedirs(self.save_folder)

        self.video_writer = None
        self.is_recording = False

        self.cap = None
        self.is_running_camera = False
        self.simulation_process = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, fg_color="#2b2b2b", corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        ctk.CTkLabel(self.sidebar, text="Контроль положения", font=("Roboto", 20, "bold")).pack(pady=(30, 10))

        self.camera_frame = ctk.CTkFrame(self.sidebar, width=240, height=180, fg_color="black")
        self.camera_frame.pack(pady=10, padx=10)
        self.camera_frame.pack_propagate(False)

        self.video_label = ctk.CTkLabel(self.camera_frame, text="Камера\nвыключена", text_color="gray")
        self.video_label.place(relx=0.5, rely=0.5, anchor="center")

        self.btn_cam_toggle = ctk.CTkSwitch(self.sidebar, text="Включить камеру",
                                            command=self.toggle_camera, font=("Roboto", 14))
        self.btn_cam_toggle.pack(pady=20)


        self.btn_record = ctk.CTkButton(self.sidebar, text="Начать запись",
                                        command=self.toggle_recording,
                                        fg_color="#5D4037", hover_color="#4E342E",
                                        state="disabled") # неактивна, пока камера выключена
        self.btn_record.pack(pady=10)

        self.main_area = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        ctk.CTkLabel(self.main_area, text="Программа тренировок",
                     font=("Roboto", 32, "bold")).pack(anchor="w", pady=(10, 30))

        self.create_exercise_card(
            parent=self.main_area,
            title="Аккомодационная раскачка",
            description="Тренировка фокусировки с помощью динамического шара, меняющего цвет и форму.",
            color="#2E8B57",
            btn_text="ЗАПУСТИТЬ",
            btn_command=self.launch_3d_simulation
        )

        self.bind("<Destroy>", self.cleanup)

    def create_exercise_card(self, parent, title, description, color, btn_text, btn_command):
        card = ctk.CTkFrame(parent, fg_color=("#3a3a3a", "#333333"))
        card.pack(fill="x", pady=10)

        text_block = ctk.CTkFrame(card, fg_color="transparent")
        text_block.pack(side="left", fill="both", expand=True, padx=20, pady=15)

        ctk.CTkLabel(text_block, text=title, font=("Roboto", 20, "bold")).pack(anchor="w")
        ctk.CTkLabel(text_block, text=description, font=("Roboto", 14), justify="left", text_color="silver").pack(
            anchor="w", pady=5)

        ctk.CTkButton(card, text=btn_text, command=btn_command,
                      fg_color=color, hover_color=color,
                      font=("Roboto", 12, "bold"), height=40).pack(side="right", padx=20)

    def launch_3d_simulation(self):
        self.simulation_process = multiprocessing.Process(target=start_3d_simulation)
        self.simulation_process.start()

    def toggle_camera(self):
        if self.btn_cam_toggle.get() == 1:
            self.start_camera()
        else:
            self.stop_camera()

    def start_camera(self):
        if not self.is_running_camera:
            try:
                self.cap = cv2.VideoCapture(0)
                if not self.cap.isOpened(): raise IOError("No Cam")
                self.is_running_camera = True
                self.btn_record.configure(state="normal")
                self.video_label.configure(text="")
                self.update_video()
            except Exception:
                self.btn_cam_toggle.deselect()

    def stop_camera(self):
        if self.is_recording:
            self.toggle_recording()

        self.is_running_camera = False
        self.btn_record.configure(state="disabled")

        if self.cap:
            self.cap.release()

        self.video_label.configure(image=None, text="Камера\nвыключена")

    def toggle_recording(self): #кнопка записи
        if not self.is_recording:
            if not self.cap or not self.cap.isOpened():
                return

            width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = os.path.join(self.save_folder, f"video_{timestamp}.avi")

            #настройка кодека (XVID для .avi или mp4v для .mp4)
            fourcc = cv2.VideoWriter_fourcc(*'XVID')
            self.video_writer = cv2.VideoWriter(filename, fourcc, 20.0, (width, height))

            self.is_recording = True
            self.btn_record.configure(text="Остановить запись", fg_color="green", hover_color="darkgreen")
            print(f"Запись началась: {filename}")
        else:
            self.is_recording = False
            if self.video_writer:
                self.video_writer.release()
                self.video_writer = None

            self.btn_record.configure(text="Начать запись", fg_color="#D32F2F", hover_color="#B71C1C")
            print("Запись сохранена")

    def update_video(self):
        if self.is_running_camera and self.cap:
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.flip(frame, 1)

                if self.is_recording and self.video_writer:
                    self.video_writer.write(frame)

                img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

                img_resized = img.resize((240, 180))
                img_tk = ctk.CTkImage(light_image=img_resized, dark_image=img_resized, size=(240, 180))
                self.video_label.configure(image=img_tk)

            self.after(30, self.update_video)

    def cleanup(self, event):
        if self.is_recording and self.video_writer:
            self.video_writer.release()

        if self.simulation_process and self.simulation_process.is_alive():
            self.simulation_process.terminate()
        self.stop_camera()