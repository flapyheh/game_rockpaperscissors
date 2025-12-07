from aiogram import Router, F

from aiogram.types import Message
from lexicon import lexicon
import random

from keyboard.keyboard import game_keyboard

buttons_router = Router()

@buttons_router.message(F.text.in_(['да']))
async def Procces_YesHandler(message : Message):
    await message.answer(text=lexicon.RU_LEXICON['game'], reply_markup=game_keyboard)

@buttons_router.message(F.text.in_(['нет']))
async def Procces_NoHandler(message : Message):
    await message.answer(text=lexicon.RU_LEXICON['no'])

@buttons_router.message(
    F.text.in_(['камень', 'ножницы', 'бумага'])
)
async def Procces_GameHandler(message : Message):
    rnd = random.choice([1,2,3])
    await message.answer(text=lexicon.game[str(rnd)])
    answer = await CheckAnswers(message=message, rndanswer_bot=rnd)
    if answer is True:
        await message.answer(text=lexicon.RU_LEXICON['win'])
    elif answer is None:
        await message.answer(text=lexicon.RU_LEXICON['tie'], reply_markup=game_keyboard)
    else:
        await message.answer(text=lexicon.RU_LEXICON['lost'])


async def CheckAnswers(message : Message, rndanswer_bot) -> bool:
    if message.text == 'камень':
        if rndanswer_bot == 3:
            return False
        elif rndanswer_bot == 2:
            return True
        else:
            return None
    if message.text == 'ножницы':
        if rndanswer_bot == 3:
            return True
        elif rndanswer_bot == 2:
            return None
        else:
            return False
    if message.text == 'бумага':
        if rndanswer_bot == 3:
            return None
        elif rndanswer_bot == 2:
            return False
        else:
            return True
