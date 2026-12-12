import boto3
import os
import json

dynamodb_client = boto3.resource('dynamodb')
table_name = os.environ.get("TABLE_NAME")
table = dynamodb_client.Table(table_name)

def lambda_handler(event, context):
    try:
        response = table.update_item(
            Key = {
                "id": "visitors"
            },
            UpdateExpression = "ADD view_count :inc",
            ExpressionAttributeValues = {":inc": 1},
            ReturnValues = "UPDATED_NEW"
        )
        
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({"count": int(response["Attributes"]["view_count"])})
        }
    except Exception as e:
        print(f"Error: {e}")
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({"error": "Internal server error"})
        }