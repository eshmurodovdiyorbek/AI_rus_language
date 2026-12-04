
import logging
import os

from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    PicklePersistence,
    filters
)

from globals import *
from services import (
    language_keyboard,
    level_keyboard,
    main_menu_keyboard,
    back_keyboard,
    test_keyboard,
    settings_keyboard
)

from AI_app import ask_mentor


# =====================================
# ENVIRONMENT
# =====================================

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")


# =====================================
# LOGGING
# =====================================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)


# =====================================
# TEST QUESTIONS
# Har bir daraja uchun 3 ta savol
# =====================================

TESTS = {

    "A1": [
        {
            "question": "Как тебя зовут?",
            "options": {
                "A": "Меня зовут Али",
                "B": "Мне зовут Али",
                "C": "Я зовут Али",
                "D": "Мой зовут Али"
            },
            "answer": "A",
            "explanation": "To'g'ri: Меня зовут Али."
        },
        {
            "question": "Выберите правильный вариант: Я ___ студент.",
            "options": {
                "A": "есть",
                "B": "быть",
                "C": "—",
                "D": "был"
            },
            "answer": "C",
            "explanation": "Hozirgi zamonda bu gapda есть ishlatilmaydi."
        },
        {
            "question": "Как правильно сказать: Men uyda?",
            "options": {
                "A": "Я дома",
                "B": "Я дом",
                "C": "Мне дома",
                "D": "Мой дома"
            },
            "answer": "A",
            "explanation": "Я дома — Men uydaman."
        }
    ],

    "A2": [
        {
            "question": "Вчера я ___ в магазин.",
            "options": {
                "A": "иду",
                "B": "ходил",
                "C": "пойду",
                "D": "идти"
            },
            "answer": "B",
            "explanation": "Вчера o'tgan zamonni bildiradi."
        },
        {
            "question": "У меня ___ брат.",
            "options": {
                "A": "есть",
                "B": "быть",
                "C": "буду",
                "D": "был бы"
            },
            "answer": "A",
            "explanation": "У меня есть брат — Mening akam/ukam bor."
        },
        {
            "question": "Я живу ___ Ташкенте.",
            "options": {
                "A": "на",
                "B": "в",
                "C": "из",
                "D": "к"
            },
            "answer": "B",
            "explanation": "Город bilan В ishlatiladi: в Ташкенте."
        }
    ],

    "B1": [
        {
            "question": "Если бы у меня было время, я ___ книгу.",
            "options": {
                "A": "читаю",
                "B": "читал бы",
                "C": "прочитал",
                "D": "читаю бы"
            },
            "answer": "B",
            "explanation": "Shart mayli: читал бы."
        },
        {
            "question": "Я не знаю, ___ он придёт.",
            "options": {
                "A": "что",
                "B": "чтобы",
                "C": "когда",
                "D": "который"
            },
            "answer": "C",
            "explanation": "Когда — qachon ma'nosida."
        },
        {
            "question": "Несмотря ___ дождь, мы пошли гулять.",
            "options": {
                "A": "на",
                "B": "в",
                "C": "к",
                "D": "из"
            },
            "answer": "A",
            "explanation": "Несмотря на — ...ga qaramasdan."
        }
    ],

    "B2": [
        {
            "question": "Он говорил так, словно всё ___ заранее.",
            "options": {
                "A": "знает",
                "B": "знал",
                "C": "будет знать",
                "D": "узнаёт"
            },
            "answer": "B",
            "explanation": "Словно bilan bu kontekstda o'tgan zamon shakli ishlatiladi."
        },
        {
            "question": "Выберите правильный вариант.",
            "options": {
                "A": "По приезду в Москву",
                "B": "По приезде в Москву",
                "C": "После приезде Москву",
                "D": "По приехать в Москву"
            },
            "answer": "B",
            "explanation": "To'g'ri shakl: по приезде."
        },
        {
            "question": "Он добился успеха благодаря ___.",
            "options": {
                "A": "своим усилиям",
                "B": "свои усилия",
                "C": "своих усилий",
                "D": "своими усилиями"
            },
            "answer": "A",
            "explanation": "Благодаря so'zidan keyin datelniy padej ishlatiladi."
        }
    ],

    "C1": [
        {
            "question": "Выберите нормативный вариант.",
            "options": {
                "A": "Согласно приказа",
                "B": "Согласно приказу",
                "C": "Согласно приказом",
                "D": "Согласно приказе"
            },
            "answer": "B",
            "explanation": "Согласно predlogi datelniy padejni talab qiladi."
        },
        {
            "question": "Выберите правильное продолжение: Как бы то ни было, ...",
            "options": {
                "A": "решение уже принято",
                "B": "решение принимается вчера",
                "C": "решение принять вчера",
                "D": "решение принялось бы вчера"
            },
            "answer": "A",
            "explanation": "Как бы то ни было — nima bo'lishidan qat'i nazar."
        },
        {
            "question": "Выберите правильное словосочетание.",
            "options": {
                "A": "играть значение",
                "B": "иметь значение",
                "C": "делать значение",
                "D": "создать значение"
            },
            "answer": "B",
            "explanation": "Иметь значение — ahamiyatga ega bo'lmoq."
        }
    ]
}


