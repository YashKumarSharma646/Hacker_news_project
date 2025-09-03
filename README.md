# Hacker_news_project
# 🔥 Hacker News Scraper

A Python web scraping project that fetches top stories from [Hacker News](https://news.ycombinator.com/), filters them by popularity (votes), and sorts them to show the most relevant news.

---

## 📌 Features
- Scrapes multiple pages of Hacker News.
- Extracts:
  - Article **titles**
  - **Links** to original sources
  - **Vote counts**
- Filters out stories with less than **100 votes**.
- Sorts results in descending order of votes.
- Displays results in a clean format using `pprint`.

---

## 🛠️ Technologies Used
- **Python 3**
- [Requests](https://docs.python-requests.org/en/latest/) – for fetching web pages  
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) – for parsing HTML  
- `pprint` – for neat console output  

---

## 🚀 How to Run
1. Clone the repo:
   ```bash
   git clone https://github.com/YashKumarSharma646/hackernews-scraper.git
   cd hackernews-scraper
Install dependencies:

bash
Copy code
pip install requests beautifulsoup4
Run the script:

bash
Copy code
python hackernewsproject.py
