
import os
import asyncio
import discord

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = int(os.environ["CHANNEL_ID"])

TUTORIAL = """
୨୧・**como comecar a dar rolls** ・୨୧

para comecar, siga essa ordem de comandos

**1. $limroul 1 1 1 1**
ajusta os limites dos personagens que podem aparecer nos seus rolls

**2. $wa 8x**
selecione o tipo de roll que deseja utilizar
voce pode usar outros tipos alem de wa, de acordo com sua preferencia

**3. $daily**
resgate sua recompensa diaria

**4. $rolls**
consulte seus rolls disponiveis

**5. $wa 8x**
agora e so aproveitar seus rolls e tentar conseguir seus personagens favoritos

୨୧・**boa sorte e divirtam-se** ・୨୧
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
    client = discord.Client(
        intents=discord.Intents.none()
    )

    try:
        await client.login(TOKEN)

        channel = await client.fetch_channel(CHANNEL_ID)

        if not isinstance(channel, discord.TextChannel):
            raise TypeError("O ID informado nao e de um canal de texto")

        print("Iniciando limpeza do canal...")

        async for message in channel.history(limit=None):
            try:
                await message.delete()
            except discord.NotFound:
                continue
            except discord.Forbidden:
                print(f"Nao foi possivel apagar a mensagem {message.id}")
                continue

        print("Canal limpo!")

        for parte in dividir_texto(TUTORIAL):
            await channel.send(parte)

        print("Tutorial publicado!")

    finally:
        await client.close()


asyncio.run(main())
