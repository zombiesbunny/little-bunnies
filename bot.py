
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

async def limpar_canal(channel):
    mensagens_recentes = []
    mensagens_antigas = []

    print("Buscando mensagens...")

    async for mensagem in channel.history(limit=None):
        if mensagem.created_at.timestamp() > (
            discord.utils.utcnow().timestamp() - 14 * 24 * 60 * 60
        ):
            mensagens_recentes.append(mensagem)
        else:
            mensagens_antigas.append(mensagem)

    print(f"Mensagens recentes: {len(mensagens_recentes)}")
    print(f"Mensagens antigas: {len(mensagens_antigas)}")

    for inicio in range(0, len(mensagens_recentes), 100):
        lote = mensagens_recentes[inicio:inicio + 100]

        if len(lote) == 1:
            await lote[0].delete()
        elif lote:
            await channel.delete_messages(lote)

        print(f"Lote apagado: {inicio + len(lote)}")

    for mensagem in mensagens_antigas:
        try:
            await mensagem.delete()
        except discord.NotFound:
            continue

    print("Limpeza concluida!")


async def main():
    intents = discord.Intents.none()
    client = discord.Client(intents=intents)

    try:
        await client.login(TOKEN)

        channel = await client.fetch_channel(CHANNEL_ID)

        if not isinstance(channel, discord.TextChannel):
            raise TypeError("O canal informado nao e um canal de texto")

        await limpar_canal(channel)

        await channel.send(TUTORIAL)

        print("Tutorial publicado!")

    finally:
        await client.close()


asyncio.run(main())
