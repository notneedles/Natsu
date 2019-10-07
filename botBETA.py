from discord.ext import commands, tasks 
import discord
from random import choice, randint
from itertools import cycle
import asyncio
from datetime import timedelta
import sqlite3
import json
import math
import re
import os 
import sys
import aiohttp
from discord.utils import get
from discord.voice_client import VoiceClient
from discord.ext.commands import Bot

client = commands.Bot(command_prefix = 'n:')
client.remove_command('help')

status = cycle(['𝐍𝐀𝐓𝐒𝐔 | n:help', 'Prefix \"n:\"', '(PYTHON)', 'version 1.3(beta)'])

@client.event
async def on_ready():
    change_status.start()
    print('Bot prêt pour l\'action !')
    print('------------')
    print(client.user.name)
    print('------------')

@tasks.loop(seconds=2)
async def change_status():
    await client.change_presence(activity=discord.Game(next(status))) #type=1, name='n:help | ZELEPH', url='https://twitch.tv/needles_t')) #(next(status))) #Game, Spotify, Streaming,Activity(dnd(ne pas deranger), idle(absent), online, invisible) discord.Game/Acitvity

@client.command()
@commands.has_permissions(clear_messages =None)
async def clear(ctx, amount:int):
    if ctx.message.author.guild_permissions.manage_messages:
        await ctx.channel.purge(limit=amount)
    else:
        await ctx.send("`Je ne peut pas effectué cette commande car tu n'a pas la permission de me contrôler!`")

@clear.error
async def clear_error(ctx, error):
    if ctx.message.author.guild_permissions.manage_messages:
        if isinstance(error, commands.MissingRequiredArgument):
            await ctx.send('`S\'il vous plaîs spécifier un nombre de message à supprimer.`')
        else:
            await ctx.send("`Je ne peut pas effectué cette commande car tu n'a pas la permission de me contrôler!`")

@client.event
async def on_member_join(member):
    print(f'{member} viens de rejoindre le serveur.')

@client.event
async def on_member_remove(member):
    print(f'{member} viens de quitter le serveur.')

@client.event
async def on_command_error(ctx, error):
        if isinstance(error, commands.CommandNotFound):
            await ctx.send('`Commande inexistante.`')

@client.command()
async def ping(ctx):
    await ctx.send(f'Pong! {round(client.latency * 1000)}ms')

@client.command()
@commands.has_permissions(administrator=True)
async def kick(ctx, member : discord.Member, *, reason=None):
    if ctx.message.author.guild_permissions.administrator:
        await member.kick(reason=reason)
    else:
        await ctx.send("`Je ne peut pas effectué cette commande car tu n'a pas la permission de me contrôlen:`")

@client.command()
@commands.has_permissions(administrator=True)
async def ban(ctx, member : discord.Member, *, reason=None):
    if ctx.message.author.guild_permissions.administrator:
        await member.ban(reason=reason)
    else:
        await ctx.send("`Je ne peut pas effectué cette commande car tu n'a pas la permission de me contrôlen:`")

@client.command()
@commands.has_permissions(administrator=None)
async def unban(ctx, *, member):
    if ctx.message.author.guild_permissions.administrator:
        
        banned_users = await ctx.guild.bans()
        member_name, member_discriminator = member.split('#')

    for ban_entry in banned_users:
        user = ban_entry.user

        if (user.name, user.discriminator) == (member_name, member_discriminator):
            await ctx.guild.unban(user)
            await ctx.send(f'Unbanned {user.name}#{user.discriminator}') 
            return
    else:
        await ctx.send("`Je ne peut pas effectué cette commande car tu n'a pas la permission de me contrôlen:`")

@client.command()
async def mp(ctx):
    await ctx.author.send('`Ceci est une commande en cours de développement.`')
    await ctx.send("`Le message vous a bien était envoyer!`")

@client.command()
@commands.has_permissions(administrator=True)
async def mute(ctx, member: discord.Member=None):

    if ctx.message.author.guild_permissions.administrator:

        role = discord.utils.get(ctx.guild.roles, name="Muted")

    if not member:
        await ctx.send("`Veuillez spécifiez un utilisateur`")
        return
    await member.add_roles(role)
    await ctx.send("`Role rajouté à l'utilisateur spécifié!`")

