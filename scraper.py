import requests
from bs4 import BeautifulSoup


def get_gold_prices() -> dict:
    """kgoldshop.co.kr에서 오늘의 금시세를 스크래핑한다."""
    url = "https://kgoldshop.co.kr"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    # 날짜 추출: <h3> 안의 <span>
    date_span = soup.select_one("h3 span")
    date = date_span.get_text(strip=True) if date_span else "날짜 없음"

    # 매입가 (내가 팔 때)
    sell_div = soup.select_one("div.sell ul")
    sell_prices = [li.get_text(strip=True) for li in sell_div.find_all("li")]

    # 매도가 (내가 살 때)
    buy_div = soup.select_one("div.buy ul")
    buy_prices = [li.get_text(strip=True) for li in buy_div.find_all("li")]

    labels = ["24K", "18K", "14K", "백금", "은"]

    return {
        "date": date,
        "sell": dict(zip(labels, sell_prices)),  # 내가 팔 때 (매입가)
        "buy": dict(zip(labels, buy_prices)),    # 내가 살 때 (매도가)
    }
