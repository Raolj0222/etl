from app import db
from app.models import RawData

def ingest_data(source, data):
    # 创建rawdata实例，并添加到数据库中
    raw_data = RawData(source=source, data=data)
    db.session.add(raw_data)
    db.session.commit()
    return raw_data.id

# 示例数据采集
if __name__ == "__main__":
    from app import app
    with app.app_context():# 在应用上下文中执行代码

        source = "example_source"
        data = "example_data"
        ingest_data(source, data)
