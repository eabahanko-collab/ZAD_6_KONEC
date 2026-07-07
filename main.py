import cv2
import numpy as np
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

#ЗАД 2 Класс ImageProcessor
class ImageProcessor:

    def __init__(self, image):
        if isinstance(image, str):
            self._image = cv2.imread(image)
            if self._image is None:
                raise ValueError("Не удалось загрузить изображение.")
        else:
            self._image = image.copy()

    def to_grayscale(self):
        if self._image is None:
            raise ValueError("Изображение не загружено.")
        if len(self._image.shape) == 2:
            return self._image.copy()
        return cv2.cvtColor(self._image, cv2.COLOR_BGR2GRAY)

    def get_original(self):
        return self._image.copy()


# ВСПМГТЛНЫЕ ФУНКЦИИ

# Задача 1
def process_canny_variable(img_bgr, low_threshold):
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 1.4)
    upper = low_threshold * 3
    edges = cv2.Canny(blurred, low_threshold, upper)
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return edges, len(contours)

# Задача 3
def process_canny_fixed(img_bgr, low_threshold):
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 1.4)
    # Верхний порог жёстко 200, как в задании
    edges = cv2.Canny(blurred, low_threshold, 200)
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    # Рисуем контуры на копии исходного изображения для наглядности
    img_with_contours = img_bgr.copy()
    cv2.drawContours(img_with_contours, contours, -1, (0, 255, 0), 2)
    return edges, img_with_contours, len(contours)


# GUI
def build_gui():
    root = Tk()
    root.title("Задачи 1, 2, 3: Кэнни, ООП, Конвейер")
    root.geometry("900x750")

    # Путь к  фото
    IMAGE_PATH = "C:/Users/lblgn/PycharmProjects/PythonProject3/.venv/poto.jpg"

    #  фото
    try:
        img_bgr = cv2.imread(IMAGE_PATH)
        if img_bgr is None:
            raise FileNotFoundError
    except:
        #  если фото нет
        img_bgr = np.ones((400, 400, 3), dtype=np.uint8) * 255
        cv2.circle(img_bgr, (200, 200), 100, (0, 0, 0), 2)
        print("Фото не найдено")

    # Создаём объект класса ImageProcessor (Задача 2)
    processor = ImageProcessor(img_bgr)

    # вкладки
    notebook = ttk.Notebook(root)
    notebook.pack(fill='both', expand=True, padx=10, pady=10)

    # ВКЛДКА 1 Задача 1
    tab1 = Frame(notebook)
    notebook.add(tab1, text="Задача 1: Кэнни")

    img_label_tab1 = Label(tab1)
    img_label_tab1.pack(pady=10)

    contour_label_tab1 = Label(tab1, text="Контуров: 0", font=("Arial", 14))
    contour_label_tab1.pack(pady=5)

    slider_frame1 = Frame(tab1)
    slider_frame1.pack(pady=10)
    Label(slider_frame1, text="Нижний порог:", font=("Arial", 12)).pack(side=LEFT, padx=5)
    slider1 = Scale(slider_frame1, from_=10, to=150, orient=HORIZONTAL, length=300)
    slider1.set(50)
    slider1.pack(side=LEFT, padx=5)

    def update_tab1(val):
        low = int(val)
        edges, cnt = process_canny_variable(img_bgr, low)
        contour_label_tab1.config(text=f"Контуров: {cnt}")
        edges_rgb = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
        img_pil = Image.fromarray(edges_rgb)
        img_tk = ImageTk.PhotoImage(img_pil)
        img_label_tab1.config(image=img_tk)
        img_label_tab1.image = img_tk

    slider1.bind("<Motion>", lambda e: update_tab1(slider1.get()))
    update_tab1(50)

    # ВКЛДКА 2 Задача 2
    tab2 = Frame(notebook)
    notebook.add(tab2, text="Задача 2: Оттенки")

    img_label_tab2 = Label(tab2)
    img_label_tab2.pack(pady=10)

    def convert_to_gray():
        gray = processor.to_grayscale()
        gray_rgb = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
        img_pil = Image.fromarray(gray_rgb)
        img_tk = ImageTk.PhotoImage(img_pil)
        img_label_tab2.config(image=img_tk)
        img_label_tab2.image = img_tk

    btn_gray = Button(tab2, text="Перевести в оттенки серого", command=convert_to_gray, font=("Arial", 12))
    btn_gray.pack(pady=10)

    def show_original_tab2():
        orig = processor.get_original()
        orig_rgb = cv2.cvtColor(orig, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(orig_rgb)
        img_tk = ImageTk.PhotoImage(img_pil)
        img_label_tab2.config(image=img_tk)
        img_label_tab2.image = img_tk

    show_original_tab2()

    # ВКЛДКА 3 Задача 3
    tab3 = Frame(notebook)
    notebook.add(tab3, text="Задача 3: Конвейер")

    # Canny и контуры на оригинале
    frame_images = Frame(tab3)
    frame_images.pack(pady=10)

    img_label_canny = Label(frame_images, text="Canny")
    img_label_canny.grid(row=0, column=0, padx=10)
    img_label_contours = Label(frame_images, text="Контуры на оригинале")
    img_label_contours.grid(row=0, column=1, padx=10)

    canny_display = Label(frame_images)
    canny_display.grid(row=1, column=0, padx=10)
    contours_display = Label(frame_images)
    contours_display.grid(row=1, column=1, padx=10)

    contour_label_tab3 = Label(tab3, text="Контуров: 0", font=("Arial", 14))
    contour_label_tab3.pack(pady=5)

    slider_frame3 = Frame(tab3)
    slider_frame3.pack(pady=10)
    Label(slider_frame3, text="Нижний порог:", font=("Arial", 12)).pack(side=LEFT, padx=5)
    slider3 = Scale(slider_frame3, from_=10, to=150, orient=HORIZONTAL, length=300)
    slider3.set(50)
    slider3.pack(side=LEFT, padx=5)

    def update_tab3(val):
        low = int(val)
        edges, img_with_contours, cnt = process_canny_fixed(img_bgr, low)
        contour_label_tab3.config(text=f"Контуров: {cnt}")

        # Показываем Canny
        edges_rgb = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
        img_pil_canny = Image.fromarray(edges_rgb)
        img_tk_canny = ImageTk.PhotoImage(img_pil_canny)
        canny_display.config(image=img_tk_canny)
        canny_display.image = img_tk_canny

        # Показываем контуры на оригинале
        img_with_contours_rgb = cv2.cvtColor(img_with_contours, cv2.COLOR_BGR2RGB)
        img_pil_cont = Image.fromarray(img_with_contours_rgb)
        img_tk_cont = ImageTk.PhotoImage(img_pil_cont)
        contours_display.config(image=img_tk_cont)
        contours_display.image = img_tk_cont

    slider3.bind("<Motion>", lambda e: update_tab3(slider3.get()))
    update_tab3(50)

    # Запуск главного цикла
    root.mainloop()


if __name__ == "__main__":
    build_gui()