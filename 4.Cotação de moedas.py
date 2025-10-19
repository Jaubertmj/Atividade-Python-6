#Cotação de moedas
print("OLÁ, FAÇA AQUI A SUA COTAÇÃO DE MOEDAS")
import tkinter as tk
from tkinter import messagebox
from tkinter import font
from tkinter import ttk
import requests
import threading
from datetime import datetime

class ConsultorCotacao:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Consultor de Cotação de Moedas")
        self.janela.geometry("650x800")
        self.janela.configure(bg="#f0f0f0")
        
        fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
        fonte_label = font.Font(family="Arial", size=11)
        fonte_botao = font.Font(family="Arial", size=11, weight="bold")
        
        # Título
        titulo = tk.Label(self.janela, text="Consultor de Cotação de Moedas", font=fonte_titulo, bg="#f0f0f0", fg="#1565C0")
        titulo.pack(pady=20)
        
        # Frame entrada
        frame_entrada = tk.Frame(self.janela, bg="#ffffff", relief="solid", borderwidth=1)
        frame_entrada.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame_entrada, text="Selecione a Moeda em Relação ao Real (BRL):", font=fonte_label, bg="#ffffff").pack(anchor="w", pady=(10, 5), padx=15)
        
        frame_combo = tk.Frame(frame_entrada, bg="#ffffff")
        frame_combo.pack(anchor="w", padx=15, pady=(0, 15), fill="x")
        
        moedas = ["USD - Dólar Americano", "EUR - Euro", "GBP - Libra Esterlina", 
                 "JPY - Iene Japonês", "CAD - Dólar Canadense", "AUD - Dólar Australiano",
                 "CHF - Franco Suíço", "CNY - Yuan Chinês", "INR - Rúpia Indiana"]
        
        self.combo_moeda = ttk.Combobox(frame_combo, values=moedas, state="readonly", font=fonte_label, width=40)
        self.combo_moeda.set("USD - Dólar Americano")
        self.combo_moeda.pack(side="left", fill="x", expand=True)
        
        # Frame botões
        frame_botoes = tk.Frame(self.janela, bg="#f0f0f0")
        frame_botoes.pack(pady=15, padx=20, fill="x")
        
        self.btn_buscar = tk.Button(frame_botoes, text="Buscar Cotação", font=fonte_botao, bg="#1565C0", fg="white", padx=15, pady=10, command=self.buscar_cotacao)
        self.btn_buscar.pack(side="left", padx=5, fill="x", expand=True)
        
        btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_botao, bg="#E53935", fg="white", padx=15, pady=10, command=self.limpar)
        btn_limpar.pack(side="left", padx=5, fill="x", expand=True)
        
        # Frame resultado
        frame_resultado = tk.Frame(self.janela, bg="#f0f0f0")
        frame_resultado.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(frame_resultado, text="Resultado", font=font.Font(family="Arial", size=11, weight="bold"), bg="#f0f0f0", fg="#1565C0").pack(anchor="w", pady=(0, 10))
        
        frame_info = tk.Frame(frame_resultado, bg="#ffffff", relief="solid", borderwidth=1)
        frame_info.pack(fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(frame_info)
        scrollbar.pack(side="right", fill="y")
        
        self.resultado_text = tk.Text(frame_info, font=font.Font(family="Courier", size=10), height=15, width=65, relief="flat", state="disabled", bg="#f9f9f9", padx=15, pady=15, wrap="word", yscrollcommand=scrollbar.set)
        self.resultado_text.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.resultado_text.yview)
    
    def buscar_cotacao(self):
        moeda_selecionada = self.combo_moeda.get().split(" - ")[0]
        
        # Desabilitar botão enquanto busca
        self.btn_buscar.config(state="disabled")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.insert(tk.END, "Buscando cotação... ⏳\n")
        self.resultado_text.config(state="disabled")
        self.janela.update()
        
        # Executar em thread para não travar a interface
        thread = threading.Thread(target=self._buscar_thread, args=(moeda_selecionada,))
        thread.start()
    
    def _buscar_thread(self, moeda):
        try:
            # API Awesome API
            url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                dados = response.json()
                chave = f"{moeda}BRL"
                
                if chave in dados:
                    info = dados[chave]
                    
                    valor_atual = float(info.get('bid', 0))
                    valor_maximo = float(info.get('high', 0))
                    valor_minimo = float(info.get('low', 0))
                    variacao = float(info.get('var', 0))
                    variacao_prc = float(info.get('pvar', 0))
                    timestamp = info.get('timestamp', '0')
                    
                    # Converter timestamp para data/hora
                    data_hora = datetime.fromtimestamp(int(timestamp)).strftime('%d/%m/%Y %H:%M:%S')
                    
                    # Determinar cor da variação
                    if variacao >= 0:
                        emoji_var = "📈"
                        tipo_var = "ALTA"
                    else:
                        emoji_var = "📉"
                        tipo_var = "QUEDA"
                    
                    self.resultado_text.config(state="normal")
                    self.resultado_text.delete(1.0, tk.END)
                    
                    resultado = f"""
COTAÇÃO DE MOEDAS:
{'='*60}
Moeda: {moeda} em relação ao Real (BRL)

{'='*60}
COTAÇÃO ATUAL:
{'='*60}
Valor Atual: R$ {valor_atual:.4f}
Máximo: R$ {valor_maximo:.4f}
Mínimo: R$ {valor_minimo:.4f}

{'='*60}
VARIAÇÃO:
{'='*60}
Variação (valor): {emoji_var} {variacao:+.4f}
Variação (%): {emoji_var} {variacao_prc:+.2f}%
Tipo: {tipo_var}

{'='*60}
DATA E HORA:
{'='*60}
Última Atualização: {data_hora}

{'='*60}
CONVERSÕES RÁPIDAS:
{'='*60}
1 {moeda} = R$ {valor_atual:.4f}
100 {moeda} = R$ {valor_atual * 100:.2f}
1.000 {moeda} = R$ {valor_atual * 1000:.2f}

{'='*60}
✅ Cotação obtida com sucesso!
"""
                    self.resultado_text.insert(tk.END, resultado)
                    self.resultado_text.config(state="disabled")
                else:
                    self.mostrar_erro("Erro", f"Moeda {moeda} não encontrada!")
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
        self.combo_moeda.set("USD - Dólar Americano")
        self.resultado_text.config(state="normal")
        self.resultado_text.delete(1.0, tk.END)
        self.resultado_text.config(state="disabled")

if __name__ == "__main__":
    janela = tk.Tk()
    app = ConsultorCotacao(janela)
    janela.mainloop()