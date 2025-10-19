#gerador de senhas
print("====BEM VINDO AO GERADOR DE SENHAS====")
import tkinter as tk
from tkinter import messagebox
from tkinter import font
import random
import string

class GeradorSenhas:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Gerador de Senhas Seguras")
        self.janela.geometry("550x750")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Gerador de Senhas Seguras", font=fonte_titulo, bg="#f0f0f0", fg="#C62828")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Tamanho da Senha:", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        
        frame_tamanho = tk.Frame(frame_entrada, bg="#ffffff")
        frame_tamanho.pack(anchor="w", padx=15, pady=(0, 10), fill="x")
        
        self.entrada_tamanho = tk.Entry(frame_tamanho, font=font.Font(family="Arial", size=12), width=10, relief="solid", borderwidth=1, justify="center")
        self.entrada_tamanho.pack(side="left", padx=(0, 15))
        self.entrada_tamanho.insert(0, "12")
        
        tk.Label(frame_tamanho, text="caracteres (8-32)", font=fonte_label, bg="#ffffff", fg="#666").pack(side="left")
        
        # Opções de caracteres
        tk.Label(frame_entrada, text="Incluir Caracteres:", font=font.Font(family="Arial", size=10, weight="bold"), bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        
        frame_opcoes = tk.Frame(frame_entrada, bg="#ffffff")
        frame_opcoes.pack(anchor="w", padx=15, pady=(0, 15))
        
        self.var_maiuscula = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_opcoes, text="Maiúsculas (A-Z)", variable=self.var_maiuscula, bg="#ffffff", font=fonte_label).pack(anchor="w", pady=2)
        
        self.var_minuscula = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_opcoes, text="Minúsculas (a-z)", variable=self.var_minuscula, bg="#ffffff", font=fonte_label).pack(anchor="w", pady=2)
        
        self.var_numeros = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_opcoes, text="Números (0-9)", variable=self.var_numeros, bg="#ffffff", font=fonte_label).pack(anchor="w", pady=2)
        
        self.var_simbolos = tk.BooleanVar(value=True)
        tk.Checkbutton(frame_opcoes, text="Símbolos (!@#$%...)", variable=self.var_simbolos, bg="#ffffff", font=fonte_label).pack(anchor="w", pady=2)
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        btn_gerar = tk.Button(frame_botoes, text="Gerar Senha", font=fonte_botao, bg="#C62828", fg="white", padx=15, pady=10, command=self.gerar_senha)
        btn_gerar.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Senha Gerada", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#C62828").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=11), height=12, width=55, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15, wrap="word")
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def gerar_senha(self):
        try:
            tamanho_str = self.entrada_tamanho.get().strip()
            
            if not tamanho_str:
                messagebox.showerror("Erro", "Digite um tamanho!")
                return
            
            tamanho = int(tamanho_str)
            
            if tamanho < 8 or tamanho > 32:
                messagebox.showerror("Erro", "O tamanho deve estar entre 8 e 32!")
                return
            
            # Verificar se pelo menos um tipo foi selecionado
            if not (self.var_maiuscula.get() or self.var_minuscula.get() or self.var_numeros.get() or self.var_simbolos.get()):
                messagebox.showerror("Erro", "Selecione pelo menos um tipo de caractere!")
                return
            
            # Construir pool de caracteres
            caracteres = ""
            tipos_inclusos = []
            
            if self.var_maiuscula.get():
                caracteres += string.ascii_uppercase
                tipos_inclusos.append("Maiúsculas")
            
            if self.var_minuscula.get():
                caracteres += string.ascii_lowercase
                tipos_inclusos.append("Minúsculas")
            
            if self.var_numeros.get():
                caracteres += string.digits
                tipos_inclusos.append("Números")
            
            if self.var_simbolos.get():
                caracteres += "!@#$%^&*()_+-=[]{}|;:,.<>?"
                tipos_inclusos.append("Símbolos")
            
            # Gerar senha
            senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
            
            # Contar tipo de caracteres
            maiusculas = sum(1 for c in senha if c.isupper())
            minusculas = sum(1 for c in senha if c.islower())
            numeros = sum(1 for c in senha if c.isdigit())
            simbolos = tamanho - maiusculas - minusculas - numeros
            
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            
            resultado = f"""
SENHA GERADA:
{'='*50}
{senha}

{'='*50}
INFORMAÇÕES:
{'='*50}
Tamanho: {tamanho} caracteres
Força: {'🟢 MUITO FORTE' if tamanho >= 16 else '🟡 FORTE' if tamanho >= 12 else '🟠 MÉDIO'}

COMPOSIÇÃO:
{'='*50}
Letras Maiúsculas: {maiusculas}
Letras Minúsculas: {minusculas}
Números: {numeros}
Símbolos: {simbolos}

TIPOS INCLUSOS:
{'='*50}
"""
            for tipo in tipos_inclusos:
                resultado += f"✅ {tipo}\n"
            
            resultado += f"""
{'='*50}
DICAS DE SEGURANÇA:
• Guarde a senha em local seguro
• Use senhas diferentes para cada conta
• Nunca compartilhe sua senha
• Atualize regularmente suas senhas
• Use um gerenciador de senhas
"""
            self.resultado_text.insert(tk.END, resultado)
            self.resultado_text.config(state="disabled")
        
        except ValueError:
            messagebox.showerror("Erro", "Insira um número válido!")
    
    def limpar(self):
        self.entrada_tamanho.delete(0, tk.END)
        self.entrada_tamanho.insert(0, "12")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_tamanho.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = GeradorSenhas(janela)
    janela.mainloop()