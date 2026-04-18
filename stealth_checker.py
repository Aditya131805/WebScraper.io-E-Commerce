import asyncio
from playwright.async_api import async_playwright

async def run_manual_check():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False,
                                          args=["--disable-blink-features=AutomationControlled",
                                                "--use-gl=deafault"
                                                ])
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        await page.add_init_script("""
            # Hides the 'webdriver' flag
            Object.defineProperty(navigator, 'webdriver', { get: () => false });
            
            # Mimics a real Chrome browser environment
            window.chrome = { runtime: {} };
            
            # Adds fake plugins to look like a human browser
            Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3, 4, 5] });
        """)

        print("Checking manual stealth on Sannysoft...")
        await page.goto("https://bot.sannysoft.com/")
        
        await asyncio.sleep(15) 
        await browser.close()

asyncio.run(run_manual_check())