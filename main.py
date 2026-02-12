"""
매일 금시세를 스크래핑하여 텔레그램으로 전송하는 메인 스크립트.

[텔레그램 봇 설정 가이드]
1. 텔레그램에서 @BotFather 검색 → /newbot 명령으로 봇 생성
2. 봇 이름, username 입력 후 발급되는 토큰이 TELEGRAM_BOT_TOKEN
3. 생성된 봇에게 아무 메시지 전송 (채팅방 생성을 위해)
4. 브라우저에서 아래 URL 접속하여 chat_id 확인:
   https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates
   → result[0].message.chat.id 값이 TELEGRAM_CHAT_ID
5. GitHub Secrets에 등록:
   - TELEGRAM_BOT_TOKEN: BotFather에서 발급받은 토큰
   - TELEGRAM_CHAT_ID: 위에서 확인한 chat_id
"""

import os
import sys

from scraper import get_gold_prices
from telegram_message import send_message


def format_message(prices: dict) -> str:
    """금시세 데이터를 텔레그램 메시지로 포맷한다 (HTML)."""
    sell = prices["sell"]
    buy = prices["buy"]

    return (
        f"<b>💰 오늘의 금시세</b>\n"
        f"📅 {prices['date']}  (3.75g)\n"
        f"━━━━━━━━━━━━━━\n"
        f"<pre>"
        f"        매입      매도\n"
        f"24K   {sell['24K']:>7s}   {buy['24K']:>7s}\n"
        f"18K   {sell['18K']:>7s}\n"
        f"14K   {sell['14K']:>7s}\n"
        f"백금  {sell['백금']:>7s}\n"
        f"은    {sell['은']:>7s}"
        f"</pre>"
    )


def main():
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not bot_token or not chat_id:
        print("환경변수 TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID를 설정하세요.")
        print("설정 방법은 이 파일 상단의 텔레그램 봇 설정 가이드를 참고하세요.")
        sys.exit(1)

    # 1. 금시세 스크래핑
    print("금시세 스크래핑 중...")
    prices = get_gold_prices()

    # 2. 메시지 포맷팅
    message = format_message(prices)
    print(f"전송할 메시지:\n{message}")

    # 3. 텔레그램 전송
    print("텔레그램 전송 중...")
    send_message(bot_token, chat_id, message)
    print("전송 완료!")


if __name__ == "__main__":
    main()
