# 📚 Book Data Scraper & Analyzer

A Python project that scrapes book data (title, price, rating, availability)
from [books.toscrape.com](https://books.toscrape.com) — a website built for
practicing web scraping — stores it in a SQLite database, and generates
data visualizations and reports.

## 🔧 Tech Stack
- **Python** – core logic
- **Requests** – fetching HTML pages
- **BeautifulSoup** – parsing HTML and extracting data
- **SQLite** – lightweight database for storing scraped data
- **Pandas** – data analysis
- **Matplotlib** – data visualization (charts)

## 🚀 Features
- Scrapes multiple pages of book data automatically
- Stores structured data in a relational database
- Generates rating distribution and price distribution charts
- Exports data to CSV for further use
- Polite scraping (delay between requests, error handling)

## 📂 Project Structure
```
web_scraper_project/
├── scraper.py       # Web scraping logic
├── database.py       # SQLite database operations
├── analyze.py         # Data analysis & chart generation
├── main.py             # Runs the full pipeline
├── requirements.txt
└── README.md
```

## ▶️ How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the full pipeline:
   ```bash
   python main.py
   ```

3. Output files generated:
   - `books.db` – SQLite database with all scraped data
   - `books_data.csv` – exported data
   - `rating_distribution.png` – bar chart of ratings
   - `price_distribution.png` – histogram of prices

## 📊 Sample Insights Generated
- Average, minimum, and maximum book price
- Number of books per rating category
- Visual price distribution across the catalogue

## 💡 Possible Future Improvements
- Add scheduling (scrape data daily using `schedule` library)
- Build a simple Flask/Streamlit dashboard to view data
- Add scraping for multiple categories/genres
- Store data in cloud (AWS S3 / RDS) instead of local SQLite

## 👤 Author
[Your Name]