@client.command()
@commands.has_permissions(administrator=True)
async def unmute(ctx, member: discord.Member=None):

    if ctx.message.author.guild_permissions.administrator:

        role = discord.utils.get(ctx.guild.roles, name="Muted")

        if not member:
            await ctx.send("`Veuillez spécifiez un utilisateur!`")
            return
        await member.remove_roles(role)
        await ctx.send("`Role supprimé à l'utilisateur spécifié!`")

@mute.error
async def unmute_error(ctx, error):
    if isinstance(error, commands.CheckFailure):
        await ctx.send("Vous avez pas la permission d'use la commande!")

@client.command()
async def help(ctx):

    embed = discord.Embed(
    title='__**<a:blob_avec_nitro:622807555772645376>Ceci est la CATÉGORIE n°1 - Aide et Documentations<a:blob_avec_nitro:622807555772645376>**__', 
    colour = discord.Colour.blue()
    )
  
    embed.add_field(name="`n:help`", value="Vous êtes en ce moment dans la page __**HELP**__!", inline=False)
    embed.add_field(name="`n:hadmin`", value="Cela permet d'accedé à la catégorie d'aide secondaire(__**admin**__).", inline=True)
    embed.add_field(name="`n:multiply`", value="Le bot peut multiplier des nombres entre eux __**CALCULATRICE**__.")
    embed.add_field(name='`n:add_bot`', value='Cela affiche le lien permettant d\'ajouté le __**bot**__ à votre serveur.', inline = True)
    embed.add_field(name="`n:command_channel`", value="Cela permet d'envoyer un message en __**embed**__ au channel de commande du serveur.")
    embed.add_field(name="`n:give_role`", value="Donne le __**ROLE**__ admin à l'utilisateur mentionné !")
    embed.add_field(name="`n:mp`", value="Cela permet d'envoyer un message en __**mp**__ à l'auteur de ce message.")
    embed.add_field(name="`n:ping`", value="Grâce à cette commande vous saurez combien vous avez de __**ms**__!")
    embed.set_thumbnail(url='https://static.wixstatic.com/media/e80af7_14fadb51b8a14d84896e24534739d15c~mv2.gif')
    
    await ctx.send(embed=embed)

@client.command()
async def hadmin(ctx):

    embed = discord.Embed(
    title='__**<a:blob_avec_nitro:622807555772645376>Ceci est la CATÉGORIE n°2 - Adminsitrations<a:blob_avec_nitro:622807555772645376>**__', 
    colour = discord.Colour.blue()
    )
  
    embed.add_field(name="`n:hadmin`", value="Vous êtes en ce moment dans la page __**HADMIN**__!", inline=True)
    embed.add_field(name="`n:help`", value="Cela permet d'accedé à la catégorie d'aide principale(__**help**__).", inline=True)
    embed.add_field(name='`n:clear`', value='Cette commande permet de __**clear**__ le nombre de message désiré(e).')
    embed.add_field(name='`n:ban`', value='Cette commande permet de __**ban**__ la personne mentionné(e).')
    embed.add_field(name='`n:unban`', value='Cette commande permet de __**unban**__ l\'utilisateur voulu(e).')
    embed.add_field(name='`n:kick`', value='Cette commande permet de __**kick**__ l\'utilisateur voulu(e).')
    embed.add_field(name='`n:mute`', value='Cette commande permet de __**mute**__ l\'utilisateur voulu(e).')
    embed.add_field(name='`n:unmute`', value='Cette commande permet de __**unmute**__ l\'utilisateur voulu(e).')
    embed.add_field(name="`n:warn`", value="Crée un channel `warn_logs` et __**warn**__ l'utlisateur voulu(e).")
    embed.set_thumbnail(url='https://static.wixstatic.com/media/e80af7_14fadb51b8a14d84896e24534739d15c~mv2.gif')
    
    await ctx.send(embed=embed)


@client.command()
async def add_bot(ctx):

    embed = discord.Embed(
    title='__**<a:blob_avec_nitro:622807555772645376>Pour ajouté le bot suivez cet instruction(CATÉGORIE n°3)<a:blob_avec_nitro:622807555772645376>**__', 
    colour = discord.Colour.blue()
    )
  
    embed.add_field(name="__`n:add_bot`__", value="Vous êtes en ce moment dans la page __**ADD_BOT**__!", inline=True)
    embed.add_field(name="__`lien`__", value="__**Voici le lien permettant d'ajouter mon bot:**__  __**http://bit.ly/NeedlesBotBETA**__", inline=True)
    embed.set_thumbnail(url='https://static.wixstatic.com/media/e80af7_14fadb51b8a14d84896e24534739d15c~mv2.gif')
    
    await ctx.send(embed=embed)

