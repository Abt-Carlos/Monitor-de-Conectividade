import socket
import time
from datetime import datetime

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
        latencia = 'N/A '
    linha = f'Data/Hora: {agora}; Site: {site}; Status: {status}; Latência: {latencia}ms\n'
    with open('historico.csv', mode='a', encoding='utf-8') as arquivo:
        arquivo.write(linha)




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

        print(f'Aguardando {intervalo} segundos...')
        time.sleep(intervalo)
elif opcao == '2':
    site = input('Digite o endereço desejado (ex: google.com): ').strip()
    ativo, tempo_ms = verificar_site(site)
    registrar(site, ativo, tempo_ms)

    if ativo:
        print(f'O site {site} está online, com atraso de {tempo_ms:.1f} ms.')
    else:
        print(f'O site {site} está inativo/offline.')
else:
    print('Opção inválida')