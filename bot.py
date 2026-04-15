import discord
from discord import app_commands
from discord.ext import commands
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import pytz
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN            = os.getenv("DISCORD_TOKEN")
SPREADSHEET_ID   = os.getenv("SPREADSHEET_ID")
CREDENTIALS_FILE = "credentials.json"
TIMEZONE         = "America/Manaus"

SCOPES = ["https://www.googleapis.com/auth/spreadsheets","https://www.googleapis.com/auth/drive"]
creds  = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
gc     = gspread.authorize(creds)
sheet  = gc.open_by_key(SPREADSHEET_ID).sheet1

def agora():
    return datetime.now(pytz.timezone(TIMEZONE))

def formatar_dt(dt):
    return dt.strftime("%d/%m/%Y"), dt.strftime("%H:%M:%S")

def buscar_entrada_aberta(user_id):
    registros = sheet.get_all_values()
    for i in range(len(registros)-1, 0, -1):
        row = registros[i]
        if row[1] == user_id and row[4] == "":
            return i + 1
    return None

def calcular_horas(entrada_str, saida_str):
    fmt = "%H:%M:%S"
    diff = datetime.strptime(saida_str, fmt) - datetime.strptime(entrada_str, fmt)
    total = int(diff.total_seconds())
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

@bot.event
async def on_ready():
    if sheet.row_count == 0 or sheet.cell(1,1).value != "Data":
        sheet.insert_row(["Data","UserID","Usuario","Hora Entrada","Hora Saida","Total Horas","Observacao"], index=1)
    await tree.sync()
    print(f"Bot online como {bot.user} | Planilha conectada")

@tree.command(name="entrada", description="Registra seu horario de entrada")
@app_commands.describe(observacao="Observacao opcional")
async def entrada(interaction: discord.Interaction, observacao: str = ""):
    user_id = str(interaction.user.id)
    if buscar_entrada_aberta(user_id):
        await interaction.response.send_message("Voce ja tem uma entrada aberta. Use /saida primeiro.", ephemeral=True)
        return
    dt = agora()
    data, hora = formatar_dt(dt)
    sheet.append_row([data, user_id, str(interaction.user.name), hora, "", "", observacao])
    embed = discord.Embed(title="Entrada Registrada", color=discord.Color.green())
    embed.add_field(name="Usuario", value=interaction.user.name, inline=True)
    embed.add_field(name="Data", value=data, inline=True)
    embed.add_field(name="Hora", value=hora, inline=True)
    await interaction.response.send_message(embed=embed)

@tree.command(name="saida", description="Registra seu horario de saida")
@app_commands.describe(observacao="Observacao opcional")
async def saida(interaction: discord.Interaction, observacao: str = ""):
    user_id = str(interaction.user.id)
    linha = buscar_entrada_aberta(user_id)
    if not linha:
        await interaction.response.send_message("Nenhuma entrada aberta. Use /entrada primeiro.", ephemeral=True)
        return
    dt = agora()
    data, hora = formatar_dt(dt)
    row_data = sheet.row_values(linha)
    total = calcular_horas(row_data[3], hora)
    sheet.update_cell(linha, 5, hora)
    sheet.update_cell(linha, 6, total)
    embed = discord.Embed(title="Saida Registrada", color=discord.Color.red())
    embed.add_field(name="Usuario", value=interaction.user.name, inline=True)
    embed.add_field(name="Total trabalhado", value=total, inline=True)
    await interaction.response.send_message(embed=embed)

@tree.command(name="status", description="Verifica se voce tem entrada ativa")
async def status(interaction: discord.Interaction):
    linha = buscar_entrada_aberta(str(interaction.user.id))
    if linha:
        hora_entrada = sheet.row_values(linha)[3]
        _, hora_atual = formatar_dt(agora())
        em_campo = calcular_horas(hora_entrada, hora_atual)
        embed = discord.Embed(title="Voce esta em jornada", color=discord.Color.green())
        embed.add_field(name="Entrada em", value=hora_entrada, inline=True)
        embed.add_field(name="Tempo acumulado", value=em_campo, inline=True)
    else:
        embed = discord.Embed(title="Sem jornada ativa", description="Use /entrada para iniciar.", color=discord.Color.greyple())
    await interaction.response.send_message(embed=embed, ephemeral=True)

@tree.command(name="historico", description="Exibe seus ultimos registros")
@app_commands.describe(quantidade="Quantos registros exibir (padrao 5)")
async def historico(interaction: discord.Interaction, quantidade: int = 5):
    user_id = str(interaction.user.id)
    meus = [r for r in sheet.get_all_values()[1:] if r[1] == user_id]
    if not meus:
        await interaction.response.send_message("Nenhum registro encontrado.", ephemeral=True)
        return
    embed = discord.Embed(title=f"Historico de {interaction.user.name}", color=discord.Color.blue())
    for r in meus[-min(quantidade,15):][::-1]:
        embed.add_field(name=f"{r[0]}", value=f"Entrada: `{r[3]}` | Saida: `{r[4] or 'aberto'}` | Total: `{r[5] or '-'}`", inline=False)
    await interaction.response.send_message(embed=embed, ephemeral=True)

bot.run(TOKEN)