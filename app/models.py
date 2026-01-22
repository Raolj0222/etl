from app import db

class RawData(db.Model):
    __tablename__ = 'raw_data'
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(50), nullable=False)
    data = db.Column(db.Text, nullable=False)
    ingested_at = db.Column(db.DateTime, default=db.func.current_timestamp())

class ProcessedData(db.Model):
    __tablename__ = 'processed_data'
    id = db.Column(db.Integer, primary_key=True)
    raw_data_id = db.Column(db.Integer, db.ForeignKey('raw_data.id'))
    processed_data = db.Column(db.Text, nullable=False)
    processed_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    raw_data = db.relationship('RawData', back_populates='processed_entries')

RawData.processed_entries = db.relationship('ProcessedData', order_by=ProcessedData.id, back_populates='raw_data')



