import cv2
import numpy as np
import os
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

class FaceReplacerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kitap Kapağı Yüz Değiştirici")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")

        self.book_image_path = None
        self.child_face_path = None

        self.setup_ui()

    def setup_ui(self):
        # Başlık
        title_label = tk.Label(self.root, text="Kitap Kapağı Yüz Değiştirici",
                               font=("Arial", 18, "bold"), fg="darkblue", bg="#f0f0f0")
        title_label.pack(pady=20)

        # Kitap resmi seçme butonu
        book_frame = tk.Frame(self.root, bg="#f0f0f0")
        book_frame.pack(pady=10)

        tk.Label(book_frame, text="Kitap Resmi:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT)
        self.book_btn = tk.Button(book_frame, text="📚 Kitap Seç",
                                  command=self.select_book_image,
                                  font=("Arial", 10), bg="#4CAF50", fg="white", padx=10)
        self.book_btn.pack(side=tk.LEFT, padx=10)
        self.book_label = tk.Label(book_frame, text="Seçili dosya yok", fg="gray", bg="#f0f0f0")
        self.book_label.pack(side=tk.LEFT)

        # Çocuk yüzü seçme butonu
        child_frame = tk.Frame(self.root, bg="#f0f0f0")
        child_frame.pack(pady=10)

        tk.Label(child_frame, text="Çocuk Yüzü:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT)
        self.child_btn = tk.Button(child_frame, text="👶 Yüz Seç",
                                   command=self.select_child_face,
                                   font=("Arial", 10), bg="#2196F3", fg="white", padx=10)
        self.child_btn.pack(side=tk.LEFT, padx=10)
        self.child_label = tk.Label(child_frame, text="Seçili dosya yok", fg="gray", bg="#f0f0f0")
        self.child_label.pack(side=tk.LEFT)

        # İşlem butonu
        self.process_btn = tk.Button(self.root, text="🚀 Yüzü Değiştir",
                                     command=self.process_images,
                                     font=("Arial", 12, "bold"),
                                     bg="#FF9800", fg="white", padx=20, pady=5,
                                     state=tk.DISABLED)
        self.process_btn.pack(pady=20)

        # Progress bar
        self.progress = ttk.Progressbar(self.root, mode='indeterminate', length=300)
        self.progress.pack(pady=10)

        # Görüntü önizleme alanı
        self.image_label = tk.Label(self.root, text="Önizleme burada görünecek",
                                    bg="#e0e0e0", relief="solid", borderwidth=1)
        self.image_label.pack(pady=20, padx=20, fill="both", expand=True)

        # Durum bilgisi
        self.status_label = tk.Label(self.root, text="Hazır", fg="green", bg="#f0f0f0", font=("Arial", 10))
        self.status_label.pack(pady=10)

    def select_book_image(self):
        file_path = filedialog.askopenfilename(
            title="Kitap resmini seçin",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            if self.check_image_valid(file_path):
                self.book_image_path = file_path
                self.book_label.config(text=os.path.basename(file_path))
                self.check_ready()
                self.show_image_preview(file_path, "kitap")
            else:
                messagebox.showerror("Hata", "Kitap resmi geçersiz veya bozuk!")

    def select_child_face(self):
        file_path = filedialog.askopenfilename(
            title="Çocuk yüz resmini seçin",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            if self.check_image_valid(file_path):
                self.child_face_path = file_path
                self.child_label.config(text=os.path.basename(file_path))
                self.check_ready()
                self.show_image_preview(file_path, "çocuk")
            else:
                messagebox.showerror("Hata", "Çocuk resmi geçersiz veya bozuk!")

    def check_image_valid(self, image_path):
        try:
            if not os.path.exists(image_path):
                print(f"❌ Fayl mövcud deyil: {image_path}")
                return False

            file_size = os.path.getsize(image_path)
            if file_size == 0:
                print(f"❌ Fayl boşdur: {image_path}")
                return False

            image = cv2.imread(image_path)
            if image is None:
                print(f"❌ OpenCV şəkli oxuya bilmir: {image_path}")
                return False

            h, w = image.shape[:2]
            if h == 0 or w == 0:
                print(f"❌ Şəkil ölçüsü sıfır: {image_path}")
                return False

            print(f"✅ Şəkil düzgündür: {image_path} - Ölçü: {w}x{h}")
            return True

        except Exception as e:
            print(f"❌ Şəkil yoxlanışı xətası: {e}")
            return False

    def show_image_preview(self, image_path, image_type):
        try:
            image = Image.open(image_path)
            image.thumbnail((300, 300), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo
        except Exception as e:
            print(f"Önizleme hatası: {e}")
            self.image_label.config(text=f"{image_type} önizleme yüklenemedi")

    def check_ready(self):
        if self.book_image_path and self.child_face_path:
            self.process_btn.config(state=tk.NORMAL)
            self.status_label.config(text="Hazır - Yüzü Değiştirebilirsiniz", fg="green")

    def detect_faces(self, image_path):
        try:
            print(f"Yüz tespiti başladı: {image_path}")
            image = cv2.imread(image_path)
            if image is None:
                return None, None

            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

            if face_cascade.empty():
                return None, None

            faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30, 30))
            print(f"Tapılan yüz sayısı: {len(faces)}")
            return faces, image

        except Exception as e:
            print(f"Yüz tespit hatası: {e}")
            return None, None

    def process_images(self):
        if not self.book_image_path or not self.child_face_path:
            messagebox.showerror("Hata", "Lütfen önce her iki resmi de seçin!")
            return

        self.progress.start()
        self.process_btn.config(state=tk.DISABLED)
        self.status_label.config(text="İşlem yapılıyor...", fg="blue")

        try:
            book_faces, book_img = self.detect_faces(self.book_image_path)
            if not book_faces:
                messagebox.showerror("Hata", "Kitap resminde yüz bulunamadı!")
                return

            child_faces, child_img = self.detect_faces(self.child_face_path)
            if not child_faces:
                messagebox.showerror("Hata", "Çocuk resminde yüz bulunamadı!")
                return

            book_x, book_y, book_w, book_h = book_faces[0]
            child_x, child_y, child_w, child_h = child_faces[0]

            child_face = child_img[child_y:child_y + child_h, child_x:child_x + child_w]
            child_face_resized = cv2.resize(child_face, (book_w, book_h))

            result_img = book_img.copy()
            result_img[book_y:book_y + book_h, book_x:book_x + book_w] = child_face_resized

            output_path = self.save_result(result_img)
            self.show_preview(output_path)

            messagebox.showinfo("Başarılı", f"Yüz değiştirme tamamlandı!\nKaydedildi: {output_path}")
            self.status_label.config(text="İşlem tamamlandı!", fg="green")

        except Exception as e:
            messagebox.showerror("Hata", f"İşlem sırasında hata oluştu: {str(e)}")
            self.status_label.config(text="Hata oluştu!", fg="red")
        finally:
            self.progress.stop()
            self.process_btn.config(state=tk.NORMAL)

    def save_result(self, image):
        try:
            output_dir = "output"
            if not os.path.exists(output_dir):
                os.makedirs(output_dir, exist_ok=True)

            base_name = os.path.splitext(os.path.basename(self.book_image_path))[0]
            output_path = os.path.join(output_dir, f"{base_name}_with_new_face.jpg")
            cv2.imwrite(output_path, image)
            return output_path
        except Exception as e:
            print(f"Kaydetme hatası: {e}")
            return None

    def show_preview(self, image_path):
        try:
            if image_path and os.path.exists(image_path):
                image = Image.open(image_path)
                image.thumbnail((400, 400), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                self.image_label.config(image=photo, text="")
                self.image_label.image = photo
        except Exception as e:
            self.image_label.config(text="Önizleme yüklenemedi")


def main():
    try:
        print(f"OpenCV versiyonu: {cv2.__version__}")
        root = tk.Tk()
        app = FaceReplacerApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Uygulama hatası: {e}")
        input("Devam etmek için bir tuşa basın...")


if __name__ == "__main__":
    main()

