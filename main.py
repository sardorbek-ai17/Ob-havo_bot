# import asyncio
# import os
# from aiogram import Bot, Dispatcher, Router, F
# from aiogram.filters import Command 
# from aiogram.types import Message , CallbackQuery
# from keyboard import oddiy_button , oddiy_button_0 , oddiy_button_1
# from keyboard import inline_button_1 , inline_button_2 , inline_button_3 , inline_button_4 , inline_button_5 , inline_button_6, inline_button_0 
# from keyboard import inline_button_7 , inline_button_8 , inline_button_9 , inline_button_10 , inline_button_11 , inline_button_12
# from bot import get_wather
# from valyuta import get_currency
# from aiogram.fsm.context import FSMContext
# from state import CurrencyForm

# start_router = Router()


# @start_router.message(Command("start"))
# async def start(message:Message):
#     await message.answer(text="🎯 Tugmalardan birini tanlang" , reply_markup=oddiy_button_0)


# @start_router.message(F.text == "🔄 Ortga qaytish")
# async def Bosh_menu(message:Message):
#     await message.answer(text="📋 Bosh menu",reply_markup=oddiy_button_1)


# @start_router.message(F.text == "🔄 Ortga qaytish")
# async def Bosh_menu(message:Message):
#     await message.answer(text="📋 Bosh menu",reply_markup=inline_button_0)



# @start_router.message(F.text == "🌤 Ob-havo malumotlari")
# async def start(message:Message):
#     await message.answer(text="🏢 Viloyatlardan birini tanlang" , reply_markup=oddiy_button)


# @start_router.message(F.text == "Andijon viloyati")
# async def Andijon(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_1.as_markup())


# @start_router.message(F.text == "Buxoro viloyati")
# async def Buxoro(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_2.as_markup())


# @start_router.message(F.text == "Farg'ona viloyati")
# async def Fargona(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_3.as_markup())


# @start_router.message(F.text == "Jizzax viloyati")
# async def Jizzax(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_4.as_markup())


# @start_router.message(F.text == "Xorazm viloyati")
# async def Xorazm(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_5.as_markup())    


# @start_router.message(F.text == "Namangan viloyati")
# async def Namangan(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_6.as_markup())


# @start_router.message(F.text == "Navoiy viloyati")
# async def Navoiy(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_7.as_markup())


# @start_router.message(F.text == "Qashqadaryo viloyati")
# async def Qashqadaryo(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_8.as_markup())


# @start_router.message(F.text == "Samarqand viloyati")
# async def Samarqand(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_9.as_markup())


# @start_router.message(F.text == "Sirdaryo viloyati")
# async def Sirdaryo(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_10.as_markup())


# @start_router.message(F.text == "Surxondaryo viloyati")
# async def Surxondaryo(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_11.as_markup())



# @start_router.message(F.text == "Toshkent viloyati")
# async def Toshkent(message:Message):
#     await message.reply(text="🏙 Shaharlar" , reply_markup=inline_button_12.as_markup())


# @start_router.callback_query(F.data == "shahar1_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Andijon") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar1_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Asaka") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar2_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Buxoro") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar2_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Kogon") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar3_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Fergana") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar3_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Margilan") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar4_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Jizzakh") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar4_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Dustlik") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar5_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Urganch") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar5_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Xiva") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar6_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Namangan") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar6_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Chust") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar7_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Navoiy") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar7_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Zarafshon") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar8_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Qarshi") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar8_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Shahrisabz") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar9_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Samarqand") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar9_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Kattaqorgon") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar10_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Guliston")
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar10_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Yangiyer") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar11_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Termiz") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar11_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Denov") 
#     await query.message.answer(weather_data)



# @start_router.callback_query(F.data == "shahar12_1")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Chirchiq") 
#     await query.message.answer(weather_data)


# @start_router.callback_query(F.data == "shahar12_2")
# async def ob_havo(query:CallbackQuery): 
#     weather_data = get_wather("Angren") 
#     await query.message.answer(weather_data)

# # # Valyuta bolimiga otildi



# @start_router.message(F.text == "💸 Valyuta konvertori")
# async def valyuta_kursi_function(message:Message , state:FSMContext):
#     await state.set_state(CurrencyForm.kurslar)
#     await message.answer(text=f"💰 Dollar miqdorini kiriting")



