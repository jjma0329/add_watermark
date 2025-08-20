import tkinter as tk
from PIL import Image, ImageDraw, ImageFont, ImageTk
from tkinter import filedialog

edit_img = None
original_img = None

window = tk.Tk()
window.title('Watermark App')
window.minsize(width=800, height=600)

label1 = tk.Label(text='Please upload an image', font=('Arial', 24))
label1.grid(column=1, row=0)

def select_image():
    global edit_img, original_img

    file = filedialog.askopenfilename(
        title='Select an image',
        filetypes=[("Image Files", ("*.png", "*.jpg", "*.jpeg", "*.gif"))],
        defaultextension=".png"
    )

    if file:
        img_file = Image.open(file)
        img_file.thumbnail((600, 400))
        original_img = img_file.copy()

        edit_img = ImageTk.PhotoImage(img_file)
        img_label.config(image=edit_img)
        img_label.image = edit_img
        warning_label.config(text="")

def add_watermark_text():
    global edit_img, original_img

    if original_img is None:
        warning_label.config(text="No image selected!", fg="red")
        return

    text_input = input_entry.get().strip()
    if not text_input:
        warning_label.config(text="Please enter a watermark text!", fg="red")
        return

    image = original_img.copy()
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    x, y = image.width // 2, image.height // 2
    draw.text((x, y), text_input, font=font, fill=(255, 255, 255, 128), anchor="mm")

    edit_img = ImageTk.PhotoImage(image)
    img_label.config(image=edit_img)
    img_label.image = edit_img
    warning_label.config(text="Watermark added!", fg="green")

def save_image():
    if original_img is None:
        warning_label.config(text="No image selected to save!", fg="red")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Files", "*.png"), ("JPEG Files", "*.jpg"), ("All Files", "*.*")]
    )

    if file_path:
        edit_img.save(file_path)
        warning_label.config(text="Image saved successfully!", fg="green")

select_button = tk.Button(text='Select an Image', command=select_image)
select_button.grid(column=0, row=1)

add_watermark_text_button = tk.Button(text='Add Watermark', command=add_watermark_text)
add_watermark_text_button.grid(column=1, row=1)

save_button = tk.Button(text='Save Image', command=save_image)
save_button.grid(column=2, row=1)

input_entry = tk.Entry()
input_entry.grid(column=1, row=2)

img_label = tk.Label()
img_label.grid(column=1, row=3)

warning_label = tk.Label(fg="red")
warning_label.grid(column=1, row=4)

window.mainloop()
