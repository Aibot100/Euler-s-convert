import tkinter as tk
from tkinter import font, messagebox

class EulerConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("     Number system's Euler convert        ")
        self.root.geometry("650x500")
        self.root.configure(bg="#ffffff")
        
        # Center window
        self.center_window()
        
        # Container frame
        self.container = tk.Frame(self.root, bg="#ffffff")
        self.container.pack(fill="both", expand=True)
        
        self.create_home_page()

    def center_window(self):
        self.root.update_idletasks()
        width = 650
        height = 60
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def create_home_page(self):
        self.clear_container()
        
        # Header title
        title_font = font.Font(family="Segoe UI", size=23, weight="bold")
        subtitle_font = font.Font(family="Segoe UI", size=11)
        
        header_frame = tk.Frame(self.container, bg="#ffffff")
        header_frame.pack(pady=30)
        
        lbl_title = tk.Label(header_frame, text='''
《Euler convert》 ''', font=title_font, fg="#4f46e5", bg="#ffffff")
        lbl_title.pack()
        
        lbl_sub = tk.Label(header_frame, text='''Number systems convertion
        ''', font=subtitle_font, fg="#64748b", bg="#ffffff")
        lbl_sub.pack(pady=5)
        
        # Options Grid
        grid_frame = tk.Frame(self.container, bg="#ffffff")
        grid_frame.pack(pady=10)
        
        btn_style = {
            "font": ("Segoe UI", 11, "bold"),
            "bg": "#f8fafc",
            "fg": "#1a1a1a",
            "activebackground": "#4f46e5",
            "activeforeground": "#ffffff",
            "bd": 1,
            "relief": "solid",
            "width": 11,
            "height": 3,
            "cursor": "hand2"
        }
        
        b1 = tk.Button(grid_frame, text='''Binary - Decimal, 
Octal and Hex''', command=lambda: self.create_converter_page("Binary"), **btn_style)
        b1.grid(row=0, column=0, padx=10, pady=10)
        
        b2 = tk.Button(grid_frame, text='''Decimal - Binary,
Octal and Hex''', command=lambda: self.create_converter_page("Decimal"), **btn_style)
        b2.grid(row=0, column=1, padx=10, pady=10)
        
        b3 = tk.Button(grid_frame, text='''Octal - Binary,
Decimal and Hex''', command=lambda: self.create_converter_page("Octal"), **btn_style)
        b3.grid(row=1, column=0, padx=10, pady=10)
        
        b4 = tk.Button(grid_frame, text='''Hex - Binary,
Decimal and Octal''', command=lambda: self.create_converter_page("Hexadecimal"), **btn_style)
        b4.grid(row=1, column=1, padx=10, pady=10)

    def create_converter_page(self, base_type):
        self.clear_container()
        
        # Top bar with back button
        top_bar = tk.Frame(self.container, bg="#ffffff")
        top_bar.pack(fill="x", padx=30, pady=20)
        
        back_btn = tk.Button(top_bar, text="← Back to Menu", font=("Segoe UI", 10, "bold"), bg="#f1f5f9", fg="#4b5563", bd=0, padx=10, pady=5, cursor="hand2", command=self.create_home_page)
        back_btn.pack(side="left")
        
        title_lbl = tk.Label(top_bar, text=f"{base_type} Converter", font=("Segoe UI", 16, "bold"), fg="#1a1a1a", bg="#ffffff")
        title_lbl.pack(side="right")
        
        # Form body
        form_frame = tk.Frame(self.container, bg="#f8fafc", bd=1, relief="solid", padx=25, pady=25)
        form_frame.pack(padx=30, pady=10, fill="both", expand=True)
        
        tk.Label(form_frame, text=f"Enter {base_type} Number:", font=("Segoe UI", 10, "bold"), fg="#4b5563", bg="#f8fafc").pack(anchor="w", pady=5)
        
        entry_val = tk.Entry(form_frame, font=("Segoe UI", 12), bd=1, relief="solid", bg="#ffffff")
        entry_val.pack(fill="x", pady=5, ipady=4)
        
        error_lbl = tk.Label(form_frame, text="", font=("Segoe UI", 9), fg="#ef4444", bg="#f8fafc")
        error_lbl.pack(anchor="w")
        
        results_frame = tk.Frame(form_frame, bg="#f8fafc")
        results_frame.pack(fill="x", pady=10)
        
        res_labels = {}
        
        targets = []
        if base_type == "Binary": targets = [("Decimal", "dec"), ("Octal", "oct"), ("Hexadecimal", "hex")]
        elif base_type == "Decimal": targets = [("Binary", "bin"), ("Octal", "oct"), ("Hexadecimal", "hex")]
        elif base_type == "Octal": targets = [("Binary", "bin"), ("Decimal", "dec"), ("Hexadecimal", "hex")]
        elif base_type == "Hexadecimal": targets = [("Binary", "bin"), ("Decimal", "dec"), ("Octal", "oct")]
        
        for name, key in targets:
            box = tk.Frame(results_frame, bg="#ffffff", bd=1, relief="solid", padx=10, pady=8)
            box.pack(fill="x", pady=4)
            
            tk.Label(box, text=f"{name.upper()}", font=("Segoe UI", 8, "bold"), fg="#94a3b8", bg="#ffffff").pack(anchor="w")
            val_lbl = tk.Label(box, text="-", font=("Consolas", 12, "bold"), fg="#4f46e5", bg="#ffffff")
            val_lbl.pack(anchor="w")
            res_labels[key] = val_lbl

        def compute(event=None):
            val = entry_val.get().strip()
            if not val:
                error_lbl.config(text="")
                for k in res_labels: res_labels[k].config(text="-")
                return
            
            try:
                dec_val = 0
                if base_type == "Binary":
                    if not all(c in '01' for c in val): raise ValueError("Invalid binary digits (0, 1 only)")
                    dec_val = int(val, 2)
                elif base_type == "Decimal":
                    if not val.isdigit(): raise ValueError("Invalid decimal digits (0-9 only)")
                    dec_val = int(val, 10)
                elif base_type == "Octal":
                    if not all(c in '01234567' for c in val): raise ValueError("Invalid octal digits (0-7 only)")
                    dec_val = int(val, 8)
                elif base_type == "Hexadecimal":
                    if not all(c in '0123456789abcdefABCDEF' for c in val): raise ValueError("Invalid hex digits (0-9, A-F only)")
                    dec_val = int(val, 16)
                
                error_lbl.config(text="")
                
                # Assign values
                if base_type == "Binary":
                    res_labels['dec'].config(text=str(dec_val))
                    res_labels['oct'].config(text=oct(dec_val)[2:])
                    res_labels['hex'].config(text=hex(dec_val)[2:].upper())
                elif base_type == "Decimal":
                    res_labels['bin'].config(text=bin(dec_val)[2:])
                    res_labels['oct'].config(text=oct(dec_val)[2:])
                    res_labels['hex'].config(text=hex(dec_val)[2:].upper())
                elif base_type == "Octal":
                    res_labels['bin'].config(text=bin(dec_val)[2:])
                    res_labels['dec'].config(text=str(dec_val))
                    res_labels['hex'].config(text=hex(dec_val)[2:].upper())
                elif base_type == "Hexadecimal":
                    res_labels['bin'].config(text=bin(dec_val)[2:])
                    res_labels['dec'].config(text=str(dec_val))
                    res_labels['oct'].config(text=oct(dec_val)[2:])

            except ValueError as e:
                error_lbl.config(text=str(e))
                for k in res_labels: res_labels[k].config(text="-")

        entry_val.bind("<KeyRelease>", compute)

if __name__ == "__main__":
    root = tk.Tk()
    app = EulerConverterApp(root)
    root.mainloop()
