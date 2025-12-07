from aiogram import Router

from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from lexicon import lexicon
from keyboard.keyboard import start_keyboard

router = Router()

@router.message(CommandStart())
async def Procces_StartCommand(message : Message):
    await message.answer(lexicon.RU_LEXICON['start'], reply_markup=start_keyboard)

@router.message(Command('help'))
async def Procces_HelpCommand(message : Message):
    await message.answer(lexicon.RU_LEXICON['help'])