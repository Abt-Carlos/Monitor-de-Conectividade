import socket

def verificar_site(endereco, porta = 443):
    try:
        socket.create_connection((endereco, porta), timeout=3)
        return True
    except OSError:
        return False

print('Monitor de Conectividade')
print('')

sites = ['google.com', 'github.com', 'site.invalid']

for site in sites:
    resultado = verificar_site(site)
    if resultado:
        print(f'O endereço {site} está no ar')
    else:
        print(f'O endereço {site} está inativo')