# @start_router.message(CurrencyForm.kurslar)
# async def zor_valyuta(message:Message , state:FSMContext):
#     valyuta_0 = get_currency()
#     amout = float(message.text)

#     uzs_amount = int(float(valyuta_0["UZS"]) * amout)
#     rub_amount = int(float(valyuta_0["RUB"]) * amout)    
#     eur_amount = float(valyuta_0["EUR"]) * amout         

#     # chiroyli formatlangan matn
#     matn_1 = f"💵 {int(message.text)} $ valyutalarda\n~  ~  ~  ~  ~  ~  ~  ~  ~  ~ ~\n"
#     matn_1 += f"🇺🇿 UZB: {uzs_amount:,} so'm\n\n"
#     matn_1 += f"🇷🇺 RUB: {rub_amount:,} RUB\n\n"    
#     matn_1 += f"🇪🇺 EUR: {eur_amount:,.2f} EUR\n"     

#     await message.answer(f"{matn_1}" , reply_markup=inline_button_0)
#     await state.clear()


#     @start_router.callback_query(F.data == "ortga")
#     async def ortga(query:CallbackQuery):
#      await query.message.answer(text="📋 Bosh menu",reply_markup=oddiy_button_1)


# @start_router.message(F.photo)
# async def get_photo_id(message: Message):
#     photo_id = message.photo[-1].file_id
#     await message.reply(f"ID: {photo_id}")


# @start_router.message()
# async def echo(message: Message):
#     await message.answer("😔 Afsuski message notog'ri")

# async def main() -> None:
#     bot = Bot(token="8590857747:AAFXnzAjTbG2A0IqxBT1fjDF6LY6JSIqWZQ")
#     dp = Dispatcher()

#     dp.include_routers(
#         start_router
#     )

#     await dp.start_polling(bot)

# if __name__ == "__main__":
#     asyncio.run(main())

# birinchi kodim tugadi

# <<<<<<<<<<<<<<<<<<<<<<<<<,, >>>>>>>>>>>>>>>>>>>>>...










import asyncio
import logging
import aiohttp # O'rnatish shart: pip install aiohttp
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command 
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from state import CurrencyForm

# Kerakli tugma va funksiyalar (Fayllaringiz joyida bo'lishi kerak)
from keyboard import oddiy_button_0, oddiy_button_1, inline_button_0 
from valyuta import get_currency

# --- SOZLAMALAR ---
BOT_TOKEN = "8590857747:AAFwvfemE22_wzjit5YDgDMAnuCk1cEGpIw"
WEATHER_API_KEY = "c3a474bd1f1f35fdff882e0dac042a76" # Yangi kalit qo'yildi

start_router = Router()

