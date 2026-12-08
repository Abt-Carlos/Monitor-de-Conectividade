import socket
import time


def verificar_site(endereco, porta = 443):
    try:
        inicio = time.perf_counter()
        socket.create_connection((endereco, porta), timeout=3)
        fim = time.perf_counter()

        tempo_ms = (fim - inicio) * 1000
        return (True, tempo_ms)
    
    except OSError:
        return (False, None)



print('Monitor de Conectividade')
print('')

sites = ['google.com', 'github.com', 'site.invalid']
intervalo = 10

while True:
    for site in sites:
        ativo, tempo_ms = verificar_site(site)
        if ativo:
            print(f'O endereço {site} está no ar, com atraso de {tempo_ms:.1f}')
        else:
            print(f'O endereço {site} está inativo')


    print(f'Aguardando {intervalo} segundos...')
    time.sleep(intervalo)




