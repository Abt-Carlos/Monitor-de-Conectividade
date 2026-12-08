# Monitor de Conectividade em Python

Um script de linha de comando (CLI) simples e eficiente desenvolvido em Python para monitorar a disponibilidade e a latência de sites/servidores na rede, com suporte a histórico em arquivo CSV.

---

## 📌 Sobre o Projeto

Este projeto foi construído para simular um teste prático de suporte técnico e infraestrutura. O script verifica se um endereço de rede (ou site) está ativo via conexão de socket TCP na porta HTTPS (443) e calcula a latência da conexão em milissegundos.

---

## 🚀 Funcionalidades

- **Menu Interativo:**
  - **Opção 1 (Verificação Automática):** Percorre uma lista predefinida de sites continuamente em um intervalo configurável de tempo.
  - **Opção 2 (Verificação Pontual):** Permite que o usuário digite um endereço específico (ex: `google.com`) para realizar um teste imediato.
- **Medição de Latência:** Mede o tempo de resposta do servidor em milissegundos (`ms`) com alta precisão usando `time.perf_counter()`.
- **Registro de Histórico (Log em CSV):** Grava automaticamente o resultado de cada teste (Data/Hora, Site, Status e Latência) no arquivo local `historico.csv`.
- **Tratamento de Exceções:** Trata falhas de conexão (`OSError`) de forma amigável, identificando instabilidades sem interromper a execução do programa.

---

## 🛠️ Tecnologias e Conceitos Utilizados

- **Python 3** (Módulos da biblioteca padrão: `socket`, `time`, `datetime`).
- **Manipulação de Arquivos:** Leitura e escrita com `open()`, gerenciadores de contexto (`with`), e formato `.csv`.
- **Estruturas de Dados e Controle:** Listas, laços de repetição (`while`, `for`), condicionais (`if/elif/else`) e interatividade no terminal via `input()`.
- **Git & GitHub:** Controle de versão e exclusão de logs locais com `.gitignore`.

---

## 💻 Como Executar

Este projeto utiliza **apenas a biblioteca padrão do Python**, portanto não é necessário instalar nenhum pacote ou dependência externa via `pip`.

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.x** instalado na sua máquina.

### 2. Passo a Passo no Terminal

```bash
# Passo 1: Abra o terminal e navegue até a pasta onde está o projeto
cd /caminho/para/seu/projeto

# Passo 2: Execute o script com o comando do Python
python monitor.py

# Observação: Em sistemas Linux ou macOS, utilize 'python3 monitor.py' se o comando acima não funcionar.
```

### 3. Utilizando o Programa

1. Ao executar o script, escolha uma das opções do menu:
   - Digite `1` e pressione `Enter` para a **Verificação Automática**.
   - Digite `2` e pressione `Enter` para testar um **Site Específico**.
2. Para interromper a verificação automática (Opção 1), pressione `Ctrl + C` no terminal.

---

## 📝 Estrutura do Arquivo de Histórico (`historico.csv`)

Cada verificação gera uma nova linha no arquivo local `historico.csv`:

```text
Data/Hora: 08-12-2026 17:30:00; Site: google.com; Status: Online; Latência: 25.4ms
```

---

## 👨‍💻 Aprendizados e Evolução

1. Conexões de rede em nível de transporte usando o módulo `socket`.
2. Tratamento de exceções e erros de rede com blocos `try/except`.
3. Sanitização de entradas do usuário usando o método `.strip()`.
4. Boas práticas de controle de versão com Git e arquivos de exclusão `.gitignore`.