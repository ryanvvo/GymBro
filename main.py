import tkinter as tk
from tkinter import ttk


if __name__ == "__main__":
        root = tk.Tk()
        root.title("GymBro")
        root.geometry("400x300")

        notebook = ttk.Notebook(root)
        notebook.pack()

        journal_tab = ttk.Frame(notebook)
        settings_tab = ttk.Frame(notebook)
        stats_tab = ttk.Frame(notebook)

        notebook.add(journal_tab, text="Journal")
        notebook.add(settings_tab, text="Settings")
        notebook.add(stats_tab, text="Statistics")

        label1 = ttk.Label(journal_tab, text="example1")
        label1.pack()

        label2 = ttk.Label(settings_tab, text="example2")
        label2.pack()

        root.mainloop()