"""
main.py
-------
Poora pipeline ek saath chalane ke liye:
1. Website scrape karo
2. Database me save karo
3. Analysis + graphs generate karo

Run karne ke liye: python main.py
"""

from scraper import scrape_all_pages
from database import create_table, insert_books, clear_table
import analyze


def run_pipeline(num_pages=5):
    print("Step 1: Database table taiyar kar rahe hain...")
    create_table()

    print("\nStep 2: Website scrape kar rahe hain...")
    books = scrape_all_pages(num_pages=num_pages)

    print("\nStep 3: Data database me save kar rahe hain...")
    insert_books(books)

    print("\nStep 4: Analysis aur graphs bana rahe hain...")
    df = analyze.load_data()
    analyze.show_summary(df)
    analyze.plot_rating_distribution(df)
    analyze.plot_price_distribution(df)
    analyze.export_to_csv(df)

    print("\n✅ Pipeline complete! Check kar lo: books.db, *.png, books_data.csv")


if __name__ == "__main__":
    run_pipeline(num_pages=5)
