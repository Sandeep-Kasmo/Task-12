from extract import *
from transform import *
from load import *
def main():

    #load dataframe
     df = load_from_dynamo("customer") 
     print(df.info())
     new_df=customer_transform(df)
     print(new_df)
     establish_conn()
     load_data(new_df,'new_table')
     close_conn()


if __name__=='__main__':
     main()