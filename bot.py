import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Benzin narxlari
FUEL_PRICES = {
    "AI-80": "9,400 so'm",
    "AI-92": "11,400 so'm", 
    "AI-95": "13,400 so'm",
    "AI-98": "16,800 so'm",
}

# IBR filiallari (har bir shaharda ko'p filiallar)
IBR_BRANCHES = {
    "Toshkent": [
        "📍 Yunusobod tumani, Shahriston ko'chasi",
        "📍 Mirzo Ulug'bek tumani, Farobiy shoh ko'chasi", 
        "📍 Yashnobod tumani, Yangi Hayot mahallasi",
        "📍 Sergeli tumani, Qorasuv ko'chasi",
        "📍 Olmazor tumani, Farg'ona yo'li",
        "📍 Shayxontohur tumani, Labzak ko'chasi",
        "📍 Uchtepa tumani, Yangiobod ko'chasi",
        "📍 Bektemir tumani, Tuzel shoh ko'chasi"
    ],
    "Samarqand": [
        "📍 Registon maydoni yonida",
        "📍 Bulung'ur yo'li, Kattaqo'rg'on shoh ko'chasi",
        "📍 Temir yo'lchilar shaharchasi"
    ],
    "Buxoro": [
        "📍 Labi Hovuz majmuasi yonida", 
        "📍 Shohrud ko'chasi, Markaziy bozor",
        "📍 Kogon yo'li, Yangi Buxoro"
    ],
    "Andijon": [
        "📍 Markaziy ko'cha, Bobur shoh ko'chasi",
        "📍 Xonobod yo'li, Yangi hayot mahallasi",
        "📍 Bodomzor tumani, Navoiy ko'chasi"
    ],
    "Farg'ona": [
        "📍 Mustaqillik shoh ko'chasi",
        "📍 Yormish yo'li, Ravon mahallasi", 
        "📍 Qo'qon yo'li, Yangi Farg'ona"
    ],
    "Namangan": [
        "📍 Boburshox ko'chasi, Markaz",
        "📍 Chust yo'li, Yangi Namangan",
        "📍 Kosonsoy yo'li, Chorkesar"
    ],
    "Qarshi": [
        "📍 Navoiy shoh ko'chasi", 
        "📍 Muborak yo'li, Yangi Qarshi",
        "📍 Shahrisabz yo'li, Kitob tumani"
    ],
    "Urganch": [
        "📍 Al-Xorazmiy ko'chasi",
        "📍 Xonqa yo'li, Yangi Urganch",
        "📍 Gurlan yo'li, Bog'ot tumani"
    ],
    "Nukus": [
        "📍 Berdax ko'chasi", 
        "📍 Qo'ng'irot yo'li, Yangi Nukus",
        "📍 Taxtako'pir yo'li, Chimboy tumani"
    ],
    "Jizzax": [
        "📍 Yangiobod tumani",
        "📍 Gagarin ko'chasi, Markaz",
        "📍 Do'stlik yo'li, Zomin tumani"
    ]
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⛽ Benzin narxlari", callback_data="fuel_prices")],
        [InlineKeyboardButton("🏪 IBR filiallari", callback_data="branches")],
        [InlineKeyboardButton("ℹ️ IBR haqida", callback_data="info")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🛢️ **IBR PETROLIUM STATION**\n\n"
        "O'zbekistonning eng yirik neft-mahsulotlar kompaniyasi",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == "fuel_prices":
        keyboard = [
            [InlineKeyboardButton("⛽ AI-80", callback_data="fuel_AI-80"), InlineKeyboardButton("⛽ AI-92", callback_data="fuel_AI-92")],
            [InlineKeyboardButton("⛽ AI-95", callback_data="fuel_AI-95"), InlineKeyboardButton("⛽ AI-98", callback_data="fuel_AI-98")],
            [InlineKeyboardButton("🔙 Asosiy menyu", callback_data="back_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "🛢️ **IBR Benzin Narxlari**\n\n"
            "1 litr uchun joriy narxlar:",
            reply_markup=reply_markup
        )
    
    elif data == "branches":
        keyboard = [
            [InlineKeyboardButton("🏪 Toshkent", callback_data="branch_Toshkent"), InlineKeyboardButton("🏪 Samarqand", callback_data="branch_Samarqand")],
            [InlineKeyboardButton("🏪 Buxoro", callback_data="branch_Buxoro"), InlineKeyboardButton("🏪 Andijon", callback_data="branch_Andijon")],
            [InlineKeyboardButton("🏪 Farg'ona", callback_data="branch_Farg'ona"), InlineKeyboardButton("🏪 Namangan", callback_data="branch_Namangan")],
            [InlineKeyboardButton("🏪 Qarshi", callback_data="branch_Qarshi"), InlineKeyboardButton("🏪 Urganch", callback_data="branch_Urganch")],
            [InlineKeyboardButton("🏪 Nukus", callback_data="branch_Nukus"), InlineKeyboardButton("🏪 Jizzax", callback_data="branch_Jizzax")],
            [InlineKeyboardButton("🔙 Asosiy menyu", callback_data="back_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "🏪 **IBR Filiallari**\n\n"
            "O'zbekiston bo'ylab 50 dan ortiq filial",
            reply_markup=reply_markup
        )
    
    elif data.startswith("branch_"):
        branch_name = data.split("_")[1]
        branch_list = IBR_BRANCHES[branch_name]
        
        branches_text = f"🏪 **IBR {branch_name} Filiallari**\n\n"
        branches_text += f"📊 Jami: {len(branch_list)} ta filial\n\n"
        
        for i, address in enumerate(branch_list, 1):
            branches_text += f"{i}. {address}\n"
        
        branches_text += f"\n⏰ Barcha filiallar ish vaqti: 24/7"
        branches_text += f"\n📞 Barcha filiallar aloqa: +998 78 123 45 67"
        
        keyboard = [
            [InlineKeyboardButton("🏪 Boshqa shaharlar", callback_data="branches")],
            [InlineKeyboardButton("🔙 Asosiy menyu", callback_data="back_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            branches_text,
            reply_markup=reply_markup
        )
    
    elif data.startswith("fuel_"):
        fuel_type = data.split("_")[1]
        price = FUEL_PRICES[fuel_type]
        
        fuel_info = {
            "AI-80": "Eng arzon va iqtisodiy benzin",
            "AI-92": "Standart sifatli benzin", 
            "AI-95": "Yuqori oktanli premium benzin",
            "AI-98": "Super premium benzin"
        }
        
        keyboard = [
            [InlineKeyboardButton("⛽ Boshqa benzinlar", callback_data="fuel_prices")],
            [InlineKeyboardButton("🔙 Asosiy menyu", callback_data="back_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            f"⛽ **{fuel_type}**\n\n"
            f"💰 Narxi: {price} / 1 litr\n"
            f"📝 Tavsif: {fuel_info[fuel_type]}\n\n"
            f"🛢️ IBR PETROLIUM STATION",
            reply_markup=reply_markup
        )
    
    elif data == "info":
        keyboard = [
            [InlineKeyboardButton("⛽ Benzin narxlari", callback_data="fuel_prices"), InlineKeyboardButton("🏪 Filiallar", callback_data="branches")],
            [InlineKeyboardButton("🔙 Asosiy menyu", callback_data="back_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "🛢️ **IBR PETROLIUM STATION HAQIDA**\n\n"
            "✅ **O'zbekistonning eng yirik neft kompaniyasi**\n"
            "✅ **50+ filial** barcha viloyatlarda\n"
            "✅ **24/7 xizmat** - kecha-kunduz\n"
            "✅ **Sifat kafolati** - xalqaro standartlar\n"
            "✅ **Raqamli to'lov** - barcha kartalar qabul qilinadi\n"
            "✅ **Ekologik toza** - atrof-muhitni himoya qilamiz\n\n"
            "📊 **Kompaniya statistikasi:**\n"
            "• 1000+ xodim\n"
            "• 50+ zapravka stansiyasi\n"
            "• 12 viloyatda mavjud\n"
            "• 10+ yillik tajriba\n\n"
            "📞 **Bog'lanish:**\n"
            "+998 78 123 45 67\n"
            "www.ibr-petrol.uz\n"
            "info@ibr-petrol.uz",
            reply_markup=reply_markup
        )
    
    elif data == "back_main":
        keyboard = [
            [InlineKeyboardButton("⛽ Benzin narxlari", callback_data="fuel_prices")],
            [InlineKeyboardButton("🏪 IBR filiallari", callback_data="branches")],
            [InlineKeyboardButton("ℹ️ IBR haqida", callback_data="info")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "🛢️ **IBR PETROLIUM STATION**\n\n"
            "O'zbekistonning eng yirik neft-mahsulotlar kompaniyasi",
            reply_markup=reply_markup
        )

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Xatolik: {context.error}")

def main():
    TOKEN = "8450251111:AAEfVFXtaPZ2jxW6rSfugt47JMsBjoTUv3g"
    
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_error_handler(error_handler)
    
    print("🤖 IBR Bot ishga tushdi...")
    application.run_polling()

if __name__ == "__main__":
    main()