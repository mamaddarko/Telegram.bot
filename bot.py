from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import json
import os
import random

TOKEN = "8806206112:AAFzXbp7JIQpycEC97JqfTUOooVDRDTqOFo"
CHANNEL = "@Sanctuary000"

DATA_FILE = "users.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

items = [
    "user41278@gmail.com -> PassX7kP9m2!",
    "testaccount893@gmail.com -> BlueSky@2026",
    "randomuser7741@gmail.com -> QwertY0987#",
    "demoacc291@gmail.com -> TempPass_4455",
    "fakeuser556@gmail.com -> MoonLight$772",
    "samplemail819@gmail.com -> AlphaBeta@334",
    "testmail392@gmail.com -> SecurePass_91!",
    "dummyacc107@gmail.com -> ZxCvBnM@2025",
    "virtualuser664@gmail.com -> Rainbow77$$",
    "tempaccount281@gmail.com -> PassWord_1122!",
    "newuser943@gmail.com -> Summer2026#",
    "mailtester472@gmail.com -> DragonFire88!",
    "fakeacc118@gmail.com -> OceanWave@55",
    "randommail305@gmail.com -> StarLight_909",
    "userdemo776@gmail.com -> BetaTest#3344",
    "accgenerator91@gmail.com -> PhoenixRise!22",
    "testuser442@gmail.com -> GreenApple$77",
    "fictitiousmail@gmail.com -> ShadowHunter_8",
    "exampleacc673@gmail.com -> WinterSnow@2026",
    "ghostuser291@gmail.com -> ThunderBolt99!",
    "proxyuser558@gmail.com -> SilverMoon_45",
    "tempuser937@gmail.com -> FireBird@8877",
    "mailgen441@gmail.com -> DarkKnight_12",
    "fakeemail672@gmail.com -> IceQueen$$99",
    "testgen819@gmail.com -> GoldenSun_2026",
    "virtualacc305@gmail.com -> MysticWave!",
    "randomgen127@gmail.com -> NeonLight_88",
    "demouser991@gmail.com -> StormRider",
    "faketestmail@gmail.com -> CrystalSky_33",
    "ultimateuser472@gmail.com -> LegendPass@2026"
]

# ---------------- START ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 عضویت در کانال", url="https://t.me/Sanctuary000")],
        [InlineKeyboardButton("✅ بررسی عضویت", callback_data="check")]
    ]

    await update.message.reply_text(
        "سلام 👋\n\nبرای استفاده از ربات ابتدا در کانال عضو شوید، سپس روی بررسی عضویت بزنید.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# ---------------- CHECK ----------------
async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    member = await context.bot.get_chat_member(CHANNEL, query.from_user.id)

    if member.status not in ["member", "administrator", "creator"]:
        await query.message.reply_text("❌ هنوز عضو کانال نیستید.")
        return

    data = load_data()
    user_id = str(query.from_user.id)

    # اگر قبلاً گرفته
    if user_id in data:
        await context.bot.send_message(
            chat_id=query.from_user.id,
            text=f"⚠️ شما قبلاً جایزه خود را دریافت کرده‌اید:\n\n{data[user_id]}"
        )
        return

    # دادن جایزه
    gift = random.choice(items)
    data[user_id] = gift
    save_data(data)

    await context.bot.send_message(
        chat_id=query.from_user.id,
        text=f"🎁 جایزه شما:\n\n{gift}"
    )

# ---------------- BOT ----------------
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(check, pattern="check"))

app.run_polling()