# =====================================
# HELPER FUNCTIONS
# =====================================

def get_lang(context):

    return context.user_data.get("language", "uz")


def get_text(context, uz, ru):

    if get_lang(context) == "ru":
        return ru

    return uz


def get_profile(context):

    return context.user_data.get("profile", {})


async def show_menu(update, context):

    lang = get_lang(context)

    context.user_data["state"] = STATE_MENU

    await update.message.reply_text(
        get_text(
            context,
            "Asosiy menyuni tanlang:",
            "Выберите пункт меню:"
        ),
        reply_markup=main_menu_keyboard(lang)
    )


# =====================================
# USER RESULT
# =====================================

async def message_answer(update, context):

    user_id = update.effective_user.id

    profile = get_profile(context)

    if not profile:
        await update.message.reply_text(
            "Avval /start buyrug'ini bosing."
        )
        return

    lang = get_lang(context)

    initial_level = profile["initial_level"]
    current_level = profile["current_level"]

    last_score = profile.get("last_score")

    if last_score is None:
        score_text = get_text(
            context,
            "Hali test topshirmagansiz.",
            "Вы ещё не проходили тест."
        )
    else:
        score_text = (
            f"{last_score['correct']}/{last_score['total']} "
            f"({last_score['percent']}%)"
        )

    if lang == "uz":

        text = f"""
📊 SIZNING NATIJALARINGIZ

👤 Ism: {profile['first_name']}
👤 Familiya: {profile['last_name']}

🆔 User ID: {user_id}

🎯 Sizning boshlang'ich darajangiz:
{initial_level}

📈 Sizning hozirgi darajangiz:
{current_level}

📝 Sizning oxirgi natijangiz:
{score_text}

💡 Mentor tavsiyasi:
{profile.get('last_advice', 'Hozircha tavsiya mavjud emas.')}
"""

    else:

        text = f"""
📊 ВАШИ РЕЗУЛЬТАТЫ

👤 Имя: {profile['first_name']}
👤 Фамилия: {profile['last_name']}

🆔 User ID: {user_id}

🎯 Ваш начальный уровень:
{initial_level}

📈 Ваш текущий уровень:
{current_level}

📝 Ваш последний результат:
{score_text}

💡 Рекомендация ментора:
{profile.get('last_advice', 'Рекомендаций пока нет.')}
"""

    await update.message.reply_text(
        text,
        reply_markup=main_menu_keyboard(lang)
    )


# =====================================
# START COMMAND
# =====================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["state"] = STATE_LANGUAGE

    await update.message.reply_text(
        "Assalomu alaykum! / Здравствуйте!\n\n"
        "Bot tilini tanlang / Выберите язык:",
        reply_markup=language_keyboard()
    )


# =====================================
# REGISTRATION
# =====================================

