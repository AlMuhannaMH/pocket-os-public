import asyncio
import os
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright


async def scrape_bank_page(bank: dict) -> dict:
    result = {
        "bank_id": bank["id"],
        "bank_name": bank["name_ar"],
        "url": bank["url"],
        "text_content": "",
        "screenshot_bytes": None,
        "error": None,
    }

    proxy_server = os.getenv("SAUDI_PROXY_URL")
    context_kwargs = {
        "user_agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        ),
        "locale": "ar-SA",
        "timezone_id": "Asia/Riyadh",
        "viewport": {"width": 1280, "height": 1800},
    }
    if proxy_server:
        context_kwargs["proxy"] = {"server": proxy_server}

    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(**context_kwargs)
            page = await context.new_page()
            response = await page.goto(bank["url"], wait_until="domcontentloaded", timeout=45000)
            status = response.status if response else 0
            if status in (403, 429, 503):
                result["error"] = f"HTTP {status} (Possible WAF/Geo-block — try running via Docker on a Saudi IP or set SAUDI_PROXY_URL)"
                await browser.close()
                return result

            await asyncio.sleep(4)

            html = await page.content()
            soup = BeautifulSoup(html, "html.parser")

            for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
                tag.decompose()

            clean_text = "\n".join(
                line.strip()
                for line in soup.get_text(separator="\n").splitlines()
                if len(line.strip()) > 3
            )
            result["text_content"] = clean_text[:18000]
            result["screenshot_bytes"] = await page.screenshot(full_page=False)
            await browser.close()

    except Exception as e:
        result["error"] = str(e)

    return result
