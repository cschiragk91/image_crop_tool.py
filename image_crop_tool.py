import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageOps


# -------- PROCESS IMAGE --------
def process_image(image_path):

    try:

        img = Image.open(image_path)

        # Convert to RGB
        img = img.convert("RGB")

        # Smart crop + resize
        img = ImageOps.fit(
            img,
            (200, 230),
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.5)
        )

        # Save with 150 DPI
        img.save(
            image_path,
            dpi=(150, 150),
            quality=95
        )

        return True

    except Exception:
        return False


# -------- PROCESS ALL --------
def process_folder(main_folder):

    processed = 0
    failed = 0

    # Scan all subfolders
    for root, dirs, files in os.walk(main_folder):

        for file in files:

            if file.lower().endswith((
                ".jpg",
                ".jpeg",
                ".png"
            )):

                image_path = os.path.join(
                    root,
                    file
                )

                success = process_image(
                    image_path
                )

                if success:
                    processed += 1
                else:
                    failed += 1

    return processed, failed


# -------- GUI --------
class ImageCropTool:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "CKYC Image Crop Tool"
        )

        self.root.geometry("450x300")

        self.folder_path = ""

        # Title
        tk.Label(
            root,
            text="CKYC IMAGE CROP TOOL",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        # Select Folder Button
        tk.Button(
            root,
            text="Select Main Images Folder",
            width=30,
            height=2,
            command=self.select_folder
        ).pack(pady=20)

        # Status
        self.status = tk.Label(
            root,
            text="",
            fg="blue"
        )

        self.status.pack(pady=10)

        # Process Button
        tk.Button(
            root,
            text="PROCESS IMAGES",
            width=25,
            height=2,
            bg="green",
            fg="white",
            command=self.run_process
        ).pack(pady=20)

    # -------- SELECT FOLDER --------
    def select_folder(self):

        self.folder_path = filedialog.askdirectory()

    # -------- RUN --------
    def run_process(self):

        if not self.folder_path:

            messagebox.showerror(
                "Error",
                "Please select images folder"
            )

            return

        self.status.config(
            text="Processing..."
        )

        self.root.update()

        processed, failed = process_folder(
            self.folder_path
        )

        self.status.config(
            text="Completed"
        )

        messagebox.showinfo(
            "Success",
            f"Images cropped successfully as per CKYC guidelines.\n\n"
            f"Processed: {processed}\n"
            f"Failed: {failed}\n\n"
            f"Size: 200x230\n"
            f"DPI: 150"
        )


# -------- START APP --------
if __name__ == "__main__":

    root = tk.Tk()

    app = ImageCropTool(root)

    root.mainloop()
