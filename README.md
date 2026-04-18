# 🕷️ Smart E-Commerce Web Scraper

A production-style asynchronous web scraper built using Playwright and BeautifulSoup, designed to simulate real-user behavior and efficiently extract structured e-commerce data.

This project demonstrates real-world scraping techniques including concurrency, stealth browsing, retry logic, and clean data handling.

---

## 🚀 Features

* ⚡ **Async & Concurrent Scraping** (high performance)
* 🛡️ **Stealth Mode (Anti-Bot Detection Simulation)**
* 🔁 **Retry Mechanism for Failed Requests**
* 🧠 **Smart HTML Parsing with BeautifulSoup**
* 📊 **Structured Data Output (CSV & Excel)**
* 🧹 **Clean, Modular & Production-Style Code**

---

## 💡 Key Highlights

* Implemented concurrency using `asyncio` for faster scraping
* Simulated human-like browser behavior using Playwright stealth techniques
* Built retry-safe navigation system for reliability
* Designed scalable scraping workflow with clean separation of logic

---

## 📁 Project Structure

```
├── main.py               # Main scraper script
├── stealth_checker.py    # Test stealth against bot detection
├── requirements.txt      # Dependencies
├── README.md
```

---

## 📦 Requirements

* Python 3.10+
* Google Chrome / Chromium

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Aditya131805/WebScraper.io-E-Commerce.git
cd WebScraper.io-E-Commerce
```

---

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate  

# Mac/Linux
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install Playwright Browsers

```bash
playwright install
```

> ⚠️ If Playwright fails to launch, re-run this command.

---

## ▶️ Usage

Run the scraper:

```bash
python main.py
```

---

## 🧪 Stealth Testing

To verify anti-bot detection behavior:

```bash
python stealth_checker.py
```

This opens:
👉 https://bot.sannysoft.com/

---

## 📊 Output

The scraper generates:

* `webscraper_cleaned_data.csv`
* `webscraper_cleaned_data.xlsx`

### Sample Fields:

* Category
* Product Name
* Price ($)
* Description
* Review Count

---

## 📸 Demo Output

Example of scraped data:

| Category | Product Name  | Price ($) | Review Count |
| -------- | ------------- | --------- | ------------ |
| Laptops  | Asus VivoBook | 295.99    | 3 reviews    |
| Tablets  | iPad Mini     | 199.99    | 5 reviews    |

---

## ⚠️ Common Issues & Fixes

### ❌ Excel export error

```bash
ModuleNotFoundError: No module named 'openpyxl'
```

👉 Fix:

```bash
pip install openpyxl
```

---

### ❌ Playwright browser not installed

👉 Fix:

```bash
playwright install
```

---

## 🧠 Technologies Used

* Python
* Playwright
* BeautifulSoup
* Pandas

---

## ⚠️ Disclaimer

* This project uses a **public test website** for learning purposes:
  👉 https://webscraper.io/test-sites/e-commerce/allinone

* Do NOT scrape real websites without permission.

---

## 🔥 Future Improvements

* Proxy rotation support
* CAPTCHA handling
* CLI arguments (`--category`, `--price-filter`)
* Database integration (MongoDB / PostgreSQL)
* Docker containerization

---

## 👤 Author

**Aditya Gupta**
🔗 GitHub: https://github.com/Aditya131805
🔗 LinkedIn: https://www.linkedin.com/in/aditya-gupta-771396331/

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
