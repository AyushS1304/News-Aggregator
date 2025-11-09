from sqlalchemy import Column, Integer, String, Text, DateTime, TIMESTAMP, func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Article(Base):
    __tablename__ = "articles"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(512), nullable=False)
    url = Column(Text, nullable=False)  # Changed from String(2048)
    summary = Column(Text)
    content = Column(Text)
    source = Column(String(255))
    category = Column(String(255))
    published_at = Column(DateTime)
    scraped_at = Column(TIMESTAMP, server_default=func.current_timestamp())