async def register_user(update, context):

    text = update.message.text
    state = context.user_data.get("state")

    # LANGUAGE

    if state in [STATE_LANGUAGE, STATE_CHANGE_LANGUAGE]:

        if text == BTN_UZ:

            context.user_data["language"] = "uz"

        elif text == BTN_RU:

            context.user_data["language"] = "ru"

        else:

            await update.message.reply_text(
                "Iltimos, tugmalardan birini tanlang.",
                reply_markup=language_keyboard()
            )
            return

        if state == STATE_CHANGE_LANGUAGE:

            await show_menu(update, context)
            return

        context.user_data["state"] = STATE_FIRST_NAME

        await update.message.reply_text(
            get_text(
                context,
                WELCOME_UZ + "\n\n" + ASK_FIRST_NAME_UZ,
                WELCOME_RU + "\n\n" + ASK_FIRST_NAME_RU
            ),
            reply_markup=back_keyboard()
        )

        return

    # FIRST NAME

    if state == STATE_FIRST_NAME:

        if text == BTN_BACK:

            context.user_data["state"] = STATE_LANGUAGE

            await update.message.reply_text(
                CHOOSE_LANGUAGE_UZ,
                reply_markup=language_keyboard()
            )
            return

        if len(text.strip()) < 2 or len(text) > 50:

            await update.message.reply_text(
                get_text(
                    context,
                    "Ismingizni to'g'ri kiriting.",
                    "Введите корректное имя."
                )
            )
            return

        context.user_data["first_name"] = text.strip()

        context.user_data["state"] = STATE_LAST_NAME

        await update.message.reply_text(
            get_text(
                context,
                ASK_LAST_NAME_UZ,
                ASK_LAST_NAME_RU
            ),
            reply_markup=back_keyboard()
        )

        return

    # LAST NAME

    if state == STATE_LAST_NAME:

        if text == BTN_BACK:

            context.user_data["state"] = STATE_FIRST_NAME

            await update.message.reply_text(
                ASK_FIRST_NAME_UZ,
                reply_markup=back_keyboard()
            )
            return

        if len(text.strip()) < 2 or len(text) > 50:

            await update.message.reply_text(
                get_text(
                    context,
                    "Familiyangizni to'g'ri kiriting.",
                    "Введите корректную фамилию."
                )
            )
            return

        context.user_data["last_name"] = text.strip()

        context.user_data["state"] = STATE_LEVEL

        await update.message.reply_text(
            get_text(
                context,
                CHOOSE_LEVEL_UZ,
                CHOOSE_LEVEL_RU
            ),
            reply_markup=level_keyboard()
        )

        return

    # LEVEL

    if state == STATE_LEVEL:

        if text == BTN_BACK:

            context.user_data["state"] = STATE_LAST_NAME

            await update.message.reply_text(
                ASK_LAST_NAME_UZ,
                reply_markup=back_keyboard()
            )
            return

        if text not in LEVELS:

            await update.message.reply_text(
                get_text(
                    context,
                    "Darajani tugmalar orqali tanlang.",
                    "Выберите уровень с помощью кнопок."
                ),
                reply_markup=level_keyboard()
            )
            return

        level = LEVELS[text]

        user_id = update.effective_user.id

        context.user_data["profile"] = {

            "user_id": user_id,

            "first_name": context.user_data["first_name"],

            "last_name": context.user_data["last_name"],

            "initial_level": level,

            "current_level": level,

            "last_score": None,

            "last_advice": "Hali tavsiya mavjud emas.",

            "history": []
        }

        context.user_data["state"] = STATE_MENU

        await update.message.reply_text(
            get_text(
                context,
                f"""
Tabriklayman, {context.user_data['first_name']}! 🎉

Ro'yxatdan o'tish yakunlandi.

Sizning boshlang'ich darajangiz: {level}

Endi AI Mentor bilan rus tilini o'rganishingiz mumkin!
""",
                f"""
Поздравляю, {context.user_data['first_name']}! 🎉

Регистрация завершена.

Ваш начальный уровень: {level}

Теперь вы можете учить русский язык с AI Mentor!
"""
            ),
            reply_markup=main_menu_keyboard(
                get_lang(context)
            )
        )

        return


# =====================================
# TEST FUNCTIONS
# =====================================

async def start_test(update, context):

    profile = get_profile(context)

    level = profile["current_level"]

    questions = TESTS[level]

    context.user_data["test"] = {
        "questions": questions,
        "index": 0,
        "correct": 0
    }

    context.user_data["state"] = STATE_TEST

    await send_test_question(update, context)


