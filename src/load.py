import mysql.connector #type:ignore
from mysql.connector import Error 

conn=None
def establish_conn():
    global conn
    try:
        conn=mysql.connector.connect(
            host='localhost',
            user='root',
            password='*********',
            database='PythonLearningDB'
        )
        if conn and conn.is_connected():
            print('Connected to SQL')
            return conn
    except Error as e:
        print(f"Error connecting to server:{e}")
        return None

def load_data(dataframe,table_name):
    global conn
    cursor=None
    if conn is None or conn.is_connected==False:
        try:
            conn=establish_conn()
        except Exception as e:
            print(f'Unexpected Error:{e}')
            return False
    try:
        cursor=conn.cursor()
        cursor.execute(f"drop table if exists {table_name}")
        columns_def=[]
        for col in dataframe.columns:
            dtype=dataframe[col].dtype
            if 'int' in str(dtype) or 'int64' in str(dtype):
                col_type='INT'
            elif 'float' in str(dtype):
                col_type='FLOAT'
            elif 'datetime' in str(dtype):
                col_type='DATETIME'
            else:
                col_type='VARCHAR (255)'
            columns_def.append(f"`{col}` {col_type}")
        # create_sql = f"CREATE TABLE `{table_name}` (\n  " + ",\n  ".join(col_defs) + "\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;"

        create_sql=f"""
create table {table_name}(
{','.join(columns_def)})
"""
        cursor.execute(create_sql)

        if not dataframe.empty:
            placeholders=','.join(['%s']*len(dataframe.columns))
            insert_sql=f"""
insert into {table_name}({','.join([f"{c}" for c in dataframe.columns])})
values ({placeholders})"""
            data=[tuple(row) for row in dataframe.to_numpy()]
            cursor.executemany(insert_sql,data)
            conn.commit()
        print(f"Table {table_name} created successfully")
        return True
    except Error as e:
        print(f"Errror creating table:{e}")
        return False
    finally:
        cursor.close()


def close_conn():
    global conn
    try:
            if conn:
                conn.close()
                print('SQL connection closed')
    except Error as e:
        print(f"Error closing connection:{e}")
        return None

