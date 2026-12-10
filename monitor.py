import socket
import time
import csv
import os
from urllib.parse import urlparse
from datetime import datetime

try:
    import msvcrt
except ImportError:
    msvcrt = None


ARQUIVO = 'historico.csv'
sites = ['google.com', 'github.com', 'instagram.com', 'twitch.tv', 'x.com']
intervalo = 10


def limpar_endereco(texto):
    texto = texto.strip()

    if not texto:
        return None

    if '://' not in texto:
        texto = 'https://' + texto

    partes = urlparse(texto)
    return partes.hostname


def verificar_site(endereco, porta=443):
    host = limpar_endereco(endereco)
    if not host:
        return (False, None)
    try:
        inicio = time.perf_counter()
        with socket.create_connection((host, porta), timeout=3):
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

def ler_tecla():
    if msvcrt and msvcrt.kbhit():
        return msvcrt.getwch().lower()
    return None

def esperar(segundos):
    fim = time.time() + segundos

    while time.time() < fim:
        tecla = ler_tecla()
        if tecla:
            return tecla
        time.sleep(0.1)

    return None

def aguardar_inicio():
    print('Pressione "c" a qualquer momento para encerrar o teste.')

    if msvcrt:
        while msvcrt.kbhit():
            msvcrt.getwch()


    input('Pressione Enter para iniciar...')
    print('')

def perguntar_sim_nao(pergunta):
    print(pergunta)

    while msvcrt.kbhit():
        msvcrt.getwch()
        
    while True:
        tecla = msvcrt.getwch().lower()

        if tecla == 's':
            return True
        if tecla == 'n':
            return False

def menu_terminal():
    print('Monitor de Conectividade')
    print('')

    while True:
        print('Tecle 1 para verificação automática.')
        print('Tecle 2 para verificar um site específico.')
        opcao = input('Escolha uma opção: ').strip()

        if opcao == '1':
            aguardar_inicio()

            encerrar = False

            while not encerrar:
                for site in sites:
                    ativo, tempo_ms = verificar_site(site)
                    registrar(site, ativo, tempo_ms)
                    
                    if ativo:
                        print(f'O site {site:<15} está ativo, latência: {tempo_ms:.1f} ms.' )
                    else:
                        print(f'O site {site:<15} não está respondendo.')

                    if ler_tecla() == 'c':
                        encerrar = True
                        break

                if not encerrar:
                    print('')
                    print(f'Aguardando {intervalo} segundos...')
                    print('')

                    if esperar(intervalo) == 'c':
                        encerrar = True

            
        elif opcao == '2':
            entrada = input('Cole o link desejado ou digite o endereço (ex: google.com):')
            site = limpar_endereco(entrada)

            if site is None:
                print('Endereço inválido.')
                continue

            aguardar_inicio()

            while True:
                ativo, tempo_ms = verificar_site(site)
                registrar(site, ativo, tempo_ms)

                if ativo:
                    print(f'O site {site} está ativo, com atraso de {tempo_ms:.1f} ms')
                else:
                    print(f'O site {site} está inativo/offline')

                if esperar(2) == 'c':
                    break

        else:
            print('Opção inválida')
            continue

        print('')
        print('Teste finalizado.')

        refazer = perguntar_sim_nao(
            'Escolha:\nVoltar ao menu (s)\nFechar o programa (n).'
        )

        if not refazer:
            break

    print('Programa Encerrado.')

if __name__ == '__main__':
    menu_terminal()