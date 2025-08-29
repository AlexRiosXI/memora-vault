import boto3
from botocore.exceptions import BotoCoreError, ClientError
from dotenv import load_dotenv
import os
from memora_vault.utils.printing import print_success
def get_aws_credentials():
    if not os.path.exists(".aws"):
        raise Exception("AWS credentials file not found, .aws file not found should be in the root of the project")
    load_dotenv(".aws")
    return os.getenv("AWS_ACCESS_KEY_ID"), os.getenv("AWS_SECRET_ACCESS_KEY")
        

def upload_bytes_to_s3(bucket_name, object_key, data_bytes, region=None):
    try:
        aws_access_key_id, aws_secret_access_key = get_aws_credentials()
        session_params = {}
        if aws_access_key_id and aws_secret_access_key:
            session_params['aws_access_key_id'] = aws_access_key_id
            session_params['aws_secret_access_key'] = aws_secret_access_key
        if region:
            session_params['region_name'] = region

        s3_client = boto3.client('s3', **session_params)

        response = s3_client.put_object(
            Bucket=bucket_name,
            Key=object_key,
            Body=data_bytes
        )
        print_success(f"Uploaded dump to s3")
        return response
    except (BotoCoreError, ClientError) as e:
        raise Exception(f"Error uploading bytes to s3: {e}")
