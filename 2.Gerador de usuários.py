#criando usuários aleatórios
print("BEM VINDO AO GERADOR DE USUÁRIOS")
import tkinter as tk
from tkinter import messagebox
from tkinter import font
import requests
import threading

class APIUsuariosAleatorios:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Gerador de Usuários Aleatórios - API")
        self.janela.geometry("600x750")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Gerador de Usuários Aleatórios", font=fonte_titulo, bg="#f0f0f0", fg="#0288D1")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Quantos Usuários?", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        
        frame_qtd = tk.Frame(frame_entrada, bg="#ffffff")
        frame_qtd.pack(anchor="w", padx=15, pady=(0, 15), fill="x")
        
        self.entrada_quantidade = tk.Entry(frame_qtd, font=font.Font(family="Arial", size=12), width=10, relief="solid", borderwidth=1, justify="center")
        self.entrada_quantidade.pack(side="left", padx=(0, 15))
        self.entrada_quantidade.insert(0, "1")
        
        tk.Label(frame_qtd, text="(1-10)", font=fonte_label, bg="#ffffff", fg="#666").pack(side="left")
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        self.btn_buscar = tk.Button(frame_botoes, text="Buscar Usuários", font=fonte_botao, bg="#0288D1", fg="white", padx=15, pady=10, command=self.buscar_usuarios)
        self.btn_buscar.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#0288D1").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(frame_info)
        scrollbar.pack(side="right", fill="y")
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=10), height=14, width=60, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15, wrap="word", yscrollcommand=scrollbar.set)
        self.resultado_text.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.resultado_text.yview)
    
    def buscar_usuarios(self):
        try:
            qtd_str = self.entrada_quantidade.get().strip()
            
            if not qtd_str:
                messagebox.showerror("Erro", "Digite uma quantidade!")
                return
            
            quantidade = int(qtd_str)
            
            if quantidade < 1 or quantidade > 10:
                messagebox.showerror("Erro", "A quantidade deve estar entre 1 e 10!")
                return
            
            # Desabilitar botão enquanto busca
            self.btn_buscar.config(state="disabled")
            self.resultado_text.config(state="normal")
            self.resultado_text.delete(1.0, tk.END)
            self.resultado_text.insert(tk.END, "Buscando usuários... ⏳\n")
            self.resultado_text.config(state="disabled")
            self.janela.update()
            
            # Executar em thread para não travar a interface
            thread = threading.Thread(target=self._buscar_thread, args=(quantidade,))
            thread.start()
        
        except ValueError:
            messagebox.showerror("Erro", "Insira um número válido!")
            self.btn_buscar.config(state="normal")
    
    def _buscar_thread(self, quantidade):
        try:
            # API randomuser.me
            url = f"https://randomuser.me/api/?results={quantidade}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                dados = response.json()
                usuarios = dados['results']
                
                self.resultado_text.config(state="normal")
                self.resultado_text.delete(1.0, tk.END)
                
                resultado = f"""
USUÁRIOS ALEATÓRIOS GERADOS:
{'='*55}
Total de Usuários: {len(usuarios)}

"""
                for i, usuario in enumerate(usuarios, 1):
                    nome = usuario['name']['first'] + " " + usuario['name']['last']
                    email = usuario['email']
                    pais = usuario['location']['country']
                    telefone = usuario['phone']
                    sexo = "Masculino" if usuario['gender'] == 'male' else "Feminino"
                    nacionalidade = usuario['nat']
                    
                    resultado += f"""
{'─'*55}
Usuário #{i}:
{'─'*55}
Nome: {nome}
Email: {email}
País: {pais}
Telefone: {telefone}
Sexo: {sexo}
Nacionalidade: {nacionalidade}

"""
                resultado += f"{'='*55}\n✅ Busca realizada com sucesso!"
                
                self.resultado_text.insert(tk.END, resultado)
                self.resultado_text.config(state="disabled")
            else:
                self.mostrar_erro("Erro na Requisição", f"Status: {response.status_code}")
        
        except requests.exceptions.ConnectionError:
            self.mostrar_erro("Erro de Conexão", "Não foi possível conectar à API.\nVerifique sua conexão com a internet.")
        except requests.exceptions.Timeout:
            self.mostrar_erro("Erro de Timeout", "A requisição demorou muito tempo.")
        except Exception as e:
            self.mostrar_erro("Erro", f"Falha ao processar dados: {str(e)}")
        finally:
            self.btn_buscar.config(state="normal")
    
    def mostrar_erro(self, titulo, mensagem):
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.insert(tk.END, f"❌ {titulo}\n\n{mensagem}")
        self.resultado_text.config(state="disabled")
    
    def limpar(self):
        self.entrada_quantidade.delete(0, tk.END)
        self.entrada_quantidade.insert(0, "1")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_quantidade.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = APIUsuariosAleatorios(janela)
    janela.mainloop()