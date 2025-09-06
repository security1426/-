from telethon import TelegramClient, events
import re

api_id = 23853464
api_hash = "b9db1ebe0ea620b4c505d7815878ef0f"

client = TelegramClient("taxi_spy_session", api_id, api_hash)

# Manba guruhlar
source_groups = [
    -1002224444020, -1002982798863, -1002260188292, -1001746287379,
    -1002449545016, -1001489776197, -1001361258245, -1002979970657,
    -1001910266572, -1002011155919, -1002178447377, -1001158416941,
    -1001196009617, -1001225699037, -1002281434411, -1001133129225,
    -1001351824797, -1002102049087, -1001955429177, -1001189261378,
    -1001533026076,
]

# Target guruh
target_group = -1002979970657

# Yangi va yanada aniqroq kalit so'zlar ro'yxatlari
# Bu so'zlar xabarda bo'lsa, xabar potensial "zakaz" hisoblanadi.
positive_keywords = [
    "odam bor", "kishi bor", "yo'lovchi bor", "ayol bor", "taksi kerak", "2ta odam bor",
    "odam olinadi", "odam olib ketish", "odam olamiz"
]

# Bu so'zlar xabarda bo'lsa, xabar "Elon" (keraksiz/dostavka/driver e'loni) hisoblanadi.
negative_keywords = [
    "yuk", "pochta", "dostavka", "kuryer", "olinadi", "yuk olamiz", "yuk bor", "pochta olamiz",
    "boraman", "qaytaman", "olib ketamiz", "haydovchi", "mashina bor", "yolga chiqamiz",
    "yordam kerak", "soat", "ertalab", "kechqurun", "tun"
]

@client.on(events.NewMessage(chats=source_groups))
async def handler(event):
    text = event.raw_text.lower()

    # Haqiqiy zakaz uchun so'zlardan biri mavjudligini tekshiramiz
    is_order = any(word in text for word in positive_keywords)

    # Keraksiz (elon) so'zlardan biri mavjudligini tekshiramiz
    is_irrelevant = any(word in text for word in negative_keywords)

    # Agar xabarda haqiqiy zakaz so'zi bo'lsa VA keraksiz so'z bo'lmasa, uni yuboramiz
    if is_order and not is_irrelevant:
        sender = await event.get_sender()
        sender_name = sender.first_name if sender and sender.first_name else "Noma’lum"
        sender_username = f"@{sender.username}" if sender and sender.username else ""

        msg = (
            "📌 Yangi zakaz topildi!\n\n"
            f"{event.raw_text}\n\n"
            f"👤 Yuboruvchi: {sender_name} {sender_username}\n"
            f"📍 Manba: {event.chat.title}"
        )

        await client.send_message(target_group, msg)

async def main():
    print("🚕 Taxi Spy Bot ishga tushdi...")
    print("Mavjud guruhlar:")
    async for dialog in client.iter_dialogs():
        if dialog.is_group:
            print(f"{dialog.name} -> {dialog.id}")
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())
