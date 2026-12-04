
from telegram import (
    ReplyKeyboardMarkup,
    KeyboardButton
)

from globals import *


def language_keyboard():

    keyboard = [
        [
            KeyboardButton(BTN_UZ),
            KeyboardButton(BTN_RU)
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        one_time_keyboard=True
    )


def level_keyboard():

    keyboard = [
        [KeyboardButton(BTN_A1)],
        [KeyboardButton(BTN_A2)],
        [KeyboardButton(BTN_B1)],
        [KeyboardButton(BTN_B2)],
        [KeyboardButton(BTN_C1)],
        [KeyboardButton(BTN_BACK)]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )



def main_menu_keyboard(lang="uz"):

    keyboard = [
        [
            KeyboardButton(BTN_MENTOR),
            KeyboardButton(BTN_TEST)
        ],
        [
            KeyboardButton(BTN_RESULT),
            KeyboardButton(BTN_SETTINGS)
        ],
        [
            KeyboardButton(BTN_LANG)
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )



def back_keyboard():

    keyboard = [
        [KeyboardButton(BTN_BACK)],
        [KeyboardButton(BTN_MAIN_MENU)]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )


def test_keyboard():

    keyboard = [
        [
            KeyboardButton("A"),
            KeyboardButton("B")
        ],
        [
            KeyboardButton("C"),
            KeyboardButton("D")
        ],
        [
            KeyboardButton(BTN_BACK)
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )


def settings_keyboard():

    keyboard = [
        [KeyboardButton(BTN_LANG)],
        [KeyboardButton(BTN_BACK)],
        [KeyboardButton(BTN_MAIN_MENU)]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )
