import boto3
from botocore.exceptions import NoCredentialsError, ClientError
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

# publish artifacts to S3 bucket

BUCKET_NAME = "gauthiiibucket1"
ARTIFACT_DIR = "dist"
S3_PREFIX = "artifacts"
ALLOWED_EXTENSIONS = (".whl", ".tar.gz", ".zip")

def create_s3_client():
    """Create S3 client using credentials from environment variables."""
    return boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION", "us-east-1"),
    )

def upload_file_to_s3(s3_client, file_path: Path) -> None:
    """Upload a single file to S3 under S3_PREFIX/filename."""
    object_key = f"{S3_PREFIX}/{file_path.name}" if S3_PREFIX else file_path.name

    try:
        print(f"Uploading {file_path} to s3://{BUCKET_NAME}/{object_key} ...")
        s3_client.upload_file(str(file_path), BUCKET_NAME, object_key)
        print("  ✅ Upload successful!")
    except FileNotFoundError:
        print(f"  ❌ Error: File not found: {file_path}")
    except NoCredentialsError:
        print("  ❌ Error: AWS credentials not found.")
    except ClientError as e:
        print("  ❌ AWS Error:", e)

def main():
    s3 = create_s3_client()

    artifact_dir = Path(ARTIFACT_DIR)

    if not artifact_dir.exists() or not artifact_dir.is_dir():
        print(f"❌ Artifact directory '{artifact_dir}' does not exist or is not a directory.")
        return

    artifacts = [
        p for p in artifact_dir.iterdir()
        if p.is_file() and p.name.lower().endswith(ALLOWED_EXTENSIONS)
    ]

    if not artifacts:
        print(f"⚠️ No artifacts found in '{artifact_dir}' with extensions {ALLOWED_EXTENSIONS}")
        return

    print(f"Found {len(artifacts)} artifact(s) in '{artifact_dir}':")
    for p in artifacts:
        print(f"  - {p.name}")

    print("\nStarting upload...\n")
    for artifact in artifacts:
        upload_file_to_s3(s3, artifact)

    print("\nAll done ✅")

if __name__ == "__main__":
    main()
