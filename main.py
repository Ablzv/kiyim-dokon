from aiogram import Dispatcher, Bot, F
from aiogram.types import Message, CallbackQuery, FSInputFile
import asyncio
from aiogram.filters import CommandStart
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext


from button import get_main_menu, get_men_inline, get_women_inline

token = "8742277614:AAG3n0HJL-UaT_LPeMgx49m0CbUR2JQDRW8"
bot = Bot(token)
dp = Dispatcher()


class XaridState(StatesGroup):
    tel = State()       
    olcham = State()    


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"asalomu alaykum! {message.chat.full_name}\n"
        f"kerakli bo'limni tanglang👇",
        reply_markup=get_main_menu()
    )


@dp.message(F.text == "👕 Erkaklar kiyimi")
async def erkaklar(message: Message):
    rasm = FSInputFile("img/erkak.webp")
    await message.reply_photo(
        photo=rasm,
        caption="Erkaklar uchun kiyimlarimiz va narxlari:",
        reply_markup=get_men_inline()
    )

@dp.message(F.text == "👗 Ayollar kiyimi")
async def ayollar(message: Message):
    rasm = FSInputFile("img/ayol.webp")
    await message.reply_photo(
        photo=rasm,
        caption="Ayollar uchun kiyimlarimiz va narxlari:",
        reply_markup=get_women_inline()
    )



@dp.callback_query(F.data.startswith("buy_"))
async def xarid_boshlash(call: CallbackQuery, state: FSMContext):
    if call.data == "buy_m_baggy":
        mahsulot = "Erkaklar Baggy Jeans (220 000 so'm)"
    elif call.data == "buy_m_angel":
        mahsulot = "Oq futbolka 'Angel' (180 000 so'm)"
    elif call.data == "buy_w_baggy":
        mahsulot = "Ayollar Baggy Jeans (220 000 so'm)"
    elif call.data == "buy_w_kardigan":
        mahsulot = "Ayollar Kardigani (190 000 so'm)"
    
    await state.update_data(nomi=mahsulot)
    
    await call.message.answer("Iltimos, telefon raqamingizni yozing:")
    await state.set_state(XaridState.tel) 
    await call.answer()



@dp.message(XaridState.tel)
async def get_tel(message: Message, state: FSMContext):
    await state.update_data(telefon=message.text) 
    
    await message.answer("Kiyim o'lchamini yozing (S, M, L, XL, XXL):")
    await state.set_state(XaridState.olcham) 


@dp.message(XaridState.olcham)
async def get_olcham(message: Message, state: FSMContext):
    data = await state.get_data() 
    
    mahsulot = data.get("nomi")
    telefon = data.get("telefon")
    olcham = message.text 
    
    
    await message.answer(
        f"Rahmat! Buyurtmangiz qabul qilindi:\n\n"
        f"🛍 Mahsulot: {mahsulot}\n"
        f"📞 Telefon: {telefon}\n"
        f"📏 O'lchami: {olcham}\n\n"
        f"Tez orada siz bilan bog'lanamiz! 🤝"
    )
    await state.clear() 


async def main():
    print("Do'kon boti ishga tushdi")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())