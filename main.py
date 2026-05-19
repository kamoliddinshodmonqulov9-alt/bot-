import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8529439153:AAGz83Hwj9oLlcKt0rvXKJkHJQAJzCg8zJo"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()


faq = {
    "Salom": "Assalomu alaykum! Xush kelibsiz.",
    "Isming nima?": "Men aqlli savol-javob botiman.",
    "Python nima?": "Python - bu dunyodagi eng mashhur dasturlash tili.",
    "Bot nima?": "Bot - bu Telegram ichidagi kichik dastur.",
    "Qayerliksan?": "Men serverda yashayman!",
    "Yoshing nechada?": "Men kodingiz yozilgan paytda tug'ilganman.",
    "Nima qila olasan?": "Savollarga javob beraman va komandalarni bajaraman.",
    "Toshkent poytaxtmi?": "Ha, O'zbekistonning poytaxti - Toshkent.",
    "Dasturchi kishi kim?": "Kod yozib muammolarni hal qiladigan inson.",
    "AI nima?": "Sun'iy intellekt - mashinaning fikrlashi.",
    "Frontend nima?": "Veb-saytning tashqi ko'rinishi.",
    "Backend nima?": "Saytning ichki mantiqiy qismi.",
    "API nima?": "Ikkita dasturning o'zaro aloqa yo'li.",
    "Bugun dammi?": "Men uchun dam yo'q, 24/7 ishlayman!",
    "Kimsan?": "Sizning virtual yordamchingizman.",
    "Rahmat": "Arziydi, doimo xizmatingizdaman!",
    "O'zbekiston": "Vatanim manim, omonat dunyo!",
    "Kitob o'qiysanmi?": "Faqat kodlarni o'qiyman.",
    "Kofe ichasanmi?": "Yo'q, menga faqat elektr energiya kerak.",
    "Xayr": "Sog' bo'ling! Yana kelib turing.",
    "Madina kim":"Madina,bor ekan meni yaratgan inson bor.",
    "Kamron kim":"U meni yaratgan inson.",
    "U uchun kim muxim":"Albatta Madina",
    "Ravshan kim":"KAMRONNING USTOZI"

}



@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        f"Assalomu alaykum, {message.from_user.full_name}!\n"
        "Savol va Javob botimizga xush kelibsiz. \n\n"
        "Savollaringizni yozishingiz mumkin!"
        "/help"
    )


#@dp.message(Command("start"))
#async def cmd_start(m: types.Message):
#    await m.answer("Bot ishga tushdi! /help yozib ko'ring.")

@dp.message(Command("help"))
async def cmd_help(m: types.Message):
    await m.answer("Komandalar: /start, /help, /info,  /site, /about, /dev, /rules, /contact, /stop")

@dp.message(Command("info"))
async def cmd_info(m: types.Message):
    await m.answer("Bu bot savollaringizga tezkor javob berish uchun yaratilgan.")


@dp.message(Command("site"))
async def cmd_site(m: types.Message):
    await m.answer("Bizning sayt: Instagram.com")

@dp.message(Command("about"))
async def cmd_about(m: types.Message):
    await m.answer(" Savol-Javob ")

@dp.message(Command("dev"))
async def cmd_dev(m: types.Message):
    await m.answer("Dasturchi: [Ilhomov_Kamron]")

@dp.message(Command("rules"))
async def cmd_rules(m: types.Message):
    await m.answer("Qoida:Botga yomon so'zlar yozmang!")

@dp.message(Command("contact"))
async def cmd_contact(m: types.Message):
    await m.answer("Bog'lanish: @@ilhomovkamronbek")

#@dp.message(Command("Madina"))
#async def cmd_contact(m: types.Message):
#    await m.answer("  ")

@dp.message(Command("stop"))
async def cmd_stop(m: types.Message):
    await m.answer("Bot to'xtadi.Xayr")

@dp.message()
async def echo_all(message: types.Message):
    if message.text in faq:
        await message.answer(faq[message.text])
    else:
        await message.answer("Kechirasiz, buni tushunmadim. Boshqa savol bering.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())