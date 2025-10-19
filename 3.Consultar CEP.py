#Consultar CEP
print("OLÁ, CONSULTE AQUI UM CEP")
import tkinter as tk
from tkinter import messagebox
from tkinter import font
import requests
import threading

class ConsultorCEP:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Consultor de CEP")
        self.janela.geometry("600x750")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Consultor de CEP - Brasil", font=fonte_titulo, bg="#f0f0f0", fg="#00897B")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Digite o CEP:", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        
        frame_cep = tk.Frame(frame_entrada, bg="#ffffff")
        frame_cep.pack(anchor="w", padx=15, pady=(0, 15), fill="x")
        
        self.entrada_cep = tk.Entry(frame_cep, font=font.Font(family="Arial", size=12), width=15, relief="solid", borderwidth=1, justify="center")
        self.entrada_cep.pack(side="left", padx=(0, 15))
        self.entrada_cep.bind("<Return>", lambda e: self.buscar_cep())
        
        tk.Label(frame_cep, text="(ex: 01310100)", font=fonte_label, bg="#ffffff", fg="#666").pack(side="left")
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        self.btn_buscar = tk.Button(frame_botoes, text="Buscar CEP", font=fonte_botao, bg="#00897B", fg="white", padx=15, pady=10, command=self.buscar_cep)
        self.btn_buscar.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#00897B").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=11), height=14, width=60, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15, wrap="word")
        self.resultado_text.pack(pady=10, padx=10, fill="both", expand=True)
    
    def buscar_cep(self):
        cep = self.entrada_cep.get().strip().replace("-", "").replace(".", "")
        
        if not cep:
            messagebox.showerror("Erro", "Digite um CEP!")
            return
        
        if len(cep) != 8 or not cep.isdigit():
            messagebox.showerror("Erro", "CEP inválido! Use 8 dígitos (ex: 01310100)")
            return
        
        # Desabilitar botão enquanto busca
        self.btn_buscar.config(state="disabled")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.insert(tk.END, "Buscando CEP... ⏳\n")
        self.resultado_text.config(state="disabled")
        self.janela.update()
        
        # Executar em thread para não travar a interface
        thread = threading.Thread(target=self._buscar_thread, args=(cep,))
        thread.start()
    
    def _buscar_thread(self, cep):
        try:
            # API ViaCEP
            url = f"https://viacep.com.br/ws/{cep}/json/"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                dados = response.json()
                
                # Verificar se CEP existe
                if 'erro' in dados:
                    self.mostrar_erro("CEP Não Encontrado", f"O CEP {cep} não existe na base de dados!")
                else:
                    self.resultado_text.config(state="normal")
                    self.resultado_text.delete(1.0, tk.END)
                    
                    cep_formatado = f"{cep[:5]}-{cep[5:]}"
                    logradouro = dados.get('logradouro', 'N/A')
                    bairro = dados.get('bairro', 'N/A')
                    cidade = dados.get('localidade', 'N/A')
                    estado = dados.get('uf', 'N/A')
                    complemento = dados.get('complemento', 'N/A')
                    ibge = dados.get('ibge', 'N/A')
                    gia = dados.get('gia', 'N/A')
                    ddd = dados.get('ddd', 'N/A')
                    siafi = dados.get('siafi', 'N/A')
                    
                    resultado = f"""
INFORMAÇÕES DO CEP:
{'='*55}
CEP: {cep_formatado}

{'='*55}
ENDEREÇO:
{'='*55}
Logradouro: {logradouro}
Bairro: {bairro}
Cidade: {cidade}
Estado: {estado}

{'='*55}
INFORMAÇÕES ADICIONAIS:
{'='*55}
Complemento: {complemento}
IBGE: {ibge}
GIA: {gia}
DDD: {ddd}
SIAFI: {siafi}

{'='*55}
✅ CEP encontrado com sucesso!
"""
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
        self.entrada_cep.delete(0, tk.END)
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")
        self.entrada_cep.focus()

if __name__ == "__main__":
    janela = tk.Tk()
    app = ConsultorCEP(janela)
    janela.mainloop()