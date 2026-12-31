import asyncio
from config import BANK_TARGETS
from src.database import init_db, generate_hash, is_offer_seen, mark_offer_seen
from src.scraper import scrape_bank_page
from src.ai_formatter import extract_and_format_offers
from src.emailer import send_offers_email


async def run_pipeline():
    init_db()
    all_new_offers = []

    for bank in BANK_TARGETS:
        print(f"Scraping {bank['name_ar']} ({bank['url']})...")
        scrape_data = await scrape_bank_page(bank)
        extracted_offers = extract_and_format_offers(scrape_data)

        for offer in extracted_offers:
            unique_key = offer.get("unique_key", "")
            formatted_post = offer.get("formatted_post", "")
            if not unique_key or not formatted_post:
                continue

            offer_hash = generate_hash(bank["id"], unique_key)
            if not is_offer_seen(offer_hash):
                mark_offer_seen(offer_hash, bank["id"], formatted_post)
                all_new_offers.append({
                    "bank_name": bank["name_ar"],
                    "formatted_post": formatted_post,
                })
                print(f"  [+] New offer found: {unique_key}")

    send_offers_email(all_new_offers)


if __name__ == "__main__":
    asyncio.run(run_pipeline())
