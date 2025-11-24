import qrcode
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk, colorchooser, filedialog, messagebox

def generate():
    text = entry.get().strip()
    if not text:
        return
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color=color, back_color="white").resize((300,300))
    if logopath:
        logo = Image.open(logopath).resize((80,80))
        pos = ((img.size[0]-logo.size[0])//2, (img.size[1]-logo.size[1])//2)
        img.paste(logo, pos, logo)
    photo = ImageTk.PhotoImage(img)
    label.config(image=photo)
    label.image = photo
    savebtn.config(state="normal")

def choosecolor():
    global color
    color = colorchooser.askcolor()[1] or "black"

def uploadlogo():
    global logopath
    logopath = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])

def save():
    path = filedialog.asksaveasfilename(defaultextension=".png")
    if path:
        label.image.save(path)
        messagebox.showinfo("Saved", "QR code saved!")

root = tk.Tk()
root.title("QR Code Generator")
root.geometry("500x650")
color = "black"
logopath = None

tk.Label(root, text="QR Code Generator", font=("Arial", 24, "bold")).pack(pady=20)
entry = ttk.Entry(root, width=50, font=("Arial", 12))
entry.pack(pady=10)
entry.insert(0, "https://github.com")

ttk.Button(root, text="Choose Color", command=choosecolor).pack(pady=5)
ttk.Button(root, text="Add Logo (optional)", command=uploadlogo).pack(pady=5)
ttk.Button(root, text="Generate QR", command=generate).pack(pady=15)

label = tk.Label(root)
label.pack(pady=10)

savebtn = ttk.Button(root, text="Save QR Code", command=save, state="disabled")
savebtn.pack(pady=5)

root.mainloop()