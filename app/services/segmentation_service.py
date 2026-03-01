"""Customer Segmentation Service"""
from datetime import datetime, timedelta
from sqlalchemy import func, desc

class SegmentationServiceImpl:
    def __init__(self, session): self.session = session
    def get_summary(self):
        from app.config.settings import Customer, Segment
        total = self.session.query(func.count(Customer.id)).scalar() or 0
        segments = self.session.query(func.count(func.distinct(Segment.segment_name))).scalar() or 0
        return {'total_customers': total, 'segments': segments}
    def get_segment_distribution(self):
        from app.config.settings import Segment, Customer
        dist = self.session.query(Segment.segment_name, func.count(Customer.id)).group_by(Segment.segment_name).all()
        return [{'segment': d[0], 'count': d[1]} for d in dist]
    def get_segment_profiles(self):
        from app.config.settings import Segment
        profiles = self.session.query(Segment).all()
        return [{'name': s.segment_name, 'size': s.customer_count, 'characteristics': s.characteristics, 'created': s.creation_date.isoformat()} for s in profiles]
    def get_customers_in_segment(self, segment_id, limit=20):
        from app.config.settings import Customer, Segment
        customers = self.session.query(Customer).join(Segment).filter(Segment.id == segment_id).limit(limit).all()
        return [{'id': c.id, 'name': c.name, 'value': float(c.lifetime_value)} for c in customers]
    def get_segment_metrics(self):
        from app.config.settings import SegmentationMetric
        latest = self.session.query(SegmentationMetric).order_by(desc(SegmentationMetric.calculation_date)).first()
        if latest: return {'silhouette_score': float(latest.silhouette_score), 'inertia': float(latest.inertia)}
        return {'silhouette_score': 0, 'inertia': 0}
    def get_customer_lifetime_value_dist(self):
        from app.config.settings import Customer
        low = self.session.query(func.count(Customer.id)).filter(Customer.lifetime_value < 1000).scalar() or 0
        mid = self.session.query(func.count(Customer.id)).filter((Customer.lifetime_value >= 1000) & (Customer.lifetime_value < 5000)).scalar() or 0
        high = self.session.query(func.count(Customer.id)).filter(Customer.lifetime_value >= 5000).scalar() or 0
        return {'low': low, 'mid': mid, 'high': high}
    def get_active_segments(self):
        from app.config.settings import Segment
        active = self.session.query(Segment).filter(Segment.active == True).all()
        return [{'id': s.id, 'name': s.segment_name, 'size': s.customer_count} for s in active]
    def get_segmentation_history(self, limit=10):
        from app.config.settings import SegmentationMetric
        history = self.session.query(SegmentationMetric).order_by(desc(SegmentationMetric.calculation_date)).limit(limit).all()
        return [{'date': m.calculation_date.isoformat(), 'silhouette': float(m.silhouette_score)} for m in history]
