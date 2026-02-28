import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

class BlinkcoinsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blinkcoins Conversor")
        self.root.geometry("400x380")
        self.root.resizable(False, False)
        
        # Versão do software
        self.version = "v1.1.0"
        
        # Cores customizadas
        self.bg_color = "#f0f2f5"
        self.accent_color = "#1a73e8"
        self.text_color = "#202124"
        self.footer_text_color = "#5f6368"
        
        self.root.configure(bg=self.bg_color)
        
        # Configurar ícone
        self.setup_icon()
        
        # Taxa de conversão
        self._ref_blink = 3000
        self._ref_real = 120.00
        self.taxa = self._ref_real / self._ref_blink
        
        self.setup_ui()
        
    def setup_icon(self):
        try:
            icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blinkcoins.ico")
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception:
            pass

    def setup_ui(self):        
        # Header
        header_frame = tk.Frame(self.root, bg=self.accent_color, height=80)
        header_frame.pack(fill="x")
        
        title_label = tk.Label(
            header_frame, 
            text="Blinkcoins para Reais (R$)", 
            font=("Segoe UI", 18, "bold"), 
            bg=self.accent_color, 
            fg="white"
        )
        title_label.pack(pady=20)
                
        # Centro do conteúdo
        content_frame = tk.Frame(self.root, bg=self.bg_color, padx=30, pady=20)
        content_frame.pack(fill="both", expand=True)
                
        info_label = tk.Label(
            content_frame, 
            text=f"Taxa Atual: 1 Blinkcoin = R$ {self.taxa:.2f}",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.text_color
        )
        info_label.pack(pady=(0, 20))
                
        input_label = tk.Label(
            content_frame, 
            text="Valor em Blinkcoins:", 
            font=("Segoe UI", 10, "bold"),
            bg=self.bg_color,
            fg=self.text_color
        )
        input_label.pack(anchor="w")        
        
        self.entry_blink = ttk.Entry(content_frame, font=("Segoe UI", 12))
        self.entry_blink.pack(fill="x", pady=(5, 20))
        self.entry_blink.focus_set()
        self.entry_blink.bind("<Return>", lambda e: self.converter())
        
        # Estilo do Botão
        style = ttk.Style()
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
        
        self.btn_convert = ttk.Button(
            content_frame, 
            text="Converter", 
            command=self.converter,
            style="Accent.TButton"
        )
        self.btn_convert.pack(fill="x", pady=5)        
        
        self.result_label = tk.Label(
            content_frame, 
            text="R$ 0,00", 
            font=("Segoe UI", 16, "bold"), 
            bg=self.bg_color, 
            fg=self.accent_color
        )
        self.result_label.pack(pady=20)
        
        # Footer
        footer_frame = tk.Frame(self.root, bg=self.bg_color, padx=10, pady=5)
        footer_frame.pack(fill="x", side="bottom")
        
        version_label = tk.Label(
            footer_frame, 
            text=self.version, 
            font=("Segoe UI", 8), 
            bg=self.bg_color, 
            fg=self.footer_text_color
        )
        version_label.pack(side="left")
        
        credit_label = tk.Label(
            footer_frame, 
            text="Desenvolvido por @SpetsnazBR", 
            font=("Segoe UI", 8), 
            bg=self.bg_color, 
            fg=self.footer_text_color
        )
        credit_label.pack(side="right")
        
    def converter(self):
        try:
            valor_texto = self.entry_blink.get().replace(",", ".")
            if not valor_texto:
                return
            
            qtd_blink = float(valor_texto)
            valor_em_reais = qtd_blink * self.taxa
            
            self.result_label.config(text=f"R$ {valor_em_reais:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, digite um valor numérico válido.")

if __name__ == "__main__":
    root = tk.Tk()
    app = BlinkcoinsGUI(root)
    root.mainloop()

