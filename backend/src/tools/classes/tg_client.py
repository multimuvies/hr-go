import asyncio

from pathlib import Path
from pyrogram import Client
from typing import Optional 

from ...settings.config import Config

class TGClient:
    API_ID = Config.API_ID
    API_HASH = Config.API_HASH
    BOT_CHATS = Config.BOT_CHATS
    BOT_MEMBERS = Config.BOT_MEMBERS

    def __init__(self):
        self.client = Client(
            "app/client",
            api_id=self.API_ID,
            api_hash=self.API_HASH,
            workdir='/'
        )

        self.path_statistics = self.get_path_statistics()

    async def __send_message_members(self, chat: str) -> Optional[str]:
        async with self.client:
            await self.client.send_message(self.BOT_MEMBERS, chat)

            press_button = False
            skip = False

            for i in range(30):
                await asyncio.sleep(1)
                async for msg in self.client.get_chat_history(self.BOT_MEMBERS, limit=3):
                    if hasattr(msg.reply_markup, 'inline_keyboard') and not press_button:
                        for button in msg.reply_markup.inline_keyboard:
                            if press_button or skip:
                                break

                            print(button)
                            for inline_button in button:
                                if inline_button.callback_data and 'start' in inline_button.callback_data:
                                    try:
                                        await self.client.request_callback_answer(msg.chat.id, msg.id, inline_button.callback_data, timeout=3)
                                    except TimeoutError:
                                        pass
                                    # Канал не найден
                                    skip = True
                                
                                if inline_button.callback_data and 'fas' in inline_button.callback_data:
                                    # При отправке запроса, если не высылается новое сообщение, а редактируется старое - бот не видит отклика на запрос
                                    # Всё работает, просто по другому не сделать
                                    try:
                                        await self.client.request_callback_answer(msg.chat.id, msg.id, inline_button.callback_data, timeout=3)
                                    except TimeoutError:
                                        pass

                                    press_button = True
                                    break

                        if press_button or skip:
                            break

                if press_button or skip:
                    break

            press_button = False
            file_path = None

            for i in range(30):
                if skip:
                    break

                await asyncio.sleep(1)
                async for msg in self.client.get_chat_history(self.BOT_MEMBERS, limit=3):
                    if msg.document:
                        print(msg.document.file_name)
                    if msg.document and msg.document.file_name == 'users.txt':
                        file_path = await msg.download()

                    if hasattr(msg.reply_markup, 'inline_keyboard') and not press_button:
                        for button in msg.reply_markup.inline_keyboard:
                            if press_button:
                                break

                            for inline_button in button:
                                if inline_button.callback_data == 'start:0:1:0':
                                    try:
                                        await self.client.request_callback_answer(msg.chat.id, msg.id, inline_button.callback_data, timeout=3)
                                    except TimeoutError:
                                        pass

                                    press_button = True
                                    break

                if press_button and file_path:
                    break

            press_button = False
            
            for i in range(30):
                await asyncio.sleep(1)
                async for msg in self.client.get_chat_history(self.BOT_MEMBERS, limit=3):

                    if hasattr(msg.reply_markup, 'inline_keyboard') and not press_button:
                        for button in msg.reply_markup.inline_keyboard:
                            if press_button:
                                break

                            for inline_button in button:
                                if inline_button.callback_data == 'parse':
                                    try:
                                        await self.client.request_callback_answer(msg.chat.id, msg.id, inline_button.callback_data, timeout=3)
                                    except TimeoutError:
                                        pass

                                    press_button = True
                                    break

                if press_button:
                    break

        return file_path


    async def __send_message_chats(self, text: str) -> Optional[str]:
        async with self.client:
            await self.client.send_message(self.BOT_CHATS, "Поменять")
            await self.client.send_message(self.BOT_CHATS, text)

            file_path = None
            press_button = False

            for i in range(30):
                await asyncio.sleep(1)
                async for msg in self.client.get_chat_history(self.BOT_CHATS, limit=3):
                    if msg.document:
                        file_path = await msg.download()

                    if hasattr(msg.reply_markup, 'inline_keyboard') and not press_button:
                        for button in msg.reply_markup.inline_keyboard:
                            for inline_button in button:
                                if inline_button.callback_data == 'chats':
                                    await self.client.request_callback_answer(msg.chat.id, msg.id, inline_button.callback_data)
                                    press_button = True
                if file_path:
                    break

        return file_path 

    async def parse_chats(self, text: str) -> Optional[str]:
        """Общий метод для парсинга чатов по кючевому слову."""
        path = await self.__send_message_chats(text=text)
        
        path = await self.process_file_chats(path=path)

        return path
    
    async def parse_members(self, chat: str) -> Optional[str]:
        """Общий метод для парсинга юзеров из чата."""
        path = await self.__send_message_members(chat=chat)
        
        if path:
            await self.save_statistics(path)

        return path
    
    async def get_statistics(self) -> int:
        if not Path(self.path_statistics).exists():
            with open(self.path_statistics, 'w') as file:
                file.write('0')

        with open(self.path_statistics) as file:
            return int(file.readline())
    
    async def save_statistics(self, path: str) -> None:
        number = sum(1 for line in open(path))

        if not Path(self.path_statistics).exists():
            with open(self.path_statistics, 'w') as file:
                file.write('0')
        
        with open(self.path_statistics) as file:
            data = int(file.readline())

        data += number

        with open(self.path_statistics, 'w') as file:
            file.write(str(data))      
        
    @staticmethod
    async def process_file_chats(path: str) -> str:
        output = ''

        with open(path, 'r') as file:
            for line in file.readlines():
                if 't.me' not in line:
                    continue
                output += line

        with open(path, 'w') as file:
            file.write(output)

        return path 
    
    @staticmethod
    def get_path_statistics():
        return str(Path(__file__).parent.parent.absolute()) + '\static\statistics.txt'

client = TGClient()