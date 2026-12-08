import socket

def verificar_site(endereco, porta = 443):
    try:
        socket.create_connection((endereco, porta), timeout=3)
        return True
    except OSError:
        return False

site = input('Digite o site desejado: ')
resultado = verificar_site(site)

if resultado:
    print(f'O endereço {site} está no ar')

else:
    print(f'O endereço {site} está inativo')