# AWS Explorer

## Project Overview
AWS Explorer is a Python application that uses the AWS SDK for Python (Boto3) to retrieve and display information about available AWS regions.

## 1. Environment Setup

### Prerequisites
- Python 3 installed
- AWS CLI installed
- An AWS account
- An IAM user with permission to describe AWS regions

### Install dependencies

Clone the repository and open its folder:

```powershell
git clone https://github.com/YOUR-GITHUB-USERNAME/aws-explorer.git
cd aws-explorer
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required Python package:

```powershell
pip install -r requirements.txt
```

### Configure AWS credentials

Run:

```powershell
aws configure
```

Enter your AWS Access Key ID and Secret Access Key locally. Set your default region (for example, `ap-south-1`) and output format (`json`).

**Security:** AWS credentials are stored locally and must never be committed to GitHub.

## 2. Run the Application

Run the following command:

```powershell
python list_regions.py
```

The application retrieves AWS region information using Boto3 and displays the results in JSON format.

## 3. Solution Explanation

The application:
1. Creates an EC2 client using Boto3.
2. Calls the `DescribeRegions` API.
3. Retrieves region names, endpoints, and opt-in statuses.
4. Displays the results as formatted JSON.
5. Includes the submitter's MUID in the output using the `submitted_by` field.

The IAM user is granted the `ec2:DescribeRegions` permission required by the application.

## 4. Execution Proof

See the screenshot in `screenshots/execution-output.png` for proof of successful execution.

## 5. IAM Permissions Proof

See `screenshots/iam-policy.png` for the IAM user's permissions policy.

## 6. Credential Security

AWS credentials are configured locally using `aws configure` and stored in the local AWS credentials file. The credentials file is not included in this repository.

Sensitive credentials must never be uploaded to GitHub.
