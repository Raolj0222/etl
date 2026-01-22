from sqlalchemy import create_engine

# 使用pymysql连接MySQL数据库
engine = create_engine('mysql+pymysql://root:milipwd@150.230.221.78/data_analysis')

