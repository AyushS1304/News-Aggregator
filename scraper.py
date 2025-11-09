import requests
from bs4 import BeautifulSoup
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Article
import os

# MySQL connection
DB_URL = "mysql+pymysql://newsuserr:helloworlds@localhost/newsdb"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def scrape_hackernews():
    print("🔍 Scraping Hacker News...")
    url = "https://news.ycombinator.com/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    articles = []

    for item in soup.select(".athing"):
        title_tag = item.select_one(".titleline a")
        if not title_tag:
            continue
        title = title_tag.text
        link = title_tag["href"]
        articles.append({
            "title": title,
            "url": link,
            "summary": "Tech headline from Hacker News",
            "source": "Hacker News",
            "category": "Technology"
        })
    return articles

def save_to_db(articles):
    session = Session()
    count = 0
    for a in articles:
        exists = session.query(Article).filter_by(url=a["url"]).first()
        if not exists:
            session.add(Article(**a))
            count += 1
    session.commit()
    session.close()
    print(f"✅ Saved {count} new articles to database.")

if __name__ == "__main__":
    data = scrape_hackernews()
    save_to_db(data)
