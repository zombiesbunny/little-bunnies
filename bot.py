
import os
import asyncio
import discord

TOKEN = os.environ["DISCORD_TOKEN"]
CHANNEL_ID = int(os.environ["CHANNEL_ID"])

TUTORIAL = """
୨୧・**como comecar a dar rolls** ・୨୧

**1. $limroul 1 1 1 1**
ajusta os limites dos personagens que podem aparecer

**2. $wa 8x**
escolha o tipo de roll que deseja utilizar
nao precisa ser necessariamente wa

**3. $daily**
resgate sua recompensa diaria

**4. $rolls**
consulte seus rolls disponiveis

**5. $wa 8x**
agora e so aproveitar seus rolls e tentar conseguir seus personagens favoritos

୨୧・**boa sorte e divirtam-se** ・୨୧
"""

async def main():
    intents = discord.Intents.none()
    intents.guilds = True
    intents.messages = True
    intents.message_content = True

    client = discord.Client(intents=intents)

    try:
        await client.login(TOKEN)
        channel = await client.fetch_channel(CHANNEL_ID)

        print("Enviando comando para a Kosame...")
        await channel.send("k!clear 1000000000")

        print("Aguardando a Kosame...")
        await asyncio.sleep(15)

        await channel.send(TUTORIAL)

        print("Tutorial publicado!")

    finally:
        await client.close()

asyncio.run(main())