# --- OB-HAVO FUNKSIYASI (LOKATSIYA ORQALI) ---
async def get_weather_by_coords(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric&lang=uz"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    shahar = data['name']
                    temp = data['main']['temp']
                    holat = data['weather'][0]['description']
                    shamol = data['wind']['speed']
                    namlik = data['main']['humidity']
                    bosim = data['main']['pressure']
                    
                    return (f"📍 Hudud: {shahar}\n"
                            f"🌡 Harorat: {temp}°C\n"
                            f"☁️ Holat: {holat.capitalize()}\n"
                            f"💨 Shamol: {shamol} m/s\n"
                            f"💧 Namlik: {namlik}%\n"
                            f"📉 Bosim: {bosim} hPa")
                else:
                    return f"❌ Ob-havo ma'lumotini yuklab bo'lmadi. (Kod: {response.status})"
    except Exception as e:
        return f"❌ Xatolik yuz berdi: {e}"

# --- ASOSIY HANDLERLAR ---

@start_router.message(Command("start"))
async def start(message: Message):
    await message.answer(text="🎯 Kerakli bo'limni tanlang:", reply_markup=oddiy_button_0)

@start_router.message(F.text == "🔄 Ortga qaytish")
async def bosh_menu_qaytish(message: Message):
    await message.answer(text="📋 Bosh menyu", reply_markup=oddiy_button_0)

# --- OB-HAVO SO'ROVI ---

# Agar foydalanuvchi menyudagi "Ob-havo" tugmasini bossa yoki yozsa:
@start_router.message(F.text == "🌤 Ob-havo malumotlari")
@start_router.message(F.text.lower().contains("ob-havo"))
async def lokatsiya_sorash(message: Message):
    # Lokatsiya yuborish tugmasini yaratish
    joylashuv_tugmasi = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📍 Joylashuvni yuborish", request_location=True)],
            [KeyboardButton(text="🔄 Ortga qaytish")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    await message.answer("Aniq ob-havoni bilish uchun pastdagi tugmani bosib, joylashuvingizni yuboring:", reply_markup=joylashuv_tugmasi)

# Lokatsiya kelganda ishlaydi
@start_router.message(F.location)
async def lokatsiya_qabul_qilish(message: Message):
    lat = message.location.latitude
    lon = message.location.longitude
    
    xabar = await message.answer("⏳ Ma'lumot yuklanmoqda...")
    ob_havo_malumoti = await get_weather_by_coords(lat, lon)
    
    await xabar.delete() 
    await message.answer(ob_havo_malumoti, reply_markup=oddiy_button_0)

# --- VALYUTA KONVERTORI ---
from aiogram import F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext


@start_router.message(F.text == "💸 Valyuta konvertori")
async def valyuta_boshlash(message: Message, state: FSMContext):
    await state.set_state(CurrencyForm.kurslar)

    text = (
        "🏦 <b>Currency Exchange</b>\n"
        "───────────────\n\n"
        "💵 <b>USD miqdorini kiriting</b>\n"
        "<i>Masalan:</i> 100 yoki 25.5"
    )

    await message.answer(text, parse_mode="HTML")


@start_router.message(CurrencyForm.kurslar)
async def valyuta_hisoblash(message: Message, state: FSMContext):

    try:
        miqdor = float(message.text.replace(",", "."))
    except ValueError:
        await message.answer(
            "❗ <b>Noto‘g‘ri qiymat</b>\n"
            "Faqat raqam kiriting.\n"
            "<i>Masalan:</i> 100 yoki 25.5",
            parse_mode="HTML"
        )
        return

    kurslar = get_currency()

    if not kurslar:
        await message.answer("⚠️ Kurslarni yuklab bo‘lmadi.")
        return

    # 1 USD kurs
    uzs_rate = kurslar["UZS"]
    rub_rate = kurslar["RUB"]
    eur_rate = kurslar["EUR"]

    uzs = uzs_rate * miqdor
    rub = rub_rate * miqdor
    eur = eur_rate * miqdor

    javob = (
        f"💳 <b>{miqdor:,.2f}USD</b>\n"
        "══════════════════\n\n"

        "💱 <b>Exchange Rates</b>\n"
        f"1 USD = {uzs_rate:,.0f} UZS\n"
        f"1 USD = {rub_rate:,.2f} RUB\n"
        f"1 USD = {eur_rate:,.4f} EUR\n\n"

        "───────────────\n"
        "📊 <b>Converted Amount</b>\n\n"

        f"🇺🇿 <b>UZS</b>\n"
        f"{uzs:,.0f} 💵━ so'm\n\n"

        f"🇷🇺 <b>RUB</b>\n"
        f"{rub:,.0f} 💵━ RUB\n\n"

        f"🇪🇺 <b>EUR</b>\n"
        f"{eur:,.2f} 💵━ EUR\n\n"

        "══════════════════\n"
        "🔄 <i>Yangi miqdor kiriting</i>"
    )

    await message.answer(
        javob,
        parse_mode="HTML",
        reply_markup=inline_button_0
    )

    await state.clear()


@start_router.callback_query(F.data == "ortga")
async def ortga_qaytish_callback(query: CallbackQuery):
    await query.message.delete()
    await query.message.answer(
        "🏠 <b>Bosh menyu</b>",
        parse_mode="HTML",
        reply_markup=oddiy_button_1
    )

# --- QO'SHIMCHA ---

@start_router.message(F.photo)
async def rasm_id_olish(message: Message):
    photo_id = message.photo[-1].file_id
    await message.reply(f"Rasm ID: {photo_id}")

# --- MAIN ---

async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_routers(start_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")