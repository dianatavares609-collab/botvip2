import requests
import time
from telegram import Bot

TOKEN = "8868555701:AAHEzdzpeuV6q0Nf_lE4quUb4PN6P5hz_fE"
CHAT_ID = "7346682103"
API_KEY = "bc7b51dd5a4931d627650bf0ccca9e10"

bot = Bot(token=TOKEN)

headers = {
    "x-apisports-key": API_KEY
}

def verificar_jogos():

    url = "https://v3.football.api-sports.io/fixtures?live=all"

    resposta = requests.get(url, headers=headers)

    dados = resposta.json()

    jogos = dados["response"]

    for jogo in jogos:

        time_casa = jogo["teams"]["home"]["name"]
        time_fora = jogo["teams"]["away"]["name"]

        minuto = jogo["fixture"]["status"]["elapsed"]

        gols_casa = jogo["goals"]["home"]
        gols_fora = jogo["goals"]["away"]

        total_gols = gols_casa + gols_fora

        # Estratégia
        if minuto >= 20 and total_gols == 0:

            mensagem = f"""
⚽ POSSÍVEL ENTRADA

🏠 {time_casa}
🆚 {time_fora}

⏱ {minuto} minutos

🔥 Mercado:
Over 0.5 HT
"""

            bot.send_message(
                chat_id=CHAT_ID,
                text=mensagem
            )

            print("Sinal enviado!")

while True:

    try:
        verificar_jogos()

    except Exception as erro:
        print(erro)

    time.sleep(60)