from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 配置数据库
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:password@localhost/mydatabase'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# 创建数据模型并显式指定表名
class Data(db.Model):
    __tablename__ = 'test_data'  # 显式指定表名

    id = db.Column(db.Integer, primary_key=True)
    field1 = db.Column(db.String(80), unique=True, nullable=False)
    field2 = db.Column(db.String(120), unique=True, nullable=False)

    def __init__(self, field1, field2):
        self.field1 = field1
        self.field2 = field2


# 临时存储数据的列表
temp_storage = []


@app.route('/post_data', methods=['POST'])
def post_data():
    data = request.get_json()
    field1 = data.get('field1')
    field2 = data.get('field2')

    # 将数据存储在临时列表中
    temp_storage.append(data)
    return jsonify({"message": "Data received successfully!"}), 200


@app.route('/process_and_store', methods=['POST'])
def process_and_store():
    for data in temp_storage:
        field1 = data.get('field1')
        field2 = data.get('field2')

        # 检查数据库中是否已经存在相同的数据
        existing_data = Data.query.filter_by(field1=field1, field2=field2).first()
        if existing_data:
            continue  # 如果数据已经存在，跳过此条数据

        new_data = Data(field1, field2)
        db.session.add(new_data)

    db.session.commit()
    temp_storage.clear()

    return jsonify({"message": "Data processed and stored successfully!"}), 200


if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)
