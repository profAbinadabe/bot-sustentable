import discord
from discord.ext import commands
import os
import random
import requests
import token

# Configuracoes do bot e inicializacao
intents = discord.Intents.default()
intents.message_content = True

# Criacao do bot
bot = commands.Bot(command_prefix='!', intents=intents)

# Dicionario de decomposicao
tempos_decomposicao = {
    "papel": "2 a 6 meses",
    "plastico": "400 anos",
    "vidro": "1000 anos"
}

# Dicionario de dicas sobre reciclagem
dicas_reciclagem = {
    "papel": "RECICLAVEL: Lixeira Azul = Evite amassar, molhar, queimar e rasgar o papel.",
    "plastico": "RECICLAVEL: Lixeira Vermelha = Lave as embalagens, retire eventuais resíduos.",
    "vidro": "RECICLAVEL: Lixeira Verde = Lave os vidros, se estiver quebrado, embrulhe em um jornal para evitar acidentes."
}

# Lista de dicas econológicas
dicas_ecologicas = [
    "Feche a torneiro enquanto escova os dentes para economizar água.",
    "Apague as luzes quando não houver ninguém no ambiente.",
    "Use sacolas reutilizáveis para fazer compras."
]

'''
==================
COMANDOS DO BOT
==================
'''

@bot.event
async def on_ready():
    print(f'Logado como {bot.user} (ID: {bot.user.id})')
    print('O bot ecológico está pronto para te ajudar.')

@bot.command('help')
async def help(ctx):
    '''Comando de ajuda para listar os comandos do bot disponíveis.'''
    mensagem = (
        "🌿 **Olá! Eu sou o EcoBot, seu assistente de sustentabilidade!* 🌿\n\n"
        "Aqui estão os comandos que você pode usar para ajudar o planeta:\n"
        "`$reciclar [material]` - Descubra como descartar um material (ex: papel, plastico).\n"
        "`$decomposicao [material]` - Saiba quanto tempo um material leva para sumir na natureza.\n"
        "`$dica` - Receba uma dica aleatória para ajudar o meio ambiente no dia a dia.\n"
        "`$artesanato` - Receba uma ideia legal de artesanato com materiais recicláveis."
    )
    await ctx.send(mensagem)

@bot.command('recycle')
async def recycle(ctx, material: str):
    '''Explica como reciclar um material específico.'''
    material = material.lower()
    if material in dicas_reciclagem:
        await ctx.send(f'**{material.capitalize()}:** {dicas_reciclagem[material]}')
    else:
        await ctx.send(f'Desculpe, não tenho informações.')
        
bot.run(token.KEY)
