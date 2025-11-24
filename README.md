# QR Code Generator with Logo & Custom Color

A simple, modern, and user-friendly **QR Code Generator** built with Python using `tkinter`, `qrcode`, and `Pillow (PIL)`. This tool allows you to:

- Generate QR codes from any text or URL
- Customize the QR code color
- Add a custom logo/image in the center (optional)
- Preview the QR code instantly
- Save the final QR code as a PNG file

![Preview](preview.png)
*(Example screenshot of the app in action)*

---

### Features

- Clean and intuitive GUI using `tkinter`
- Real-time QR code preview
- Custom foreground color selection
- Optional logo embedding (with proper transparency support)
- Resizable logo placement in the center
- Save generated QR code as high-quality PNG
- Pre-filled default URL for quick testing

---

### Screenshots

<img src="screenshots/app.png" width="400" alt="QR Code Generator GUI">

---

### Requirements

- Python 3.6 or higher
- Required packages:
  ```bash
  pip install qrcode[pil] pillow