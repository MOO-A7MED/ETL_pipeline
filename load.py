from sqlalchemy import create_engine

user='postgres'
port=54321
host='localhost'
password='inter your password here'
db_name='fake_store_api'

def load_to_postgres(df,table_name):
    engine=create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db_name}')

    df.to_sql(table_name,
              engine,
              if_exists='replace',
              index=False )
    print('loading data successfully ')


   
