from flask import Flask, render_template, request, abort
from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker
from models import Base, Article
from math import ceil

app = Flask(__name__)

# Connect to MySQL
DB_URL = "mysql+pymysql://newsuserr:helloworlds@localhost/newsdb"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

PER_PAGE = 8

@app.route("/")
def index():
    session = Session()
    q = request.args.get("q", "").strip()
    page = int(request.args.get("page", 1))
    query = session.query(Article)

    if q:
        query = query.filter(or_(
            Article.title.like(f"%{q}%"),
            Article.summary.like(f"%{q}%"),
            Article.content.like(f"%{q}%")
        ))

    total = query.count()
    pages = ceil(total / PER_PAGE)
    articles = query.order_by(Article.scraped_at.desc()).offset((page - 1) * PER_PAGE).limit(PER_PAGE).all()

    session.close()
    return render_template("index.html", articles=articles, page=page, pages=pages, q=q)

@app.route("/article/<int:id>")
def article_detail(id):
    session = Session()
    article = session.query(Article).get(id)
    session.close()
    if not article:
        abort(404)
    return render_template("article.html", article=article)

if __name__ == "__main__":
    app.run(debug=True)
