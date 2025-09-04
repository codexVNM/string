import sys
import time
from pyrogram import Client
from pyrogram.enums import ParseMode
from colorama import init, Fore, Style
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

init(autoreset=True)

NEON_COLORS = [
    Fore.MAGENTA + Style.BRIGHT,
    Fore.CYAN + Style.BRIGHT,
    Fore.BLUE + Style.BRIGHT,
    Fore.GREEN + Style.BRIGHT,
    Fore.YELLOW + Style.BRIGHT,
    Fore.RED + Style.BRIGHT,
]
BANNER_TEXT = "     🚀 STELLAR SESSION GENERATOR"

def neon_banner(breaths=2, speed=0.1):
    line = Fore.WHITE + Style.BRIGHT + "="*45
    print('\n' + line)
    print(Fore.WHITE + Style.BRIGHT + BANNER_TEXT)
    print(line)
    for _ in range(breaths):
        for color in NEON_COLORS + NEON_COLORS[::-1]:
            sys.stdout.write('\033[F')
            sys.stdout.write('\033[F')
            sys.stdout.flush()
            print(color + BANNER_TEXT)
            print(line)
            time.sleep(speed)
    sys.stdout.write('\033[F')
    sys.stdout.write('\033[F')
    sys.stdout.flush()
    print(Fore.WHITE + Style.BRIGHT + BANNER_TEXT)
    print(line)

def get_credentials():
    try:
        api_id = int(input(Fore.WHITE + Style.BRIGHT + "🔑 Enter your API ID: "))
        api_hash = input(Fore.WHITE + Style.BRIGHT + "🔑 Enter your API HASH: ")
        phone = input(Fore.WHITE + Style.BRIGHT + "📱 Enter your phone number (with +countrycode): ")
        return api_id, api_hash, phone
    except Exception:
        print(Fore.RED + "❌ Invalid input.")
        exit()

def generate_v2(api_id, api_hash, phone):
    try:
        with Client("stellar_v2", api_id=api_id, api_hash=api_hash, phone_number=phone) as app:
            session = app.export_session_string()
            user = app.get_me()
            print(Fore.GREEN + f"\n✅ V2 Session for {user.first_name} (@{user.username or 'NoUsername'})")
            print(Fore.WHITE + "\n🔐 V2 SESSION STRING:")
            print(Fore.WHITE + Style.BRIGHT + session)
    except Exception as e:
        print(Fore.RED + f"\n❌ Error in V2: {e}")

def generate_v1(api_id, api_hash, phone):
    try:
        with Client("stellar_v1", api_id=api_id, api_hash=api_hash, phone_number=phone, parse_mode=ParseMode.HTML) as app:
            session = app.export_session_string()
            user = app.get_me()
            print(Fore.GREEN + f"\n✅ Legacy V1 Session for {user.first_name} (@{user.username or 'NoUsername'})")
            print(Fore.WHITE + "\n🔐 LEGACY V1 SESSION STRING:")
            print(Fore.WHITE + Style.BRIGHT + session)
    except Exception as e:
        print(Fore.RED + f"\n❌ Error in V1: {e}")

def generate_telethon(api_id, api_hash, phone):
    try:
        with TelegramClient(StringSession(), api_id, api_hash) as client:
            client.start(phone=phone)
            session_string = client.session.save()
            user = client.get_me()
            print(Fore.GREEN + f"\n✅ Telethon Session for {user.first_name} (@{user.username or 'NoUsername'})")
            print(Fore.WHITE + "\n🔐 TELETHON SESSION STRING:")
            print(Fore.WHITE + Style.BRIGHT + session_string)
    except Exception as e:
        print(Fore.RED + f"\n❌ Error in Telethon: {e}")

if __name__ == "__main__":
    neon_banner()

    print(Fore.WHITE + Style.BRIGHT + "\nChoose session type to generate:")
    print(Fore.WHITE + Style.BRIGHT + "1. Pyrogram V2 (Latest)")
    print(Fore.WHITE + Style.BRIGHT + "2. Pyrogram Legacy (V1)")
    print(Fore.WHITE + Style.BRIGHT + "3. Telethon")
    print(Fore.WHITE + Style.BRIGHT + "4. All (Pyrogram V2, V1 & Telethon)\n")

    choice = input(Fore.WHITE + Style.BRIGHT + "Enter your choice (1, 2, 3, or 4): ").strip()

    if choice not in ["1", "2", "3", "4"]:
        print(Fore.RED + "❌ Invalid choice. Exiting.")
        exit()

    api_id, api_hash, phone = get_credentials()

    if choice == "1":
        generate_v2(api_id, api_hash, phone)
    elif choice == "2":
        generate_v1(api_id, api_hash, phone)
    elif choice == "3":
        generate_telethon(api_id, api_hash, phone)
    elif choice == "4":
        generate_v2(api_id, api_hash, phone)
        generate_v1(api_id, api_hash, phone)
        generate_telethon(api_id, api_hash, phone)

    print(Fore.WHITE + Style.BRIGHT + "\n🎉 Done! Use the session string in your userbot or bot.")
