import tkinter as tk
from tkinter import ttk
import monitor
import threading
import time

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

caixa_resultado = tk.Text(quadro_resultado, height=15, state='disabled', font=('Consolas', 10))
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

def escrever(texto):
    caixa_resultado.configure(state='normal')
    caixa_resultado.insert('end', texto + '\n')
    caixa_resultado.see('end')
    caixa_resultado.configure(state='disabled')

def limpar_resultado():
    caixa_resultado.configure(state='normal')
    caixa_resultado.delete('1.0', 'end')
    caixa_resultado.configure(state='disabled')

DESTINOS = ['1.1.1.1', '8.8.8.8', 'google.com', 'github.com']
sessao = []
parar_verificacao = threading.Event()

def executar_diagnostico():
    limpar_resultado()
    sessao.clear()
    botao_diagnostico.configure(state='disabled')
    botao_verificar.configure(state='disabled')

    falhas = []

    for destino in DESTINOS:
        ativo, tempo_ms = monitor.verificar_site(destino)
        monitor.registrar(destino, ativo, tempo_ms)
        sessao.append((destino, ativo, tempo_ms))

        if ativo:
            escrever(f'{destino:<15} online, latência: {tempo_ms:.1f} ms')
        else:
            escrever(f'{destino:<15} não está respondendo')
            falhas.append(destino)

        janela.update()

    escrever('')

    if not falhas:
        escrever('Todos os destinos responderam. Conexão OK.')
    elif len(falhas) == len(DESTINOS):
        escrever('Nenhum destino respondeu. Verifique sua conexão (Wi-Fi, cabo ou roteador).')
    else:
        lista = ', '.join(falhas)
        escrever(f'Conexão OK. Falha apenas em: {lista}')

    escrever('')
    escrever('Verificação finalizada.')

    arquivo_gerado = gerar_relatorio_txt()
    if arquivo_gerado:
        escrever(f'Relatório salvo em: {arquivo_gerado}')

    botao_diagnostico.configure(state='normal')
    botao_verificar.configure(state='normal')  

def parar_loop():
    parar_verificacao.set()
    botao_parar.configure(state='disabled')

def iniciar_verificacao_link():
    destino = entrada_link.get().strip()
    if not destino:
        escrever('Digite ou cole um link ou endereço antes de verificar.')
        return

    limpar_resultado()
    sessao.clear()
    parar_verificacao.clear()

    botao_diagnostico.configure(state='disabled')
    botao_verificar.configure(state='disabled')
    botao_parar.configure(state='normal')

    thread = threading.Thread(
        target=loop_verificacao,
        args=(destino,),
        daemon=True
    )
    thread.start()

def gerar_relatorio_txt(nome_arquivo='relatorio_sessao.txt'):
    if not var_relatorio.get():
        return None
    if not sessao:
        return None
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        arquivo.write('RELATÓRIO DE CONECTIVIDADE\n')
        arquivo.write('-' * 40 + '\n')

        for destino, ativo, tempo_ms in sessao:
            if ativo and tempo_ms is not None:
                linha = f'{destino:<25} | ONLINE | {tempo_ms:.1f} ms\n'
            else:
                linha = f'{destino:<25} | OFFLINE | Sem resposta\n'
            arquivo.write(linha)
    return nome_arquivo

def loop_verificacao(destino):
    while not parar_verificacao.is_set():
        ativo, tempo_ms = monitor.verificar_site(destino)
        monitor.registrar(destino, ativo, tempo_ms)
        sessao.append((destino, ativo, tempo_ms))

        if ativo:
            linha = f'{destino:<15} online, latência: {tempo_ms:.1f} ms'
        else:
            linha = f'{destino:<15} não está respondendo'

        janela.after(0, escrever, linha)

        for _ in range(10):
            if parar_verificacao.is_set():
                break
            time.sleep(0.1)



    janela.after(0, escrever, 'Verificação parada.')

    arquivo_gerado = gerar_relatorio_txt()
    if arquivo_gerado:
        janela.after(0, escrever, f'Relatório salvo em: {arquivo_gerado}')

    janela.after(0, lambda: botao_diagnostico.configure(state='normal'))
    janela.after(0, lambda: botao_verificar.configure(state='normal'))
    janela.after(0, lambda: botao_parar.configure(state='disabled'))
    
botao_diagnostico.configure(command=executar_diagnostico)
botao_verificar.configure(command=iniciar_verificacao_link)
botao_parar.configure(command=parar_loop)

janela.mainloop()

