import requests


def send_message(bot_token: str, chat_id: str, message: str) -> None:
    """텔레그램 봇으로 메시지를 전송한다."""
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML",
    }
    resp = requests.post(url, data=data, timeout=10)
    resp.raise_for_status()
