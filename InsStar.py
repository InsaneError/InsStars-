from .. import loader, utils
import random


class StarsCheck(loader.Module):
    """Чек на Stars"""
    
    strings = {'name': 'StarsPay'}

    async def client_ready(self, client, db):
        self._client = client
        self._db = db
        # Получаем информацию о себе
        self.me = await client.get_me()

    @loader.command(
        ru_doc="<число> [текст] - Чек на Stars",
        en_doc="<number> [text] - Stars check"
    )
    async def spaycmd(self, message):
        """Чек на Stars"""
        args = utils.get_args_raw(message)
        if not args:
            return await message.edit("❌ Используй: .spay <число> [текст]")
        
        parts = args.split()
        amount = parts[0]
        desc = ' '.join(parts[1:]) if len(parts) > 1 else "Stars"
        
        if not amount.isdigit():
            return await message.edit("❌ Укажи число!")
        
        # Получаем username
        try:
            me = await self._client.get_me()
            username = me.username if me.username else f"user{me.id}"
        except:
            username = f"user{message.sender_id}"
            
        check_id = random.randint(10000, 99999)
        link = f"https://t.me/{username}?start=pay_{check_id}"
        
        await message.edit(
            f"💎 {amount} Stars\n"
            f"📝 {desc}\n"
            f"🔗 {link}\n"
            f"🆔 {check_id}"
        )