@client.command()
@commands.has_permissions(administrator=True)
async def give_role(ctx, member: discord.Member=None):

    if ctx.message.author.guild_permissions.administrator:

        role = discord.utils.get(ctx.guild.roles, name="⚡ Administrateur")

    if not member:
        await ctx.send("`Veuillez spécifiez un utilisateur`")
        return
    await member.add_roles(role)
    await ctx.send("`Role rajouté à l'utilisateur spécifié!`")

@client.command()
@commands.has_permissions(administrator=True)
async def warn(ctx, message, member:discord.Member, *, arg):
    await ctx.message.delete()
        
    author = ctx.author
    guild = ctx.guild
    channel = get(guild.text_channels, name='warn-logs')

    if channel is None:
        channel = await guild.create_text_channel('warn-logs')

    embed = discord.Embed(
    title='__**<a:flche_nitro:622898438064963584>WARN - Tu n\'as pas été sage!!<a:fleche_gauche:628246014133796891>**__',
    description=f'__**Victime du warn:**__ {member.mention}(TOI)',
    colour = discord.Colour.blue()
    )
  
    embed.add_field(name="`Raison(s):`", value=f'__**{arg}!**__') 
    embed.add_field(name="`Auteur du warn:`", value=f'{author.mention}!')
    embed.add_field(name="`Comment ce le faire retirer:`", value=f'Tu penses que le __**warn**__ est là par erreur!(je pense pas mdrr)C\'est simple contacte le support du serveur __**MOLO**__ ou sinon porte plainte dans le channel __**🚨plaintes-soucis**__!')
    
    await member.send(embed=embed)

    embed = discord.Embed(
    title='__**<a:flche_nitro:622898438064963584>WARN - Tu n\'as pas été sage!!<a:fleche_gauche:628246014133796891>**__',
    description=f'__**Victime du warn:**__ {member.mention}',
    colour = discord.Colour.blue()
    )
  
    embed.add_field(name="`Raison(s):`", value=f'__**{arg}!**__') 
    embed.add_field(name="`Auteur du warn:`", value=f'{author.mention}!')
    
    await channel.send(embed=embed)

@client.command()
@commands.has_permissions(administrator=True)
async def make_channel(ctx):

    channel = get(ctx.guild.text_channels, name='needles')

    if channel is None:
        channel = await ctx.guild.create_text_channel('needles')
    await ctx.send('__`Le channel du nom de :needles: à bien était crée.`__')

@client.command()
@commands.has_permissions(administrator=True)
async def delete_channel(ctx):

    channel = get(ctx.guild.text_channels, name='needles')

    if channel is None:
        channel = await ctx.guild.delete_channel('needles')
    await ctx.send('__`Le channel du nom de :needles: à bien était supprimé.`__')

@client.command()
async def command_channel(ctx):
    if ctx.message.author.guild_permissions.administrator:

        await ctx.message.delete()

    if ctx.message.author.guild_permissions.administrator:

        embed = discord.Embed(
        title='__**<a:blob_avec_nitro:622807555772645376>CECI EST UN CHANNEL DE COMMANDES<a:blob_avec_nitro:622807555772645376>**__', 
        colour = discord.Colour.blue()
        )
    
    await ctx.send(embed=embed)

@client.command()
async def a(ctx):
    await ctx.send('B')

@client.command()
async def C(ctx):
    await ctx.send('D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z')

@client.command()
async def un(ctx):
    await ctx.send('deux')

@client.command()
async def trois(ctx):
    await ctx.send('quatre,cinque,six,sept,huit,neuf,dix,onze,douze,treize,quatorze,quinze,seize,dix sept,dix huit,dix neuf,vingt')

@client.command(pass_context=True)
async def join(ctx):
    channel = ctx.message.author.voice.channel
    await channel.connect()
    await ctx.send('`Je me suis connecter avec succès!`')

@client.command()
async def multiply(ctx, a: int, b: int):
    await ctx.send(a*b)

client.run("NTMzOTg5NTI2Mjk3OTAzMTE0.XYeoqg.T3VRY4rmX-72tE2acvRwKUdujiw")