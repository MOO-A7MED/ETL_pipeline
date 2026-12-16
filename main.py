from extract import extract_product 
from extract import extract_user
from transform import transform_product 
from transform import transform_user 
from load import load_to_postgres 

def run_pipline():
    print('starting pipline')

    product_df=extract_product()
    print('1 after extrac:',type(product_df))
    user_df=extract_user()
    print('2 after extrac:',type(user_df))
    print('extract done')

    print('strat transform')

    product_df=transform_product(product_df)
    user_df=transform_user(user_df)
    print('transform done')

    print('loading to postgres')

    load_to_postgres(product_df,'products')
    load_to_postgres(user_df,'users')

    print('loading done')
    print('ETL pipline end')

if __name__=='__main__':
    run_pipline()
