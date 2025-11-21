📘 README.md — End-to-End ETL Pipeline (S3 → DynamoDB → Python → MySQL)

📝 Project Overview

This project demonstrates a complete ETL (Extract–Transform–Load) workflow using AWS cloud services and local Python scripts. The pipeline includes:

Uploading data from the local system to Amazon S3

Importing the S3 file into an AWS DynamoDB table

Configuring and using AWS CLI

Extracting data from DynamoDB using Python (boto3)

Performing data cleaning & transformations using Pandas

Connecting to a local MySQL Server and loading transformed data into a table

This pipeline showcases integration between cloud services (S3, DynamoDB), Python ETL scripts, and relational databases (MySQL).

📂 Project Folder Structure

DynamoDB_ETL_Project/

│── src/

│   ├── extract.py

│   ├── transform.py

│   ├── load_mysql.py

│   ├── connection_mysql.py

│   └── utils/

│

│── README.md

│── requirements.txt

🚀 Step 1 — Upload Local File to Amazon S3

You first uploaded your dataset (CSV) from your local machine to an S3 bucket:

AWS CLI Command:

aws s3 cp localfile.csv s3://your-bucket-name/


Example file (uploaded earlier in this workspace):

/mnt/data/f0f28b43-1c42-4067-ab58-48f36314bc47.png (your real CSV was used instead)

🗄️ Step 2 — Import Data from S3 into DynamoDB

Using AWS Console:

Go to DynamoDB

Open Imports from S3

Choose your S3 bucket & file

Select Create new table or import into an existing table

Map CSV columns → DynamoDB attributes

Start import

Your data is now stored in DynamoDB.

🔧 Step 3 — Configure AWS CLI

You configured AWS CLI to allow Python/boto3 to access AWS DynamoDB.

aws configure


Entered:

AWS Access Key ID

AWS Secret Access Key

Default region (e.g., ap-south-1)

Output format (json)

Verified setup:

aws sts get-caller-identity

aws dynamodb list-tables

📥 Step 4 — Extract Data from DynamoDB using Python

You used a simple Python script (extract.py) to fetch DynamoDB table data:

import boto3

import pandas as pd

    def load_from_dynamo(table_name, region="ap-south-1"):
    
        dynamo = boto3.resource("dynamodb", region_name=region)
        
        table = dynamo.Table(table_name)
    
        items = []
        response = table.scan()
        items.extend(response.get("Items", []))
    
        while "LastEvaluatedKey" in response:
            response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
            items.extend(response.get("Items", []))
    
        return pd.DataFrame(items)
    
    df = load_from_dynamo("YourDynamoDBTable")
    print(df)


Extracted data was stored in a Pandas DataFrame for transformation.

🧹 Step 5 — Transform Data Using Pandas

Using a transform.py module, you cleaned:

Invalid dates (pd.to_datetime)

String trimming and casing

Converting lists (e.g., technologies) to comma-separated strings

Removing duplicates

Standardizing column formats

Example transformation:

    df['start_date'] = pd.to_datetime(df['start_date'], errors='coerce')
    df['project_manager'] = df['project_manager'].astype(str).str.title()
    df['technologies'] = df['technologies'].apply(
        lambda x: ', '.join(x) if isinstance(x, list) else x
    )
    df.drop_duplicates(inplace=True)

🗃️ Step 6 — Load Transformed Data into MySQL

You connected to MySQL using mysql.connector:

    import mysql.connector
    
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="yourpassword",
        database="yourdb"
    )


Then created a table and inserted data based on DataFrame schema:

    cursor.execute(f"DROP TABLE IF EXISTS {table_name}")
    
    create_sql = """
    CREATE TABLE projects (
        project_id VARCHAR(255),
        project_name VARCHAR(255),
        start_date DATETIME,
        end_date DATETIME,
        technologies VARCHAR(255),
        ...
    )
    """
    cursor.execute(create_sql)
    
    cursor.executemany(insert_sql, data)
    conn.commit()


Successfully loaded your transformed dataset into MySQL.

🏁 Final Output

✔ Data successfully uploaded → S3
✔ Imported into DynamoDB
✔ Extracted via Python
✔ Transformed using Pandas
✔ Loaded into MySQL relational database

You now have a complete cloud-to-local ETL pipeline.

🔧 Technologies Used
Layer	Technology
Cloud Storage	Amazon S3
NoSQL Database	Amazon DynamoDB
CLI Tool	AWS CLI
Extraction	Python + boto3
Transformation	Python + Pandas
Loading	MySQL + mysql.connector
OS	Windows / PowerShell
📌 How to Run the Pipeline

Configure AWS:

aws configure


Run extractor:

python extract.py


Run transform:

python transform.py


Load to MySQL:

python load_mysql.py

📄 Author

Sandeep Reddy

Python | AWS | DynamoDB | MySQL | ETL Pipelines

