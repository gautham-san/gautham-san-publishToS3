# Publish Artifacts to Amazon S3 (Python + boto3)


<img width="500" alt="Screenshot 2025-11-18 at 11 02 06 PM" src="https://github.com/user-attachments/assets/135b7530-429b-4aba-8309-9c22187787b7" />


This project contains **two simple Python scripts**:

1. A **demo uploader** that uploads a single `demo.txt` file to S3.  
2. An **artifacts uploader** that uploads all build artifacts from a `dist/` folder to S3, using credentials from a `.env` file.

You can adapt these as a base for your own artifact publishing flow.

---

## Prerequisites

- Python 3.8+ installed
- An AWS account
- An S3 bucket (e.g. `gauthiiibucket1`)
- IAM user/role with permission to:
  - `s3:PutObject`
  - `s3:ListBucket` (optional but useful)

---


## Setup

### Create and activate a virtual environment (optional but recommended)

```bash
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
# .venv\Scripts\activate     # Windows (PowerShell or cmd)
pip install boto3 python-dotenv
python publishArtifacts.py
```