async def send_test_question(update, context):

    test = context.user_data["test"]

    index = test["index"]

    question = test["questions"][index]

    options_text = "\n".join(
        [
            f"{key}) {value}"
            for key, value in question["options"].items()
        ]
    )

    await update.message.reply_text(
        f"""
📝 TEST

Savol {index + 1}/{len(test['questions'])}

{question['question']}

{options_text}

Javobingizni tanlang:
""",
        reply_markup=test_keyboard()
    )


async def check_test_answer(update, context):

    answer = update.message.text.upper()

    test = context.user_data["test"]

    if answer not in ANSWER_OPTIONS:

        await update.message.reply_text(
            "Iltimos, A, B, C yoki D tugmasini tanlang.",
            reply_markup=test_keyboard()
        )
        return

    index = test["index"]

    question = test["questions"][index]

    if answer == question["answer"]:

        test["correct"] += 1

        feedback = "✅ To'g'ri javob!"

    else:

        feedback = (
            f"❌ Noto'g'ri javob.\n"
            f"To'g'ri javob: {question['answer']}"
        )

    feedback += "\n\n" + question["explanation"]

    await update.message.reply_text(feedback)

    test["index"] += 1

    if test["index"] < len(test["questions"]):

        await send_test_question(update, context)

    else:

        await finish_test(update, context)


async def finish_test(update, context):

    test = context.user_data["test"]

    profile = get_profile(context)

    correct = test["correct"]

    total = len(test["questions"])

    percent = round((correct / total) * 100)

    old_level = profile["current_level"]

    level_index = LEVEL_ORDER.index(old_level)

    # Darajani baholash

    if percent >= 80 and level_index < len(LEVEL_ORDER) - 1:

        new_level = LEVEL_ORDER[level_index + 1]

    elif percent <= 20 and level_index > 0:

        new_level = LEVEL_ORDER[level_index - 1]

    else:

        new_level = old_level

    profile["current_level"] = new_level

    profile["last_score"] = {
        "correct": correct,
        "total": total,
        "percent": percent
    }

    if new_level > old_level:

        advice = (
            "Ajoyib! Keyingi darajaga o'tishga tayyorsiz. "
            "Yangi mavzularni o'rganishni boshlang."
        )

    elif new_level < old_level:

        advice = (
            "Oldingi mavzularni takrorlash tavsiya qilinadi. "
            "Asosiy grammatikaga ko'proq e'tibor bering."
        )

    else:

        advice = (
            "Joriy darajangizni mustahkamlashda davom eting. "
            "Ko'proq mashq va suhbat qiling."
        )

    profile["last_advice"] = advice

    context.user_data["state"] = STATE_MENU

    result_text = f"""
🏆 TEST YAKUNLANDI!

🆔 User ID: {profile['user_id']}

👤 Ism: {profile['first_name']}

🎯 Sizning boshlang'ich darajangiz:
{profile['initial_level']}

📈 Sizning oldingi darajangiz:
{old_level}

📊 Sizning oxirgi natijangiz:
{correct}/{total} ({percent}%)

🎓 Sizning darajangiz:
{new_level}

{ "🎉 Darajangiz oshdi!" if new_level > old_level else "Darajangiz o'zgarmadi." if new_level == old_level else "Avvalgi mavzularni takrorlash tavsiya qilinadi." }

💡 Mentor tavsiyasi:
{advice}
"""

    await update.message.reply_text(
        result_text,
        reply_markup=main_menu_keyboard(
            get_lang(context)
        )
    )


# =====================================
# MAIN TEXT HANDLER
# =====================================

