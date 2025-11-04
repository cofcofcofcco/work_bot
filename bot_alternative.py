from telegram.ext import Application, MessageHandler, CommandHandler, filters
from telegram import ReplyKeyboardMarkup
import json
import os

TOKEN = "8137437783:AAG5amH3MstrvTOfhCYkPEG5G_7fh-x3-8k"
DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

async def save_reply(update, context):
    user_id = str(update.effective_user.id)
    text = update.message.text.strip()
    data = load_data()

    if user_id not in data:
        data[user_id] = {"answers": []}

    data[user_id]["answers"].append(text)
    save_data(data)

async def start(update, context):
    keyboard = [["Так", "Ні"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    await update.message.reply_text("Хочеш пройти тест?", reply_markup=reply_markup)

    data = load_data()
    user_id = str(update.effective_user.id)
    data[user_id] = {"answers": []}
    save_data(data)


async def analyze_results(update, context):
    user_id = str(update.effective_user.id)
    obj = load_data()


    answers = obj[user_id]["answers"]
    scores = {
        "людина - природа": 0,
        "людина - техніка": 0,
        "людина - людина": 0,
        "людина - художній образ": 0,
        "людина - знакова система": 0
    }

    if answers[0] == "Спостерігати за природою, рослинами чи тваринами.":
        scores["людина - природа"] += 1
    elif answers[0] == "Розбиратися, як працюють різні механізми.":
        scores["людина - техніка"] += 1
    elif answers[0] == "Взаємодіяти з людьми та допомагати їм.":
        scores["людина - людина"] += 1
    elif answers[0] == "Займатись творчістю, створювати щось нове.":
        scores["людина - художній образ"] += 1
    elif answers[0] == "Працювати з числами, інформацією або документами.":
        scores["людина - знакова система"] += 1

    if answers[1] == "У лісі, парку чи заповіднику.":
        scores["людина - природа"] += 1
    elif answers[1] == "У майстерні або лабораторії.":
        scores["людина - техніка"] += 1
    elif answers[1] == "У центрі допомоги чи школі.":
        scores["людина - людина"] += 1
    elif answers[1] == "У театрі, студії чи музеї.":
        scores["людина - художній образ"] += 1
    elif answers[1] == "В офісі або бібліотеці.":
        scores["людина - знакова система"] += 1

    if answers[2] == "Проводити досліди чи спостереження.":
        scores["людина - природа"] += 1
    elif answers[2] == "Вдосконалювати або створювати техніку.":
        scores["людина - техніка"] += 1
    elif answers[2] == "Піклуватися про інших.":
        scores["людина - людина"] += 1
    elif answers[2] == "Малювати, вигадувати або створювати щось.":
        scores["людина - художній образ"] += 1
    elif answers[2] == "Аналізувати інформацію, працювати з цифрами чи фактами.":
        scores["людина - знакова система"] += 1

    if answers[3] == "Коли моя праця допомагає живим істотам.":
        scores["людина - природа"] += 1
    elif answers[3] == "Розуміння, що щось може працювати завдяки моїм зусиллям.":
        scores["людина - техніка"] += 1
    elif answers[3] == "Підтримка або вдячність людей.":
        scores["людина - людина"] += 1
    elif answers[3] == "Відчуття, що моя творчість має значення.":
        scores["людина - художній образ"] += 1
    elif answers[3] == "Інтерес до точності та порядку.":
        scores["людина - знакова система"] += 1

    result = max(scores, key=scores.get)
    context.user_data["category"] = result

    await update.message.reply_text(
    f"✨ Згідно з типологією професій Є. О. Клімова, ти найбільше відповідаєш категорії {result.upper()} \n"
    "\n"
    "🔎 Тепер переходимо до другої частини тесту - визначимо, на кого з українських діячів ти схожий!"
    )

    await figure_questions(update, context)

async def reply(update, context):
    if "fig_stage" in context.user_data:
        await figure_questions(update, context)
        return
    text = update.message.text.strip()
    if "stage" not in context.user_data:
        context.user_data["stage"] = 0
    stage = context.user_data["stage"]

    if stage == 0 and text.lower() == "так":
        context.user_data["stage"] = 1
        q1 = [
            ["Спостерігати за природою, рослинами чи тваринами."],
            ["Розбиратися, як працюють різні механізми."],
            ["Взаємодіяти з людьми та допомагати їм."],
            ["Займатись творчістю, створювати щось нове."],
            ["Працювати з числами, інформацією або документами."],
        ]
        await update.message.reply_text("Що тобі найбільше подобається робити?",
        reply_markup=ReplyKeyboardMarkup(q1, one_time_keyboard=True, resize_keyboard=True))
        return

    elif stage == 1:
        await save_reply(update, context)
        context.user_data["stage"] = 2
        q2 = [
            ["У лісі, парку чи заповіднику."],
            ["У майстерні або лабораторії."],
            ["У центрі допомоги чи школі."],
            ["У театрі, студії чи музеї."],
            ["В офісі або бібліотеці."],
        ]
        await update.message.reply_text("Де би тобі було цікаво побувати?",
        reply_markup=ReplyKeyboardMarkup(q2, one_time_keyboard=True, resize_keyboard=True))
        return

    elif stage == 2:
        await save_reply(update, context)
        context.user_data["stage"] = 3
        q3 = [
            ["Проводити досліди чи спостереження."],
            ["Вдосконалювати або створювати техніку."],
            ["Піклуватися про інших."],
            ["Малювати, вигадувати або створювати щось."],
            ["Аналізувати інформацію, працювати з цифрами чи фактами."],
        ]
        await update.message.reply_text("Що ти хочеш робити у майбутньому?",
        reply_markup=ReplyKeyboardMarkup(q3, one_time_keyboard=True, resize_keyboard=True))
        return

    elif stage == 3:
        await save_reply(update, context)
        context.user_data["stage"] = 4
        q4 = [
            ["Коли моя праця допомагає живим істотам."],
            ["Розуміння, що щось може працювати завдяки моїм зусиллям."],
            ["Підтримка або вдячність людей."],
            ["Відчуття, що моя творчість має значення."],
            ["Інтерес до точності та порядку."],
        ]
        await update.message.reply_text("Що дає тобі сили не опускати руки?",
        reply_markup=ReplyKeyboardMarkup(q4, one_time_keyboard=True, resize_keyboard=True))
        return

    elif stage == 4:
        await save_reply(update, context)
        await analyze_results(update, context)
        context.user_data["stage"] = 0 

async def analyze_figure_results(update, context):
    user_id = str(update.effective_user.id)
    obj = load_data()
    answers = obj[user_id]["answers"]
    scores = {
        "Григорій Брусилов": 0,
        "Володимир Вернадський": 0,
        "Ілля Мечников": 0,
    }
    if answers[0] == "Тварини, рослини, природа.":
        scores["Григорій Брусилов"]+=1
    elif answers[0] == "Як працює Земля і все, що є на ній.":
        scores["Володимир Вернадський"]+=1
    elif answers[0]=="Як влаштовані живі істоти всередині.":
        scores["Ілля Мечников"]+=1

    if answers[1] == "Подорожувати й вивчати природу.":
        scores["Григорій Брусилов"]+=1
    elif answers[1] == "Досліджувати, як працює планета.":
        scores["Володимир Вернадський"]+=1
    elif answers[1]=="Вивчати життя під мікроскопом.":
        scores["Ілля Мечников"]+=1
    
    if answers[2] == "Спостерігати за природою і відчувати її ритм.":
        scores["Григорій Брусилов"]+=1
    elif answers[2] == "Зрозуміти таємниці Землі й Всесвіту.":
        scores["Володимир Вернадський"]+=1
    elif answers[2]=="Вивчати маленькі частинки, з яких зроблене все живе.":
        scores["Ілля Мечников"]+=1
    
    result = max(scores, key=scores.get)
    context.user_data["category"] = result

    if result == "Григорій Брусилов":
        await update.message.reply_photo(
        photo=open("work/grugoriybrusulov.jpg", "rb"),
        caption=(
            "🧭 Ти схожий на Григорія Брусилова!\n\n"
            "Він був українським офіцером флоту та полярним дослідником, відомим своєю сміливою Арктичною експедицією на шхуні «Свята Анна». "
            "Попри важкі умови, нестачу провіанту й холод, він не боявся ризикувати й прагнув відкриттів. "
            "Хоч його експедиція мала трагічну долю, Брусилов увійшов в історію як людина, яка йшла до кінця заради науки та відкриттів. "
            "Його шлях — це приклад відваги, наполегливості та сили духу."
        )
    )

async def figure_questions(update, context):
    category = context.user_data["category"]   

    if "fig_stage" not in context.user_data:
        context.user_data["fig_stage"] = 1

    fig_stage = context.user_data["fig_stage"]

    if category == "людина - природа":

        if fig_stage == 1:
            q1 = [
                ["Тварини, рослини, природа."],
                ["Як працює Земля і все, що є на ній."],
                ["Як влаштовані живі істоти всередині."]
            ]
            await update.message.reply_text(
                "Що ти любиш досліджувати найбільше?",
                reply_markup=ReplyKeyboardMarkup(q1, one_time_keyboard=True, resize_keyboard=True)
            )
            context.user_data["fig_stage"] = 2
            return

        elif fig_stage == 2:
            await save_reply(update, context)
            q2 = [
                ["Подорожувати й вивчати природу."],
                ["Досліджувати, як працює планета."],
                ["Вивчати життя під мікроскопом."],
            ]
            await update.message.reply_text(
                "Чим би тобі хотілося займатися у житті?",
                reply_markup=ReplyKeyboardMarkup(q2, one_time_keyboard=True, resize_keyboard=True)
            )
            context.user_data["fig_stage"] = 3
            return

        elif fig_stage == 3:
            await save_reply(update, context)
            q3 = [
                ["Спостерігати за природою і відчувати її ритм."],
                ["Зрозуміти таємниці Землі й Всесвіту."],
                ["Вивчати маленькі частинки, з яких зроблене все живе."],
            ]
            await update.message.reply_text(
                "Що тобі хотілося в дитинстві?",
                reply_markup=ReplyKeyboardMarkup(q3, one_time_keyboard=True, resize_keyboard=True)
            )
            context.user_data["fig_stage"] = 4
            return
        


app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
