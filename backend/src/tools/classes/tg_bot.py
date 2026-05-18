# import threading
# import asyncio
# from aiogram import Bot, Dispatcher, types
# from aiogram.filters.command import Command
# from aiogram.fsm.context import FSMContext

# from ...db.services.bot_mailing import save_mailing_stats
# from ...schemas.mailing import MailingSaveFromTG

# def run_bot(token, start_message, questions, user_id):
#     async def run_bot():
#         bot = Bot(token=token)
#         dp = Dispatcher()

#         @dp.message(Command('start'))
#         async def send_welcome(message: types.Message, state: FSMContext):
#             await message.reply(start_message)
#             await state.set_data({"question": 0, "answers": [], "stop": False})
#             await message.answer(questions[0])
#             await timer(message, state)

#         @dp.message()
#         async def message_handler(message: types.Message, state: FSMContext):
#             answer = message.text
#             data = await state.get_data()

#             data['answers'].append(answer)
            
#             if len(questions) - 1 == data['question']:
#                 if not data['stop']:
#                     data['stop'] = True

#                     response = {}
#                     for index in range(data['question']+1):
#                         response[questions[index]] = data['answers'][index]

#                     await save_mailing_stats(
#                         body=MailingSaveFromTG(
#                             user_id=user_id,
#                             tg_user_id=message.from_user.id,
#                             mail_message=start_message,
#                             response=response
#                         )
#                     )

#                 await message.answer("Спасибо! Мы записали ваши ответы, обязательно свяжимся с вами!")
#                 await state.set_data(data)
#                 return

#             data['question'] += 1
#             await state.set_data(data)
#             await message.answer(questions[data['question']])

#         async def timer(message: types.Message, state: FSMContext):
#             for i in [60, 60*10, 60*60*10, 60*60*24]:
#                 await asyncio.sleep(i)
#                 data = await state.get_data()
#                 if len(questions) - 1 == data['question']:
#                     return
#                 await message.answer("Не забудьте ответить на вопросы!")     
            

#         await dp.start_polling(bot)

#     loop = asyncio.new_event_loop()
#     asyncio.set_event_loop(loop)
#     loop.run_until_complete(run_bot())

# async def start_bot(token, start_message, questions, user_id):
#     thread = threading.Thread(target=run_bot, args=(token, start_message, questions, user_id, ))
#     thread.start() 

#     return thread
import threading
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command
from aiogram.fsm.context import FSMContext

from ...db.services.bot_mailing import save_mailing_stats
from ...db.engine import get_new_engine_and_session_factory
from ...schemas.mailing import MailingSaveFromTG


def start_bot(token, start_message, questions, user_id):
    """
    Основная функция для запуска бота в отдельном потоке,
    обеспечивая правильное использование asyncio EventLoop в каждом потоке.
    """
    # Создание объекта потока
    thread = threading.Thread(target=run_bot_in_thread, args=(token, start_message, questions, user_id), daemon=True)
    thread.start()
    return thread


def run_bot_in_thread(token, start_message, questions, user_id):
    """
    Функция для запуска бота в asyncio EventLoop,
    создавая новый цикл событий.
    """
    # Создаем отдельный asyncio event loop для потока
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    get_new_engine_and_session_factory()

    # Запускаем event loop и бота
    loop.run_until_complete(run_bot(token, start_message, questions, user_id))


async def run_bot(token, start_message, questions, user_id):
    """
    Основная логика работы бота с использованием aiogram.
    """
    bot = Bot(token=token)
    dp = Dispatcher()

    @dp.message(Command('start'))
    async def send_welcome(message: types.Message, state: FSMContext):
        await message.reply(start_message)
        await state.set_data({"question": 0, "answers": [], "stop": False})
        await message.answer(questions[0])
        await timer(message, state)

    @dp.message()
    async def message_handler(message: types.Message, state: FSMContext):
        answer = message.text
        data = await state.get_data()

        data['answers'].append(answer)

        if len(questions) - 1 == data['question']:
            if not data['stop']:
                data['stop'] = True

                response = {}
                for index in range(data['question'] + 1):
                    response[questions[index]] = data['answers'][index]

                # Сохраняем данные через save_mailing_stats
                await save_mailing_stats(
                    body=MailingSaveFromTG(
                        user_id=user_id,
                        tg_user_id=message.from_user.id,
                        mail_message=start_message,
                        response=response
                    )
                )

            await message.answer("Спасибо! Мы записали ваши ответы, обязательно свяжемся с вами!")
            await state.set_data(data)
            return

        data['question'] += 1
        await state.set_data(data)
        await message.answer(questions[data['question']])

    async def timer(message: types.Message, state: FSMContext):
        for i in [60, 60 * 10, 60 * 60 * 10, 60 * 60 * 24]:
            await asyncio.sleep(i)
            data = await state.get_data()
            if len(questions) - 1 == data['question']:
                return
            await message.answer("Не забудьте ответить на вопросы!")

    # Запуск бот-поллинга
    await dp.start_polling(bot)
