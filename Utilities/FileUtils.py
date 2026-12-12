import tkinter as tk
from tkinter import filedialog


def select_file(
    title: str = "Select a File",
    filetypes: list[tuple[str, str]] | None = None,
    save_mode: bool = False,
    default_extension: str = "",
    initial_file: str = "",
) -> str:
    if filetypes is None:
        filetypes = [("All files", "*.*")]

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    if save_mode:
        selected_path = filedialog.asksaveasfilename(
            title=title,
            defaultextension=default_extension,
            initialfile=initial_file,
            filetypes=filetypes,
        )
    else:
        selected_path = filedialog.askopenfilename(
            title=title,
            filetypes=filetypes,
        )

    root.destroy()
    return selected_path