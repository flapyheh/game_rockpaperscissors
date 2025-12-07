import asyncio
import logging

from aiogram import Bot, Dispatcher
from config.config import Config, load_config
from handlers.commands import router as commands_router
from handlers.buttons import buttons_router as buttons_router

async def main()-> None:
    config : Config = load_config()

    bot = Bot(token=config.Config_Bot.token)
    dp = Dispatcher()

    dp.include_router(buttons_router)
    dp.include_router(commands_router)

    logging.basicConfig(
        format=config.Config_Log.log_format,
        level=config.Config_Log.log_level
    )

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
