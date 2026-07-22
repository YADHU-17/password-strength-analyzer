import customtkinter as ctk
import tkinter as tk
from src.validator import PasswordValidator
from src.generator import PasswordGenerator
from src.report import ReportGenerator

# Force a professional "cybersecurity" dark mode look
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SentinelPassGUI:
    def __init__(self, root: ctk.CTk):
        self.root = root
        self.root.title("SentinelPass - Advanced Security")
        self.root.geometry("600x650")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ctk.CTkLabel(self.root, text="Password-Strength-Analyzer", font=("Helvetica", 28, "bold"))
        header.pack(pady=(20, 10))

        # Input Frame
        input_frame = ctk.CTkFrame(self.root, corner_radius=10)
        input_frame.pack(fill="x", padx=25, pady=10)

        label1 = ctk.CTkLabel(input_frame, text="Enter Password for Analysis:", font=("Helvetica", 14))
        label1.pack(anchor="w", padx=15, pady=(15, 5))

        self.password_entry = ctk.CTkEntry(input_frame, show="*", width=500, height=40, font=("Helvetica", 14))
        self.password_entry.pack(padx=15, pady=(0, 15))
        self.password_entry.bind("<KeyRelease>", self.on_analyze)

        # Output / Results Textbox
        self.result_text = ctk.CTkTextbox(
            input_frame, 
            height=200, 
            width=500, 
            state="disabled", 
            font=("Consolas", 13), # Monospaced font looks more technical
            text_color="#00FF00"   # Hacker green text for the report
        )
        self.result_text.pack(padx=15, pady=(0, 20))

        # Generator Frame
        gen_frame = ctk.CTkFrame(self.root, corner_radius=10)
        gen_frame.pack(fill="x", padx=25, pady=15)

        label2 = ctk.CTkLabel(gen_frame, text="Secure Password Generator", font=("Helvetica", 16, "bold"))
        label2.pack(pady=(15, 5))

        gen_btn = ctk.CTkButton(gen_frame, text="Generate Strong Password", command=self.on_generate, height=40)
        gen_btn.pack(pady=10)

        self.gen_output = ctk.CTkEntry(gen_frame, width=500, height=40, font=("Helvetica", 14))
        self.gen_output.pack(pady=(0, 20))

    def on_analyze(self, event=None):
        pwd = self.password_entry.get()
        if not pwd:
            self._update_report("")
            return

        validator = PasswordValidator(pwd)
        analysis = validator.analyze()
        report = ReportGenerator.generate_summary(analysis)
        self._update_report(report)

    def on_generate(self):
        new_pwd = PasswordGenerator.generate(length=16)
        self.gen_output.delete(0, tk.END)
        self.gen_output.insert(0, new_pwd)

    def _update_report(self, text: str):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, text)
        self.result_text.configure(state="disabled")