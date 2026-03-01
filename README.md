# Customer Segmentation Engine

**ML Portfolio Project**: K-means clustering with customer lifetime value analysis.

## Features
- ✅ K-means clustering algorithm
- ✅ Silhouette score validation
- ✅ Segment profiling & characteristics
- ✅ Customer lifetime value distribution
- ✅ Segment stability tracking
- ✅ Interactive segment dashboard
- ✅ REST API (10+ endpoints)

## Quick Start
```bash
bash setup.sh
python run.py
```

## API Endpoints
- `GET /api/health` - Health check
- `GET /api/summary` - Segment overview
- `GET /api/distribution` - Segment sizes
- `GET /api/profiles` - Segment profiles
- `GET /api/segment/<id>/customers` - Segment members
- `GET /api/metrics` - Clustering metrics
- `GET /api/ltv-distribution` - Value distribution
- `GET /api/active-segments` - Active segments
- `GET /api/history` - Historical performance
- `POST /api/segment` - Create new segment

## Docker Deployment
```bash
docker build -t customer-segmentation .
docker run -p 5005:5005 customer-segmentation
```

## Segmentation Strategy
- Default clusters: 5 (configurable)
- Features: purchase history, frequency, RFM metrics
- Re-clustering: Monthly
- Metrics: Silhouette score, inertia, Davies-Bouldin

## Database Schema
- Customers: demographics, LTV, engagement
- Segments: cluster assignments, characteristics
- SegmentationMetric: quality scores, dates
