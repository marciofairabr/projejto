import requests
import os

def telegram(msg):
    token = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={
            "chat_id": chat_id,
            "text": msg
        }
    )

def discord(msg):
    webhook = os.getenv("DISCORD_WEBHOOK")

    requests.post(
        webhook,
        json={"content": msg}
    )

if __name__ == "__main__":
    telegram("✅ Teste Telegram")
    discord("✅ Teste Discord")