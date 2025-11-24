Project Report: A Python-Based QR Code Generation Utility

Author: Eshaan Dogra

## 1. Abstract & Project Objective

This report details the design, implementation, and functionality of a standalone desktop application for the generation of customized Quick Response (QR) codes. As QR codes become increasingly integral for information exchange, the need for accessible tools to create them is paramount. The primary objective of this project was to develop a robust yet intuitive GUI application using Python. The system is designed to not only generate standards-compliant QR codes from user-provided data strings but also to offer value-added customization, including color selection and the embedding of a central logo, without compromising the code's scannability.

## 2. System Architecture & Technologies

The application is built on Python 3 and integrates several key libraries to manage the GUI, code generation logic, and image processing.

GUI (Graphical User Interface): The Tkinter library, Python's standard GUI toolkit, was selected for its cross-platform compatibility and lightweight nature. It manages the application's event loop and all user-facing components, including the input forms, buttons, and the image display canvas.

QR Code Engine: The qrcode (v7.4.2) library serves as the core engine. It was chosen for its comprehensive implementation of the QR code standard. A critical implementation detail is the explicit use of ERROR_CORRECT_H (High) error correction. This highest level of correction allows up to 30% of the QR code's data to be obscured or damaged, which is a necessary prerequisite for embedding a logo in the center without rendering the code unreadable.

Image Processing & Compositing: The Pillow library (PIL) is utilized for all bitmap manipulation. Its role is twofold:

It renders the QR code data from the qrcode library into a manipulable Image object.

It handles the logo-embedding feature. This involves opening the user-selected logo, resizing it using the Image.LANCZOS antialiasing filter to maintain quality, and performing an alpha-channel composite. The logo's own alpha channel is used as the mask for the Image.paste() method, ensuring a clean, non-rectangular overlay.

## 3. Implementation & Core Features

The application's functionality is partitioned into distinct modules:

Data Input & Generation: The user's input string is retrieved from the ttk.Entry widget. This data is fed into a qrcode.QRCode object configured with the high error correction. The make_image() method is then called, passing the user-selected fill_color from the colorchooser dialog.

Logo Embedding Logic: When a logo path is provided, the generate() function opens it as a Pillow Image object. The logo is resized to a fixed pixel dimension (80x80) to maintain a consistent size relative to the final QR code. Its position is calculated to be the geometric center of the 300x300 QR code.

Stateful GUI Management: The application's GUI is state-aware. The "Save" button (ttk.Button) remains in a disabled state by default. It is only transitioned to a normal state upon the successful completion of the generate() function. This prevents runtime errors from users attempting to save a non-existent image.

Image Persistence: The save() function utilizes filedialog.asksaveasfilename to procure a valid file path and extension from the user. Crucially, it saves the img_to_save (the master Pillow Image object) rather than the PhotoImage object, which is merely a Tkinter-specific reference. This allows for saving in standard formats like PNG and JPEG.

## 4. Technical Challenges & Outcomes

This project provided practical insight into several key computer science concepts:

Event-Driven Programming: The entire application operates on an event-driven model, where functions are executed asynchronously in response to user actions (e.g., button clicks).

Alpha Compositing: Implementing the logo feature required a non-trivial understanding of how digital images are layered. Using the logo's alpha channel as a mask was a key technique to avoid simple rectangular pasting and achieve a professional aesthetic.

Library Interoperability: A primary challenge was managing the data flow between libraries that use different object types. This involved converting the qrcode data to a Pillow image, and subsequently converting that Pillow image into a PhotoImage object for display in Tkinter, all while retaining the original Pillow object for the save functionality.

 ## 5. Conclusion & Future Work

The project successfully demonstrates a complete development cycle, from initial objective to a functional, user-friendly desktop application. It effectively integrates GUI programming, image processing, and a third-party data-encoding library.

Potential enhancements for future iterations include:

Batch Generation: Allowing users to import a CSV file to generate multiple QR codes at once.

Vector Output: Adding support for saving QR codes as SVG or EPS files for scalable, print-quality media.

Dynamic Sizing: Implementing logic to dynamically calculate the optimal logo size based on the QR code's version and data density, rather than using a fixed 80x80 dimension.