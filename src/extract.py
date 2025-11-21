import boto3
import pandas as pd
from decimal import Decimal

# Convert DynamoDB Decimal to normal Python types
def fix_decimals(item):
    for k, v in item.items():
        if isinstance(v, Decimal):
            item[k] = int(v) if v % 1 == 0 else float(v)
    return item

# Load data from DynamoDB
def load_from_dynamo(table_name, region="ap-southeast-2"):
    dynamo = boto3.resource("dynamodb", region_name=region)
    table = dynamo.Table(table_name)

    items = []
    response = table.scan()
    items.extend(response.get("Items", []))

    while "LastEvaluatedKey" in response:
        response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
        items.extend(response.get("Items", []))

    clean_items = [fix_decimals(i) for i in items]
    return pd.DataFrame(clean_items)

# # Example use:
# df = load_from_dynamo("customer")   # <-- put your table name
# print(df)
