import asyncio
import pandas as pd
import logging
import re
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
from urllib.parse import urljoin

# ---------------- CONFIG ----------------
BASE_URL = "https://webscraper.io"
OUTPUT_FILE = "webscraper_cleaned_data"
CONCURRENT_TASKS = 5

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')


# ---------------- STEALTH PAGE ----------------
async def get_stealthy_page(context):
    page = await context.new_page()

    await page.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', { get: () => false });
        window.chrome = { runtime: {} };
        Object.defineProperty(navigator, 'languages', { get: () => ['en-US', 'en'] });
        Object.defineProperty(navigator, 'platform', { get: () => 'Win32' });
        Object.defineProperty(navigator, 'plugins', { get: () => [1,2,3,4,5] });
    """)

    return page


# ---------------- SAFE NAVIGATION ----------------
async def safe_goto(page, url, retries=3):
    for attempt in range(retries):
        try:
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            await page.wait_for_selector(".thumbnail", timeout=5000)
            return True
        except Exception as e:
            logging.warning(f"Retry {attempt+1} failed for {url}")
            await asyncio.sleep(2)

    logging.error(f"Failed to load: {url}")
    return False


# ---------------- PARSER ----------------
def parse_data(html_content):
    soup = BeautifulSoup(html_content, "html.parser")
    data = []

    header = soup.find("h1", class_="page-header")
    category_name = header.text.strip().split(" / ")[-1] if header else "Unknown"

    for card in soup.select(".card.thumbnail"):
        try:
            name_el = card.select_one("a.title")
            price_el = card.select_one("h4.price")
            desc_el = card.select_one("p.description")
            rev_el = card.select_one("p.review-count")

            raw_price = price_el.text.strip() if price_el else "0"
            price_val = float(re.sub(r"[^\d.]", "", raw_price)) if raw_price else 0.0

            data.append({
                "Category": category_name,
                "Product Name": name_el.get("title") if name_el else "",
                "Price($)": price_val,
                "Description": desc_el.text.strip() if desc_el else "",
                "Review Count": rev_el.text.strip() if rev_el else "0 reviews"
            })

        except Exception as e:
            logging.warning(f"Skipping item: {e}")

    return data


# ---------------- SCRAPE SINGLE PAGE ----------------
async def scrape_page(context, url):
    page = await get_stealthy_page(context)

    success = await safe_goto(page, url)
    if not success:
        await page.close()
        return []

    html = await page.content()
    await page.close()

    return parse_data(html)


# ---------------- MAIN ----------------
async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False ,
                                          args=["--disable-blink-features=AutomationControlled",
                                                "--use-gl=deafault"
                                                ])

        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0.0.0 Safari/537.36",
            viewport={"width": 1366, "height": 768}
        )

        page = await get_stealthy_page(context)

        start_url = urljoin(BASE_URL, "/test-sites/e-commerce/allinone")
        logging.info(f"Opening: {start_url}")

        await page.goto(start_url, wait_until="domcontentloaded")

        # -------- COLLECT ALL TARGET URLS --------
        urls_to_scrape = []

        category_links = await page.query_selector_all(".nav-link.category-link")
        cat_paths = [await link.get_attribute("href") for link in category_links]

        for path in cat_paths:
            cat_url = urljoin(BASE_URL, path)
            await page.goto(cat_url)

            subcat_links = await page.query_selector_all(".nav-link.subcategory-link")
            sub_paths = [await link.get_attribute("href") for link in subcat_links]

            targets = sub_paths if sub_paths else [path]

            for t in targets:
                urls_to_scrape.append(urljoin(BASE_URL, t))

        await page.close()

        logging.info(f"Total pages to scrape: {len(urls_to_scrape)}")

        # -------- CONCURRENT SCRAPING --------
        semaphore = asyncio.Semaphore(CONCURRENT_TASKS)

        async def limited_scrape(url):
            async with semaphore:
                logging.info(f"Scraping: {url}")
                return await scrape_page(context, url)

        tasks = [limited_scrape(url) for url in urls_to_scrape]
        results = await asyncio.gather(*tasks)

        # -------- FLATTEN DATA --------
        full_data = [item for sublist in results for item in sublist]

        if full_data:
            df = pd.DataFrame(full_data)
            df.to_csv(f"{OUTPUT_FILE}.csv", index=False)
            df.to_excel(f"{OUTPUT_FILE}.xlsx", index=False)

            logging.info(f"SUCCESS: {len(df)} unique items saved.")

        await browser.close()


# ---------------- RUN ----------------
if __name__ == "__main__":
    asyncio.run(main())