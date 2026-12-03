# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
# Requires ttkbootstrap:  pip install ttkbootstrap
import tkinter as tk
import ttkbootstrap as ttkb


THEME_BG = "#2b2b2b"
THEME_FG = "#e8e8e8"
THEME_ACCENT = "#4a9eff"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#3c3c3c"
THEME_FONT = ("Segoe UI", 10)


def apply_theme(root):
    """Layer the project theme over the ttkbootstrap theme. Per-widget
    styles override these; the base theme still supplies hover and focus."""
    style = ttkb.Style()
    style.configure(".", background=THEME_BG, foreground=THEME_FG, font=THEME_FONT)
    style.configure("TButton", background=THEME_ACCENT, foreground=THEME_ACCENT_FG)
    style.configure("TMenubutton", background=THEME_ACCENT, foreground=THEME_ACCENT_FG)
    for field in ("TEntry", "TCombobox", "TSpinbox"):
        style.configure(field, fieldbackground=THEME_FIELD_BG, foreground=THEME_FG)
    style.configure("Treeview", fieldbackground=THEME_FIELD_BG)
    root.configure(background=THEME_BG)
    # Listbox, Text and Canvas are classic tkinter widgets — they read the
    # option database rather than the ttk style.
    root.option_add("*Listbox.background", THEME_FIELD_BG)
    root.option_add("*Listbox.foreground", THEME_FG)
    root.option_add("*Text.background", THEME_FIELD_BG)
    root.option_add("*Text.foreground", THEME_FG)
    root.option_add("*font", THEME_FONT)


class Application:
    def __init__(self, root):
        self.root = root
        root.title("Список товаров")
        root.geometry("520x420")
        apply_theme(root)

        self.label1 = ttkb.Label(root, text="Название")
        self.label1.place(x=20, y=20, width=60, height=26)

        self.entry1 = ttkb.Entry(root)
        self.entry1.place(x=90, y=18, width=180, height=28)

        self.label2 = ttkb.Label(root, text="Цена")
        self.label2.place(x=285, y=20, width=55, height=26)

        self.entry2 = ttkb.Entry(root)
        self.entry2.place(x=350, y=18, width=150, height=28)

        self.button1 = ttkb.Button(root, text="Добавить", command=self.on_button1)
        self.button1.place(x=20, y=60, width=90, height=32)

        self.button2 = ttkb.Button(root, text="Удалить выбранное", command=self.on_button2)
        self.button2.place(x=120, y=60, width=150, height=32)

        self.treeview1 = ttkb.Treeview(root, columns=("col1", "col2"), show="headings")
        self.treeview1.heading("col1", text="Название")
        self.treeview1.heading("col2", text="Цена")
        self.treeview1.place(x=20, y=105, width=480, height=250)

        self.label3 = ttkb.Label(root, text="")
        self.label3.place(x=20, y=368, width=480, height=26)

    def load_treeview1(self, rows):
        """Populate the table — pass any iterable of row tuples/lists."""
        self.treeview1.delete(*self.treeview1.get_children())
        for values in rows:
            self.treeview1.insert("", "end", values=values)

    def on_button1(self):
        title = self.entry1.get().strip()
        price = self.entry2.get().strip()
        if not title:
            self.label3.configure(text="Enter a name first.")
            return
        self.treeview1.insert("", "end", values=(title, price))
        self.entry1.delete(0, "end")
        self.entry2.delete(0, "end")
        self.label3.configure(text="Added " + title)

    def on_button2(self):
        picked = self.treeview1.selection()
        if not picked:
            self.label3.configure(text="Select a row to delete.")
            return
        for row in picked:
            self.treeview1.delete(row)
        self.label3.configure(text="Deleted " + str(len(picked)) + " row(s)")


if __name__ == "__main__":
    root = ttkb.Window(themename="darkly")
    app = Application(root)
    root.mainloop()
