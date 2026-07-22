import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from src.validator import PasswordValidator
from src.generator import PasswordGenerator
from src.report import ReportGenerator


ctk.set_appearance_mode("dark")

class SentinelPassGUI:
    def __init__(self, root: ctk.CTk):
        self.root = root
        self.root.title("SentinelPass - Advanced Security Suite")
        self.root.geometry("650x550")
        self.root.resizable(False, False)
        self.root.configure(fg_color="#0d1117") 

        self._build_ui()

    def _build_ui(self):

        self.header = ctk.CTkLabel(
            self.root, 
            text="Password Analyzer & Generator", 
            font=("Helvetica", 32, "bold"),
            text_color="#238636"
        )
        self.header.pack(pady=(20, 10))

        self.tabview = ctk.CTkTabview(
            self.root, width=600, height=420, corner_radius=10,
            fg_color="#161b22", 
            segmented_button_fg_color="#0d1117",
            segmented_button_selected_color="#238636",
            segmented_button_selected_hover_color="#2ea043",
            text_color="#c9d1d9"
        )
        self.tabview.pack(padx=20, pady=10)
        
        self.tabview.add("Analyzer")
        self.tabview.add("Generator")

        self._build_analyzer_tab()
        self._build_generator_tab()

    def _build_analyzer_tab(self):
        tab = self.tabview.tab("Analyzer")
        
      
        input_label = ctk.CTkLabel(tab, text="Enter Target Password:", font=("Helvetica", 14, "bold"), text_color="#c9d1d9")
        input_label.pack(anchor="w", padx=20, pady=(15, 5))

        self.password_entry = ctk.CTkEntry(
            tab, show="*", width=550, height=40, 
            font=("Helvetica", 14), placeholder_text="Type password here...",
            fg_color="#0d1117", border_color="#238636", text_color="#c9d1d9"
        )
        self.password_entry.pack(padx=20, pady=(0, 15))
        self.password_entry.bind("<KeyRelease>", self.on_analyze)

      
        self.progress_bar = ctk.CTkProgressBar(tab, width=550, height=10, corner_radius=5)
        self.progress_bar.set(0) 
        self.progress_bar.pack(padx=20, pady=(0, 5))

        self.strength_label = ctk.CTkLabel(tab, text="Strength: Pending", font=("Helvetica", 12), text_color="#c9d1d9")
        self.strength_label.pack(anchor="e", padx=20, pady=(0, 10))

       
        self.result_text = ctk.CTkTextbox(
            tab, height=180, width=550, state="disabled", 
            font=("Consolas", 13), fg_color="#0d1117", text_color="#2ea043", border_color="#238636", border_width=1
        )
        self.result_text.pack(padx=20, pady=(0, 20))

    def _build_generator_tab(self):
        tab = self.tabview.tab("Generator")


        controls_frame = ctk.CTkFrame(tab, fg_color="transparent")
        controls_frame.pack(fill="x", padx=20, pady=20)

        
        length_label = ctk.CTkLabel(controls_frame, text="Password Length:", font=("Helvetica", 14), text_color="#c9d1d9")
        length_label.grid(row=0, column=0, sticky="w", pady=10)

        self.length_slider = ctk.CTkSlider(
            controls_frame, from_=8, to=64, number_of_steps=56, 
            command=self.update_slider_label,
            button_color="#238636", button_hover_color="#2ea043", progress_color="#238636"
        )
        self.length_slider.set(16)
        self.length_slider.grid(row=0, column=1, padx=20, pady=10)

        self.length_val_label = ctk.CTkLabel(controls_frame, text="16", font=("Helvetica", 14, "bold"), text_color="#c9d1d9")
        self.length_val_label.grid(row=0, column=2, sticky="w", pady=10)

        
        self.gen_output = ctk.CTkEntry(
            tab, width=450, height=45, font=("Consolas", 16), justify="center",
            fg_color="#0d1117", border_color="#3A1FD3", text_color="#2ea043"
        )
        self.gen_output.pack(pady=(20, 15))

      
        btn_frame = ctk.CTkFrame(tab, fg_color="transparent")
        btn_frame.pack(pady=10)

        gen_btn = ctk.CTkButton(
            btn_frame, text="Generate", font=("Helvetica", 14, "bold"), 
            command=self.on_generate, width=150, height=40,
            fg_color="#238636", hover_color="#2ea043", text_color="#ffffff"
        )
        gen_btn.pack(side="left", padx=10)

        copy_btn = ctk.CTkButton(
            btn_frame, text="Copy to Clipboard", font=("Helvetica", 14, "bold"), 
            command=self.copy_to_clipboard, width=150, height=40, 
            fg_color="#238636", hover_color="#2ea043", text_color="#ffffff"
        )
        copy_btn.pack(side="left", padx=10)



    def update_slider_label(self, value):
        self.length_val_label.configure(text=str(int(value)))

    def on_analyze(self, event=None):
        pwd = self.password_entry.get()
        if not pwd:
            self._update_report("")
            self.progress_bar.set(0)
            self.strength_label.configure(text="Strength: Pending", text_color="#c9d1d9")
            return

        validator = PasswordValidator(pwd)
        analysis = validator.analyze()
        report = ReportGenerator.generate_summary(analysis)
        
        self._update_report(report)
        self._update_meter(analysis["strength"], analysis["entropy"])

    def _update_meter(self, strength, entropy):
        progress_val = min(entropy / 120.0, 1.0)
        self.progress_bar.set(progress_val)

       
        colors = {
            "Very Weak": "#e74c3c",   
            "Weak": "#e67e22",        
            "Reasonable": "#f1c40f",  
            "Strong": "#2ecc71",     
            "Very Strong": "#238636"  
        }
        
        color = colors.get(strength, "#c9d1d9")
        self.progress_bar.configure(progress_color=color)
        self.strength_label.configure(text=f"Strength: {strength}", text_color=color)

    def on_generate(self):
        length = int(self.length_slider.get())
        new_pwd = PasswordGenerator.generate(length=length)
        
        self.gen_output.delete(0, tk.END)
        self.gen_output.insert(0, new_pwd)

    def copy_to_clipboard(self):
        pwd = self.gen_output.get()
        if pwd:
            self.root.clipboard_clear()
            self.root.clipboard_append(pwd)
            self.root.update() 
            messagebox.showinfo("Success", "Password copied to clipboard!", parent=self.root)

    def _update_report(self, text: str):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, text)
        self.result_text.configure(state="disabled")
