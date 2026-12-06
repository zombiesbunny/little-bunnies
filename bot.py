
import os
import asyncio
import discord

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = int(os.environ["CHANNEL_ID"])

# COLOQUE SEU TUTORIAL ENTRE AS ASPAS
TUTORIAL = """
COLOQUE AQUI O SEU TUTORIAL DA MUDA
"""

def dividir_texto(texto, limite=1900):
    partes = []

    while len(texto) > limite:
        corte = texto.rfind("\n", 0, limite)

        if corte <= 0:
            corte = limite

        partes.append(texto[:corte])
        texto = texto[corte:].lstrip()

    if texto:
        partes.append(texto)

    return partes


async def main():
    if "COLOQUE AQUI" in TUTORIAL:
        raise ValueError("୨୧・**como começar a dar rolls** ・୨୧

╭・01 — primeiro ative o limroul

`$limroul 1 1 1 1`

│ 02 — utilize seus rolls iniciais

`$wa` ou `$ha` ou `$ma`

faça 8 rolls utilizando o comando de sua preferência

│ 03 — depois utilize o daily

`$daily`

│ 04 — agora utilize seus rolls disponíveis

`$rolls`

│ 05 — faça mais 8 rolls

`$wa` ou `$ha` ou `$ma`

╰・♡ você não precisa utilizar necessariamente o `$wa` cada comando possui uma categoria diferente

`$wa` — personagens femininas de animes e mangás

`$ha` — personagens masculinos de animes e mangás

`$ma` — personagens de ambos os gêneros

`$wg` — personagens femininas de jogos

`$hg` — personagens masculinos de jogos

`$mg` — personagens de ambos os gêneros em jogos")

    client = discord.Client(
        intents=discord.Intents.none()
    )

    try:
        await client.login(TOKEN)

        channel = await client.fetch_channel(CHANNEL_ID)

        if not isinstance(channel, discord.TextChannel):
            raise TypeError("O canal informado nao e um canal de texto")

        print("Iniciando limpeza...")

        async for message in channel.history(limit=None):
            await message.delete()

        print("Canal limpo!")

        for parte in dividir_texto(TUTORIAL):
            await channel.send(parte)

        print("Tutorial publicado!")

    finally:
        await client.close()


asyncio.run(main())
