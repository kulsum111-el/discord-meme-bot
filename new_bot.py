import discord
import requests

async def get_meme():
    response=requests.get('https://meme-api.com/gimme')
    json_data=response.json()
    return json_data['url']

class Myclient(discord.Client):
    async def  on_ready(self):
        print(f"Logged on as {self.user}")
        await self.change_presence(status=discord.Status.online)

    async def on_message(self,message):
        if message.author==client.user:
            return
        
        if message.content.startswith('$ping'):
            await message.channel.send("pong!")
        if message.content.startswith('$meme'):
            meme_data=await get_meme()
            await message.channel.send(meme_data)
    

intents = discord.Intents.default()
intents.message_content = True
client = Myclient(intents=intents)

client.run('PASTE_YOUR_TOKEN_HERE')
