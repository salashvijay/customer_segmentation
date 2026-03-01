"""Customer Segmentation API"""
from flask import Blueprint, jsonify, request
from app.services.segmentation_service import SegmentationServiceImpl

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/health', methods=['GET'])
def health(): return jsonify({'status': 'healthy'}), 200

@api_bp.route('/summary', methods=['GET'])
def summary():
    from app import db
    return jsonify(SegmentationServiceImpl(db.session).get_summary()), 200

@api_bp.route('/distribution', methods=['GET'])
def distribution():
    from app import db
    return jsonify(SegmentationServiceImpl(db.session).get_segment_distribution()), 200

@api_bp.route('/profiles', methods=['GET'])
def profiles():
    from app import db
    return jsonify(SegmentationServiceImpl(db.session).get_segment_profiles()), 200

@api_bp.route('/segment/<int:segment_id>/customers', methods=['GET'])
def customers(segment_id):
    from app import db
    limit = request.args.get('limit', 20, type=int)
    return jsonify(SegmentationServiceImpl(db.session).get_customers_in_segment(segment_id, limit)), 200

@api_bp.route('/metrics', methods=['GET'])
def metrics():
    from app import db
    return jsonify(SegmentationServiceImpl(db.session).get_segment_metrics()), 200

@api_bp.route('/ltv-distribution', methods=['GET'])
def ltv_dist():
    from app import db
    return jsonify(SegmentationServiceImpl(db.session).get_customer_lifetime_value_dist()), 200

@api_bp.route('/active-segments', methods=['GET'])
def active():
    from app import db
    return jsonify(SegmentationServiceImpl(db.session).get_active_segments()), 200

@api_bp.route('/history', methods=['GET'])
def history():
    from app import db
    limit = request.args.get('limit', 10, type=int)
    return jsonify(SegmentationServiceImpl(db.session).get_segmentation_history(limit)), 200

@api_bp.route('/segment', methods=['POST'])
def create_segment():
    from app import db
    from app.config.settings import Segment
    data = request.get_json()
    segment = Segment(segment_name=data.get('name'), customer_count=0)
    db.session.add(segment)
    db.session.commit()
    return jsonify({'message': 'Segment created', 'id': segment.id}), 201
