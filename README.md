# Monitor de Conectividade

Programa em Python com interface gráfica (`tkinter`) que verifica se sites, IPs e servidores estão acessíveis, mede o tempo de conexão (latência) e registra cada medição em histórico CSV, com opção de gerar um relatório `.txt` ao final da sessão. Útil para acompanhar a estabilidade da conexão ou de serviços e identificar quedas e lentidão.

## Funcionalidades

- **Diagnóstico rápido** de uma lista de destinos padrão (`1.1.1.1`, `8.8.8.8`, `google.com`, `github.com`) com resumo final do status da conexão
- **Monitoramento contínuo de um link ou endereço específico**, aceitando domínio simples (`google.com`), IP ou URL completa (`https://www.youtube.com/watch?v=...`)
- **Limpeza automática de endereços** (`urlparse`) para extrair o host antes de abrir a conexão na porta `443`
- **Interface não bloqueante** usando `threading`, `threading.Event` e `janela.after()`, permitindo interromper o monitoramento a qualquer momento pelo botão **Parar**
- **Registro contínuo** de cada verificação em `historico.csv` via `monitor.py`
- **Exportação opcional de relatório em `.txt`** (`relatorio_sessao.txt`) ao final da execução quando a caixa **"Gerar relatório (.txt) ao final"** está marcada

## Como executar

1. Instale o [Python 3](https://www.python.org/downloads/) (desenvolvido e testado com Python 3.11)
2. Baixe o projeto:
   ```bash
   git clone https://github.com/Abt-Carlos/Monitor-de-Conectividade.git
   cd Monitor-de-Conectividade
   ```
3. Execute a interface gráfica em um terminal (PowerShell, CMD ou terminal do VS Code):
   ```bash
   python interface.py
   ```

Não é necessário instalar nenhuma biblioteca externa.

## Como usar

1. **Diagnóstico rápido:** clique em **Diagnostico rápido** para testar os destinos padrão e ver o resumo na área de resultados.
2. **Link ou endereço específico:** cole uma URL ou digite um domínio/IP no campo de texto e clique em **Verificar**. O monitoramento roda em ciclo (com intervalo de 1 segundo entre checagens) até você clicar em **Parar**.
3. **Relatório da sessão:** marque **Gerar relatório (.txt) ao final** antes de iniciar caso queira salvar um resumo da sessão em `relatorio_sessao.txt`.

## Exemplo de saída na interface

```text
https://www.youtube.com/watch?v=E2vONfzoyRI online, latência: 84.0 ms
https://www.youtube.com/watch?v=E2vONfzoyRI online, latência: 83.9 ms
https://www.youtube.com/watch?v=E2vONfzoyRI online, latência: 18.3 ms
Verificação parada.
Relatório salvo em: relatorio_sessao.txt
```

## Histórico e relatórios

- **Histórico contínuo (`historico.csv`):** cada verificação é registrada por meio do `monitor.py` com data/hora, destino, status e latência em milissegundos (quando aplicável).
- **Relatório da sessão (`relatorio_sessao.txt`):** gerado quando a opção está marcada e há itens na sessão, listando cada destino testado com status (`ONLINE` ou `OFFLINE`) e latência.

Arquivos gerados localmente como `historico.csv`, `relatorio_sessao.txt` e `__pycache__/` ficam ignorados no `.gitignore`.

## Observações

- O programa mede o tempo de **conexão TCP** (porta `443`), e não o carregamento completo de uma página HTTP.
- Ao informar um link completo, o programa extrai e testa o servidor/domínio correspondente.

## Tecnologias

Python 3, utilizando apenas a biblioteca padrão: `tkinter` (`ttk`), `threading`, `time`, `socket`, `urllib.parse`, `csv`, `os` e `datetime`.

## Autor

Carlos Alberto da Silva