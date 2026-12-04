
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
        raise ValueError("Adicione seu tutorial antes de executar")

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
