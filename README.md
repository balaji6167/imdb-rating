# imdb-rating

🎬 IMDB-Rating Scraper

IMDB-Rating Scraper is a Python-based tool that automatically extracts IMDb movie and series ratings and stores them in a clean, structured CSV format for analysis.

✨ Features

Scrapes IMDb movie/series titles, year, rating, and rank

Exports results into a structured CSV file

Fast, lightweight, and easy to run

Supports Top-Rated, Trending, or Custom URLs

🛠 Tech Stack

Python

BeautifulSoup / Requests

Pandas

CSV Processing

📦 Output

The scraper generates a file like:
imdb_top_250_fast.csv
containing Rank, Title, Year, Rating, and more in a clean tabular format.

🚀 How to Run
git clone <your-repo-link>
cd imdb-rating-scraper
pip install -r requirements.txt
python imdb_scraper.py
