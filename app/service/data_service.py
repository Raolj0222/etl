from flask import Blueprint, jsonify
from app.models import RawData, ProcessedData

# 创建 Blueprint 实例 bp，用于组织数据服务路由。
bp = Blueprint('data_service', __name__)


# 定义路由，处理 GET 请求以获取原始数据。
@bp.route('/data/raw/<int:id>', methods=['GET'])
def get_raw_data(id):
    raw_data = RawData.query.get(id)
    if raw_data:
        return jsonify({'id': raw_data.id, 'source': raw_data.source, 'data': raw_data.data, 'ingested_at': raw_data.ingested_at})
    else:
        return jsonify({'error': 'Data not found'}), 404

# 定义路由，处理get请求以获取处理后的数据
@bp.route('/data/processed/<int:id>', methods=['GET'])
def get_processed_data(id):
    processed_data = ProcessedData.query.get(id)
    if processed_data:
        return jsonify({'id': processed_data.id, 'raw_data_id': processed_data.raw_data_id, 'processed_data': processed_data.processed_data, 'processed_at': processed_data.processed_at})
    else:
        return jsonify({'error': 'Data not found'}), 404

# 注册蓝图
from app import app
app.register_blueprint(bp)
