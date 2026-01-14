from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram_dialog import DialogManager

start_router = Router()


@start_router.message(CommandStart)
async def command_start(message: Message,
                        dialog_manager: DialogManager):
    await message.answer("Okay")
