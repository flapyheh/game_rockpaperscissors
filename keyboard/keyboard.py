from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

button_rock = KeyboardButton(text='камень')
button_paper = KeyboardButton(text='бумага')
button_scissors = KeyboardButton(text='ножницы')

buttons = [[button_scissors, button_paper, button_rock]]

game_keyboard = ReplyKeyboardMarkup(keyboard=buttons,resize_keyboard= True, one_time_keyboard=True)

yes_button = KeyboardButton(text='да')
no_button = KeyboardButton(text='нет')

buttons_1 = [[yes_button, no_button]]

start_keyboard = ReplyKeyboardMarkup(keyboard=buttons_1,resize_keyboard= True, one_time_keyboard=True)