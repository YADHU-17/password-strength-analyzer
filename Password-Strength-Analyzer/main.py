import customtkinter as ctk
from src.gui import SentinelPassGUI

def main():
    
    root = ctk.CTk()
    app = SentinelPassGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()