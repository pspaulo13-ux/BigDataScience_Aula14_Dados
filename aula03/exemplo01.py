import pandas as pd
from sqlalchemy import create_engine

host = 'localhost' #127.0.0.1
user = 'root'
password = ''
database = 'bd_aula14_out2026'          
engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')  

query1 = "SELECT * FROM cadastro_produtos "

df_produtos = pd.read_sql(query1, engine)

print(df_produtos)

query2 = "SELECT * FROM cadastro_produtos WHERE tipo do produto = '
