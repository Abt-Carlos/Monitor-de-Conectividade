# Monitor de Conectividade

Programa em Python que verifica se sites e servidores estão acessíveis, mede o tempo de conexão e registra cada medição em um arquivo CSV. Útil para acompanhar a estabilidade de uma conexão ou de um serviço e identificar quedas e lentidão.

## Funcionalidades

- Verificação automática de uma lista de sites, repetida em intervalos configuráveis
- Teste contínuo de um site específico, aceitando tanto o endereço (`google.com`) quanto um link completo (`https://github.com/usuario`)
- Registro de cada medição (data, site, status e latência) em `historico.csv`
- Encerramento do teste a qualquer momento com a tecla **C**
- Ao final de cada teste, opção de voltar ao menu ou fechar o programa

## Como executar

1. Instale o [Python 3](https://www.python.org/downloads/) (desenvolvido e testado com Python 3.11)
2. Baixe o projeto:
   ```
   git clone https://github.com/Abt-Carlos/Monitor-de-Conectividade.git
   cd Monitor-de-Conectividade
   ```
3. Execute o programa em um terminal (PowerShell, CMD ou o terminal do VS Code):
   ```
   python monitor.py
   ```

Não é necessário instalar nenhuma biblioteca externa.

## Como usar

Ao iniciar, escolha o tipo de teste:

- **1**: verificação automática dos sites da lista, repetida a cada 10 segundos
- **2**: medição contínua de um site à sua escolha, atualizada a cada 2 segundos

Pressione **C** para encerrar o teste. Em seguida, **S** volta ao menu e **N** fecha o programa.

## Exemplo de uso

```
O site google.com      está ativo, latência: 63.3 ms.
O site github.com      está ativo, latência: 59.7 ms.
O site instagram.com   está ativo, latência: 27.9 ms.
O site twitch.tv       está ativo, latência: 32.5 ms.
O site x.com           está ativo, latência: 30.5 ms.

Próxima verificação em 10 segundos. Pressione "c" para encerrar.
```

## Histórico das medições

Cada medição é salva em `historico.csv`, separada por ponto e vírgula, que abre direto no Excel:

```
data_hora;site;status;latencia_ms
09-12-2026 22:49:34;google.com;Online;63.3
09-12-2026 22:49:34;github.com;Online;59.7
09-12-2026 22:49:35;instagram.com;Online;27.9
09-12-2026 22:49:35;twitch.tv;Online;32.5
09-12-2026 22:49:35;x.com;Online;30.5

```

Quando o site não responde, a latência fica em branco.

## Observações

- O programa mede o tempo de **conexão com o servidor**, e não o carregamento de uma página. Se o servidor estiver no ar e a página específica der erro, o resultado continua sendo "Online".
- Ao colar um link completo, o programa testa apenas o servidor (domínio) do link.
- O encerramento por tecla usa a biblioteca `msvcrt`, disponível apenas no **Windows**.

## Tecnologias

Python 3, usando apenas a biblioteca padrão: `socket`, `time`, `csv`, `os`, `datetime`, `urllib` e `msvcrt`.

## Autor

Carlos Alberto da Silva
