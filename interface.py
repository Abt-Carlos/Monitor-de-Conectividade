import tkinter as tk
from tkinter import ttk
import monitor

janela = tk.Tk()
janela.title('Monitor de Conectividade')
janela.geometry('600x500')

titulo = ttk.Label(janela, text='Monitor de Conectividade', font=('Segoe UI', 16, 'bold'))
titulo.pack(pady=10)

botao_diagnostico = ttk.Button(janela, text='Diagnostico rápido')
botao_diagnostico.pack(pady=5)

rotulo_link = ttk.Label(janela, text='Cole o link ou digite o endereço:')
rotulo_link.pack(pady=(15, 2))

linha_link = ttk.Frame(janela)
linha_link.pack()

entrada_link = ttk.Entry(linha_link, width=40)
entrada_link.pack(side='left', padx=5)

botao_verificar = ttk.Button(linha_link, text='Verificar')
botao_verificar.pack(side='left')

quadro_resultado = ttk.Frame(janela)
quadro_resultado.pack(fill='both', expand=True, padx=10, pady=10)

caixa_resultado = tk.Text(quadro_resultado, height=15, state='disabled')
barra = ttk.Scrollbar(quadro_resultado)

caixa_resultado.configure(yscrollcommand=barra.set)
barra.configure(command=caixa_resultado.yview)

barra.pack(side='right', fill='y')
caixa_resultado.pack(side='left', fill='both', expand=True)

var_relatorio = tk.BooleanVar()
check_relatorio = ttk.Checkbutton(
    janela, text='Gerar relatório (.txt) ao final', variable=var_relatorio
)
check_relatorio.pack()

botao_parar = ttk.Button(janela, text='Parar', state='disabled')
botao_parar.pack(pady=10)

janela.mainloop()

