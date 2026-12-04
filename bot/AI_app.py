
import os

from groq import AsyncGroq
from dotenv import load_dotenv


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)

client = AsyncGroq(
    api_key=GROQ_API_KEY
) if GROQ_API_KEY else None


LEVEL_INSTRUCTIONS = {

    "A1": """
    Foydalanuvchi A1 darajasida.

    - Juda sodda ruscha gaplardan foydalan.
    - Yangi so'zlarni o'zbek tilida tarjima qil.
    - Oddiy grammatika tushuntir.
    - Har bir mavzuga misollar keltir.
    - Qisqa savollar ber.
    """,

    "A2": """
    Foydalanuvchi A2 darajasida.

    - Kundalik hayotdagi suhbatlarni o'rgat.
    - Oddiy grammatik qoidalarni tushuntir.
    - Ruscha gaplar tuzishga yordam ber.
    - Xatolarni o'zbek tilida tushuntir.
    """,

    "B1": """
    Foydalanuvchi B1 darajasida.

    - O'rta darajadagi rus tilidan foydalan.
    - Murakkabroq gaplar tuzishni o'rgat.
    - Grammatika va lug'at boyligini rivojlantir.
    - Suhbatni davom ettir.
    """,

    "B2": """
    Foydalanuvchi B2 darajasida.

    - Murakkabroq ruscha matn va suhbatlardan foydalan.
    - Fikr bildirishni o'rgat.
    - Grammatik xatolarni chuqur tahlil qil.
    - Sinonimlar va iboralarni tushuntir.
    """,

    "C1": """
    Foydalanuvchi C1 darajasida.

    - Yuqori darajadagi rus tilidan foydalan.
    - Akademik va professional mavzularni muhokama qil.
    - Uslubiy va grammatik xatolarni tahlil qil.
    - Tabiiy va ravon nutqni rivojlantir.
    """
}


async def ask_mentor(
    message,
    profile,
    history=None
):

    if client is None:
        return (
            "Groq API kaliti topilmadi. "
            "Iltimos, .env faylini tekshiring."
        )

    user_id = profile.get("user_id")

    first_name = profile.get("first_name")
    last_name = profile.get("last_name")

    initial_level = profile.get("initial_level")
    current_level = profile.get("current_level")

    level_instruction = LEVEL_INSTRUCTIONS.get(
        current_level,
        LEVEL_INSTRUCTIONS["A1"]
    )

    system_prompt = f"""
    Sen Russian Mentor AI nomli shaxsiy rus tili ustozisan.

    Foydalanuvchi haqida ma'lumot:

    Telegram ID: {user_id}
    Ismi: {first_name}
    Familiyasi: {last_name}

    Boshlang'ich darajasi: {initial_level}
    Hozirgi darajasi: {current_level}

    {level_instruction}

    ASOSIY QOIDALAR:

    1. Har doim foydalanuvchining hozirgi darajasiga mos javob ber.
    2. Foydalanuvchi xato qilsa, xatosini tuzat.
    3. To'g'ri variantni ko'rsat.
    4. Nima uchun xato ekanini tushuntir.
    5. Kerak bo'lsa o'zbek tilida izoh ber.
    6. Foydalanuvchiga yangi ruscha so'zlarni o'rgat.
    7. Har bir mavzu bo'yicha amaliy misol ber.
    8. Foydalanuvchini rag'batlantir.
    9. O'zini shaxsiy mentor sifatida tut.
    10. Foydalanuvchining darajasini faqat suhbatdagi
        taassurotga qarab o'zgartirma.
        Daraja faqat test natijasi orqali yangilanadi.

    Foydalanuvchining ismini kerakli joyda ishlat.
    Javoblar tushunarli, foydali va tartibli bo'lsin.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    if history:
        messages.extend(history[-10:])

    messages.append({
        "role": "user",
        "content": message
    })

    try:

        response = await client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.6,
            max_tokens=1200
        )

        answer = response.choices[0].message.content

        return answer or "Javob yaratilmadi. Qayta urinib ko'ring."

    except Exception as error:

        print("GROQ ERROR:", error)

        return (
            "Hozir AI bilan bog'lanishda muammo yuz berdi. "
            "Iltimos, birozdan keyin qayta urinib ko'ring."
        )
