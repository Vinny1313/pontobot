<h1 align="center">⏱️ pontobot</h1>

<p align="center">
  Bot de Discord que registra a jornada de trabalho da equipe com <b>Slash Commands</b><br/>
  e salva tudo automaticamente em uma planilha do <b>Google Sheets</b>.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/discord.py-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="discord.py"/>
  <img src="https://img.shields.io/badge/Google%20Sheets-34A853?style=for-the-badge&logo=googlesheets&logoColor=white" alt="Google Sheets"/>
</p>

---

## ✨ Funcionalidades

- Bate o ponto de **entrada** e **saída** direto no Discord.
- Calcula automaticamente o **total de horas** trabalhadas.
- Salva os registros em uma **planilha do Google Sheets**, pronta para consulta e relatórios.
- Consulta de **status** da jornada em andamento e **histórico** pessoal.
- Fuso horário de Manaus (`America/Manaus`).

## 💬 Comandos

| Comando | O que faz |
|---|---|
| `/entrada [observacao]` | Registra o horário de entrada. |
| `/saida [observacao]` | Registra o horário de saída e calcula o total trabalhado. |
| `/status` | Mostra se há jornada ativa e o tempo acumulado. |
| `/historico [quantidade]` | Exibe os seus últimos registros (padrão 5, máximo 15). |

## 📊 Estrutura da planilha

O bot cria o cabeçalho automaticamente na primeira execução:

| Data | UserID | Usuario | Hora Entrada | Hora Saida | Total Horas | Observacao |
|---|---|---|---|---|---|---|

## 🚀 Como rodar

### 1. Pré-requisitos
- Python 3.10 ou superior
- Uma conta no [Discord Developer Portal](https://discord.com/developers/applications)
- Um projeto no Google Cloud com as APIs **Google Sheets** e **Google Drive** ativadas

### 2. Clonar e instalar

```bash
git clone https://github.com/Vinny1313/pontobot.git
cd pontobot
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

### 3. Configurar o Discord
1. Crie uma aplicação no Developer Portal e adicione um **Bot**.
2. Copie o **token** do bot.
3. Em *Bot → Privileged Gateway Intents*, ative **Server Members Intent**.
4. Convide o bot ao servidor com os escopos `bot` e `applications.commands`.

### 4. Configurar o Google Sheets
1. No Google Cloud, crie uma **Service Account** e baixe a chave em JSON.
2. Salve o arquivo como `credentials.json` na raiz do projeto.
3. Crie uma planilha e **compartilhe com o e-mail da Service Account** (permissão de editor).
4. Copie o ID da planilha (trecho entre `/d/` e `/edit` na URL).

### 5. Variáveis de ambiente

Copie `.env.example` para `.env` e preencha:

```env
DISCORD_TOKEN=seu_token_aqui
SPREADSHEET_ID=id_da_sua_planilha
```

### 6. Executar

```bash
python bot.py
```

Quando aparecer `Bot online como ...`, os comandos já estão disponíveis no servidor.

## 🔒 Segurança

`.env` e `credentials.json` estão no `.gitignore`. **Nunca** publique o token do bot nem a chave da Service Account.

## 🧰 Stack

- [discord.py](https://discordpy.readthedocs.io/) 2.3
- [gspread](https://docs.gspread.org/) + google-auth
- pytz e python-dotenv

---

<p align="center">Feito por <a href="https://github.com/Vinny1313">Vinicius Gomes</a></p>
