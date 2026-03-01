"""Project 5: Customer Segmentation"""
import os
from dataclasses import dataclass
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import func

@dataclass
class AppConfig:
    flask_port: int = int(os.getenv('FLASK_PORT', 5005))
    database_url: str = os.getenv('DATABASE_URL', 'sqlite:///segmentation.db')
    clustering_algorithm: str = os.getenv('CLUSTERING_ALGORITHM', 'kmeans')
    n_clusters: int = int(os.getenv('N_CLUSTERS', 5))

Base = declarative_base()

class Customer(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True)
    customer_id = Column(String(100), unique=True)
    age = Column(Integer)
    annual_income = Column(Float)
    purchase_frequency = Column(Integer)
    lifetime_value = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    segment_id = Column(Integer, ForeignKey('segments.id'))

class Segment(Base):
    __tablename__ = 'segments'
    id = Column(Integer, primary_key=True)
    segment_name = Column(String(100), unique=True)
    description = Column(String(500))
    customer_count = Column(Integer, default=0)
    avg_ltv = Column(Float)
    
class SegmentationMetric(Base):
    __tablename__ = 'segmentation_metrics'
    id = Column(Integer, primary_key=True)
    metric_date = Column(DateTime, default=datetime.utcnow)
    silhouette_score = Column(Float)
    inertia = Column(Float)
    segment_count = Column(Integer)

def init_db(database_url):
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    return engine, sessionmaker(bind=engine)

class SegmentationService:
    def __init__(self, session): self.session = session
    def get_summary(self):
        customer_count = self.session.query(func.count(Customer.id)).scalar() or 0
        segment_count = self.session.query(func.count(Segment.id)).scalar() or 0
        avg_ltv = self.session.query(func.avg(Customer.lifetime_value)).scalar() or 0
        return {'customers': customer_count, 'segments': segment_count, 'avg_ltv': float(avg_ltv)}
    def get_segments(self):
        segments = self.session.query(Segment).all()
        return [{'name': s.segment_name, 'size': s.customer_count, 'avg_ltv': s.avg_ltv} for s in segments]

config = AppConfig()
