import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

TOKEN = "8570665366:AAGWX681fK744pSXTomnF6L9HPr5oRG0p3o"

bot = Bot(token=TOKEN)
dp = Dispatcher()

universities = {
    "Nazarbayev University": {
        "city": "Astana",
        "campus_address": "53 Kabanbay Batyr Ave",
        "minGPA": 3.6,
        "minIELTS": 6.5,
        "minENT": 120,
        "tuition": "Scholarship / Paid",
        "dorm": "NU On-Campus Dormitory (~60,000 KZT/month)",
        "area_rent": "Room ~70,000 KZT/month, shared apartment ~140,000 KZT/month"
    },
    "Al-Farabi KazNU": {
        "city": "Almaty",
        "campus_address": "71 Al-Farabi Ave",
        "minGPA": 3.0,
        "minIELTS": 5.5,
        "minENT": 85,
        "tuition": "~1,800,000 KZT/year",
        "dorm": "KazNU Dormitory (~50,000 KZT/month)",
        "area_rent": "Room ~60,000 KZT/month, shared apartment ~120,000 KZT/month"
    },
    "ENU named after L.N. Gumilyov": {
        "city": "Astana",
        "campus_address": "2 Satpayev St",
        "minGPA": 2.9,
        "minIELTS": 5.5,
        "minENT": 80,
        "tuition": "~1,500,000 KZT/year",
        "dorm": "ENU Dormitory (~55,000 KZT/month)",
        "area_rent": "Room ~65,000 KZT/month, apartment ~130,000 KZT/month"
    },
    "KBTU": {
        "city": "Almaty",
        "campus_address": "59 Tole Bi St",
        "minGPA": 3.1,
        "minIELTS": 6.0,
        "minENT": 95,
        "tuition": "~2,500,000 KZT/year",
        "dorm": "KBTU Dormitory (~60,000 KZT/month)",
        "area_rent": "Room ~70,000 KZT/month, apartment ~140,000 KZT/month"
    },
    "Satbayev University": {
        "city": "Almaty",
        "campus_address": "22 Satbayev St",
        "minGPA": 2.9,
        "minIELTS": 5.5,
        "minENT": 85,
        "tuition": "~1,600,000 KZT/year",
        "dorm": "Satbayev Dormitory (~45,000 KZT/month)",
        "area_rent": "Room ~60,000 KZT/month, apartment ~110,000 KZT/month"
    },
    "Astana IT University": {
        "city": "Astana",
        "campus_address": "EXPO Business Center",
        "minGPA": 3.0,
        "minIELTS": 6.0,
        "minENT": 85,
        "tuition": "~2,000,000 KZT/year",
        "dorm": "AITU Dormitory (~50,000 KZT/month)",
        "area_rent": "Room ~70,000 KZT/month, apartment ~140,000 KZT/month"
    },
    "SDU University": {
        "city": "Kaskelen",
        "campus_address": "Abylai Khan St 1/1",
        "minGPA": 3.0,
        "minIELTS": 6.0,
        "minENT": 88,
        "tuition": "~2,100,000 KZT/year",
        "dorm": "SDU Dormitory (~40,000 KZT/month)",
        "area_rent": "Room ~50,000 KZT/month, apartment ~90,000 KZT/month"
    },
    "Asfendiyarov KazNMU": {
        "city": "Almaty",
        "campus_address": "94 Tole Bi St",
        "minGPA": 3.0,
        "minIELTS": 5.5,
        "minENT": 90,
        "tuition": "~2,200,000 KZT/year",
        "dorm": "KazNMU Dormitory (~50,000 KZT/month)",
        "area_rent": "Room ~60,000 KZT/month, apartment ~120,000 KZT/month"
    },
    "Karaganda Medical University": {
        "city": "Karaganda",
        "campus_address": "Gogol St 40",
        "minGPA": 2.9,
        "minIELTS": 5.5,
        "minENT": 80,
        "tuition": "~1,800,000 KZT/year",
        "dorm": "KMU Dormitory (~35,000 KZT/month)",
        "area_rent": "Room ~45,000 KZT/month, apartment ~90,000 KZT/month"
    },
    "Kostanay Medical University": {
        "city": "Kostanay",
        "campus_address": "Abay Ave 27",
        "minGPA": 2.8,
        "minIELTS": 5.5,
        "minENT": 80,
        "tuition": "~1,600,000 KZT/year",
        "dorm": "Kostanay Dormitory (~30,000 KZT/month)",
        "area_rent": "Room ~40,000 KZT/month, apartment ~80,000 KZT/month"
    },
    "Aktobe Medical University": {
        "city": "Aktobe",
        "campus_address": "Maresyev St 68",
        "minGPA": 2.7,
        "minIELTS": 5.5,
        "minENT": 78,
        "tuition": "~1,300,000 KZT/year",
        "dorm": "Aktobe Dormitory (~30,000 KZT/month)",
        "area_rent": "Room ~40,000 KZT/month, apartment ~80,000 KZT/month"
    },
    "Semey Medical University": {
        "city": "Semey",
        "campus_address": "Abay St 103",
        "minGPA": 2.7,
        "minIELTS": 5.5,
        "minENT": 75,
        "tuition": "~1,250,000 KZT/year",
        "dorm": "Semey Dormitory (~25,000 KZT/month)",
        "area_rent": "Room ~35,000 KZT/month, apartment ~70,000 KZT/month"
    },
    "KIMEP University": {
        "city": "Almaty",
        "campus_address": "4 Abay Ave",
        "minGPA": 3.2,
        "minIELTS": 6.0,
        "minENT": 90,
        "tuition": "~3,500,000 KZT/year",
        "dorm": "KIMEP Dormitory (~60,000 KZT/month)",
        "area_rent": "Room ~75,000 KZT/month, apartment ~150,000 KZT/month"
    },
    "Narxoz University": {
        "city": "Almaty",
        "campus_address": "55 Zhandosov St",
        "minGPA": 2.6,
        "minIELTS": 5.5,
        "minENT": 65,
        "tuition": "~1,800,000 KZT/year",
        "dorm": "Narxoz Dormitory (~50,000 KZT/month)",
        "area_rent": "Room ~60,000 KZT/month, apartment ~120,000 KZT/month"
    },
    "AlMaU": {
        "city": "Almaty",
        "campus_address": "227 Rozybakiev St",
        "minGPA": 2.8,
        "minIELTS": 5.5,
        "minENT": 75,
        "tuition": "~2,000,000 KZT/year",
        "dorm": "AlMaU Dormitory (~45,000 KZT/month)",
        "area_rent": "Room ~55,000 KZT/month, apartment ~110,000 KZT/month"
    },
    "UIB": {
        "city": "Almaty",
        "campus_address": "8A Abay Ave",
        "minGPA": 2.5,
        "minIELTS": 5.5,
        "minENT": 62,
        "tuition": "~1,700,000 KZT/year",
        "dorm": "UIB Dormitory (~40,000 KZT/month)",
        "area_rent": "Room ~55,000 KZT/month, apartment ~100,000 KZT/month"
    },
    "Kozybayev University": {
        "city": "Petropavl",
        "campus_address": "Pushkin St 86",
        "minGPA": 2.4,
        "minIELTS": 5.5,
        "minENT": 58,
        "tuition": "~900,000 KZT/year",
        "dorm": "Kozybayev Dormitory (~25,000 KZT/month)",
        "area_rent": "Room ~35,000 KZT/month, apartment ~70,000 KZT/month"
    },
    "Shakarim University": {
        "city": "Semey",
        "campus_address": "Glinka St 20A",
        "minGPA": 2.4,
        "minIELTS": 5.5,
        "minENT": 55,
        "tuition": "~850,000 KZT/year",
        "dorm": "Shakarim Dormitory (~20,000 KZT/month)",
        "area_rent": "Room ~30,000 KZT/month, apartment ~60,000 KZT/month"
    },
    "Karaganda Technical University": {
        "city": "Karaganda",
        "campus_address": "Nursultan Nazarbayev Ave 56",
        "minGPA": 2.7,
        "minIELTS": 5.5,
        "minENT": 75,
        "tuition": "~1,500,000 KZT/year",
        "dorm": "KarTU Dormitory (~30,000 KZT/month)",
        "area_rent": "Room ~45,000 KZT/month, apartment ~90,000 KZT/month"
    },
    "EKTU named after D. Serikbayev": {
        "city": "Ust-Kamenogorsk",
        "campus_address": "Serikbayev St 19",
        "minGPA": 2.6,
        "minIELTS": 5.5,
        "minENT": 70,
        "tuition": "~1,300,000 KZT/year",
        "dorm": "EKTU Dormitory (~30,000 KZT/month)",
        "area_rent": "Room ~40,000 KZT/month, apartment ~80,000 KZT/month"
    },
    "Turan University": {
        "city": "Almaty",
        "campus_address": "Satybaldin St 16",
        "minGPA": 2.5,
        "minIELTS": 5.0,
        "minENT": 60,
        "tuition": "~1,600,000 KZT/year",
        "dorm": "Turan Dormitory (~40,000 KZT/month)",
        "area_rent": "Room ~55,000 KZT/month, apartment ~105,000 KZT/month"
    }
}

def get_keyboard():
    buttons = [[KeyboardButton(text=name)] for name in universities.keys()]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Hello! Please choose a university:", reply_markup=get_keyboard())

@dp.message()
async def info(message: types.Message):
    name = message.text
    if name in universities:
        u = universities[name]
        await message.answer(
            f"🎓 {name}\n\n"
            f"📍 City: {u['city']}\n"
            f"🏫 Campus address: {u['campus_address']}\n"
            f"📊 Minimum GPA: {u['minGPA']}\n"
            f"🌍 Minimum IELTS: {u['minIELTS']}\n"
            f"📝 Minimum ENT: {u['minENT']}\n"
            f"💰 Tuition fee: {u['tuition']}\n\n"
            f"🛏 Nearest dormitory: {u['dorm']}\n"
            f"🏠 Average living cost in area: {u['area_rent']}"
        )
    else:
        await message.answer("Please select a university from the list below 👇", reply_markup=get_keyboard())

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())