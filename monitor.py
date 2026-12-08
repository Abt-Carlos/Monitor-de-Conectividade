import socket

print('Monitor de Conectividade')

endereco = 'siteinexistente123.com' 
porta = 443

try:
    socket.create_connection((endereco, porta), timeout=3)
    print(f'{endereco} está no ar.')

except OSError:
    print(f'{endereco} está fora do ar.')