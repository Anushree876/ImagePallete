
from tkinter import filedialog
import PIL.Image as pil_image
from colorthief import ColorThief
from PIL import Image, ImageTk
from tkinter import *

BACKGROUND="#D7D3BF"
FONT=("Trebuchet MS",15,"normal")
image_pil=None
palette=None
file_path=None
def open_image_file():
    global image_pil,file_path
    file_path=filedialog.askopenfilename(
        title="Select the image",
        filetypes=[("Image files","*.jpg *.jpeg *.png *.bmp *.gif")]
    )
    if file_path:
        image_pil=pil_image.open(file_path)
        max_size=(300,200)
        image_pil.thumbnail(max_size)
        base=image_pil.copy()
        image_preview=ImageTk.PhotoImage(base)
        img_label.config(image=image_preview,padx=10,pady=10)
        img_label.image=image_preview
        palette_generator()

    else:
        return
def copy(color,y):
    window.clipboard_clear()
    window.clipboard_append(color)
    window.update()

    copied_label=Label(window,text="Copied!",font=("Trebuchet MS",10,"normal"),bg=BACKGROUND)
    copied_label.grid(row=6,column=y)
    copied_label.after(1500,copied_label.destroy)

def palette_generator():
    global image_pil,palette,file_path
    ct = ColorThief(file_path)
    palette = ct.get_palette(color_count=5)
    print(palette)

    x = 4
    y = 0
    for color in palette:
        color_img = pil_image.new("RGB", (50, 50), color)
        color_image_tk = ImageTk.PhotoImage(color_img)
        color_label = Label(window, image=color_image_tk,padx=5,pady=5)
        color_label.image=color_image_tk
        color_label.grid(row=x, column=y)
        color_code=Button(window,text=color,relief='flat',font=FONT,bg=BACKGROUND,command=lambda c=color, i=y: copy(c,i),padx=5,pady=5)
        color_code.grid(row=5,column=y)
        y += 1



window=Tk()
window.title("Palette")
window.config(padx=10,pady=10,bg=BACKGROUND)
window.geometry("700x600")

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)
window.grid_columnconfigure(3, weight=1)
window.grid_columnconfigure(4, weight=1)

canvas=Canvas(height=150,width=250,bg=BACKGROUND,highlightthickness=0)
logo=PhotoImage(file="watercolors (1).png")
canvas.create_image(125,75,image=logo)
canvas.grid(row=0,column=0,columnspan=5)

button=Button(text="Upload Image 📤",command=open_image_file,font=FONT,bg=BACKGROUND)
button.grid(row=1,column=2,pady=10)
img_label=Label(window,font=FONT,bg=BACKGROUND)
img_label.grid(row=2,column=2)



window.mainloop()