async def handle_text(update, context):

    text = update.message.text

    state = context.user_data.get("state")

    # Registration

    if state in [
        STATE_LANGUAGE,
        STATE_CHANGE_LANGUAGE,
        STATE_FIRST_NAME,
        STATE_LAST_NAME,
        STATE_LEVEL
    ]:

        await register_user(update, context)
        return

    # Back and main menu

    if text == BTN_MAIN_MENU:

        if not get_profile(context):

            context.user_data["state"] = STATE_LANGUAGE

            await update.message.reply_text(
                CHOOSE_LANGUAGE_UZ,
                reply_markup=language_keyboard()
            )

            return

        await show_menu(update, context)
        return

    if text == BTN_BACK:

        if state == STATE_TEST:

            context.user_data["state"] = STATE_MENU

            await show_menu(update, context)
            return

        if state == STATE_MENTOR:

            await show_menu(update, context)
            return

        if state == STATE_SETTINGS:

            await show_menu(update, context)
            return

        await show_menu(update, context)
        return

    # Profile validation

    profile = get_profile(context)

    if not profile:

        await update.message.reply_text(
            "Avval /start buyrug'ini bosing.",
            reply_markup=language_keyboard()
        )
        return

    # MENU

    if state in [STATE_MENU, STATE_SETTINGS]:

        if text == BTN_MENTOR:

            context.user_data["state"] = STATE_MENTOR

            await update.message.reply_text(
                get_text(
                    context,
                    "🤖 AI Mentor tayyor!\n\n"
                    "Rus tilida savolingizni yozing. "
                    "Men sizga darajangizga mos yordam beraman.",
                    "🤖 AI Mentor готов!\n\n"
                    "Напишите свой вопрос на русском языке. "
                    "Я помогу вам в соответствии с вашим уровнем."
                ),
                reply_markup=back_keyboard()
            )

            return

        elif text == BTN_TEST:

            await start_test(update, context)
            return

        elif text == BTN_RESULT:

            await message_answer(update, context)
            return

        elif text == BTN_SETTINGS:

            context.user_data["state"] = STATE_SETTINGS

            await update.message.reply_text(
                get_text(
                    context,
                    "⚙️ Sozlamalar",
                    "⚙️ Настройки"
                ),
                reply_markup=settings_keyboard()
            )

            return

        elif text == BTN_LANG:

            context.user_data["state"] = STATE_CHANGE_LANGUAGE

            await update.message.reply_text(
                CHOOSE_LANGUAGE_UZ + "\n" +
                CHOOSE_LANGUAGE_RU,
                reply_markup=language_keyboard()
            )

            return

        else:

            await update.message.reply_text(
                get_text(
                    context,
                    "Iltimos, menyudagi tugmalardan foydalaning.",
                    "Пожалуйста, используйте кнопки меню."
                ),
                reply_markup=main_menu_keyboard(
                    get_lang(context)
                )
            )

            return

    # TEST

    if state == STATE_TEST:

        await check_test_answer(update, context)
        return

    # AI MENTOR

    if state == STATE_MENTOR:

        if text in [
            BTN_TEST,
            BTN_RESULT,
            BTN_SETTINGS,
            BTN_LANG
        ]:

            context.user_data["state"] = STATE_MENU

            await handle_text(update, context)

            return

        history = profile.get("history", [])

        await update.message.chat.send_action(
            action="typing"
        )

        answer = await ask_mentor(
            message=text,
            profile=profile,
            history=history
        )

        history.append({
            "role": "user",
            "content": text
        })

        history.append({
            "role": "assistant",
            "content": answer
        })

        profile["history"] = history[-10:]

        await update.message.reply_text(
            answer,
            reply_markup=back_keyboard()
        )

        return

    # UNKNOWN STATE

    await show_menu(update, context)


# =====================================
# ERROR HANDLER
# =====================================

async def error_handler(update, context):

    logger.error(
        "Xatolik yuz berdi:",
        exc_info=context.error
    )


# =====================================
# MAIN
# =====================================

def main():

    if not TELEGRAM_TOKEN:

        raise ValueError(
            "TELEGRAM_TOKEN .env faylida topilmadi!"
        )

    persistence = PicklePersistence(
        filepath="bot_data.pkl",
        update_interval=10
    )

    application = (
        ApplicationBuilder()
        .token(TELEGRAM_TOKEN)
        .persistence(persistence)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_text
        )
    )

    application.add_error_handler(error_handler)

    print("Russian Mentor AI bot ishga tushdi!")

    application.run_polling()


if __name__ == "__main__":

    main()
