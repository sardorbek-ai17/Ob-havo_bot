from aiogram.fsm.state import State , StatesGroup

class CurrencyForm(StatesGroup):

    kurslar = State()
    