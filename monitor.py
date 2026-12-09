import socket
import time
import csv
import os
from urllib.parse import urlparse
from datetime import datetime

ARQUIVO = 'historico.csv'

def limpar_endereco(texto):
    texto = texto.strip()

    if not texto:
        return None

    if '://' not in texto:
        texto = 'https://' + texto

    partes = urlparse(texto)
    return partes.hostname


def verificar_site(endereco, porta = 443):
    try:
        inicio = time.perf_counter()
        with socket.create_connection((endereco, porta), timeout=3):
            fim = time.perf_counter()

        tempo_ms = (fim - inicio) * 1000
        return (True, tempo_ms)
    
    except OSError:
        return (False, None)



def registrar(site, ativo, tempo_ms):
    agora = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    if ativo:
        status = 'Online'
        latencia = f'{tempo_ms:.1f}'
    else:
        status = 'Offline'
        latencia = ''
    arquivo_existe = os.path.exists(ARQUIVO)

    with open(ARQUIVO, mode='a', newline='', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo, delimiter=';')

        if not arquivo_existe:
            escritor.writerow(['data_hora', 'site', 'status', 'latencia_ms'])

        escritor.writerow([agora, site, status, latencia])


print('Monitor de Conectividade')
print('')

sites = ['google.com', 'github.com', 'instagram.com', 'twitch.tv', 'x.com']
intervalo = 10

print('Tecle 1 para verificação automática.')
print('Tecle 2 para verificar um site específico.')

opcao = input('Escolha uma opção: ').strip()

if opcao == '1':
    while True:
        for site in sites:
            ativo, tempo_ms = verificar_site(site)
            registrar(site, ativo, tempo_ms)
            if ativo:
                print(f'Site {site:<15} está ativo, latência: {tempo_ms:.1f}ms. ' )
            else:
                print(f'Site {site:<15} não está respondendo. ')
        
        print('')
        print(f'Aguardando {intervalo} segundos...')
        time.sleep(intervalo)
elif opcao == '2':
    entrada = input('Cole o link desejado ou digite o endereço (ex: google.com): ')
    site = limpar_endereco(entrada)

    if site is None:
        print('Endereço Inválido. ')

    else:
        ativo, tempo_ms = verificar_site(site)
        registrar(site, ativo, tempo_ms)

        if ativo:
            print(f'O site {site} está online, com atraso de {tempo_ms:.1f} ms')
        else:
            print(f'O site {site} está inativo/offline')

   
else:
    print('Opção inválida')