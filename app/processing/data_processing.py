from app import db
from app.models import RawData, ProcessedData

def process_data(raw_data_id):
    raw_data = RawData.query.get(raw_data_id)
    if raw_data:
        # 示例数据处理
        processed_data_content = raw_data.data.upper()
        processed_data = ProcessedData(raw_data_id=raw_data.id, processed_data=processed_data_content)
        db.session.add(processed_data)
        db.session.commit()
        return processed_data.id
    else:
        return None

# 示例数据处理
if __name__ == "__main__":
    from app import app
    with app.app_context():
        raw_data_id = 1
        process_data(raw_data_id)
