import boto3
from botocore.exceptions import NoCredentialsError, ClientError
from dotenv import load_dotenv
import os

load_dotenv()

# publish a sample txt file to S3 bucket


s3 = boto3.client("s3")


file_path="demo.txt"
bucket_name="gauthiiibucket1"
object_key="artifacts/demo.txt"

try:
    print(f"Uploading {file_path} to s3://{bucket_name}/{object_key} ...")
    s3.upload_file(file_path, bucket_name, object_key)
    print("Upload successful!")
except FileNotFoundError:
    print("Error: File not found.")
except NoCredentialsError:
    print("Error: AWS credentials not found.")
except ClientError as e:
    print("AWS Error:", e)
