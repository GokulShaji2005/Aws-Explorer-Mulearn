
import boto3
import json
from botocore.exceptions import ClientError, BotoCoreError

# Replace with your actual μLearn member ID
SUBMITTED_BY = "gokulshaji@mulearn"

def list_aws_regions():
    try:
        # Connect to the EC2 service
        ec2 = boto3.client(
            "ec2",
            region_name="us-east-1"
        )

        # Get all AWS regions
        response = ec2.describe_regions(
            AllRegions=True
        )

        regions = []

        for region in response["Regions"]:
            regions.append({
                "region_name": region["RegionName"],
                "endpoint": region["Endpoint"],
                "opt_in_status": region.get(
                    "OptInStatus", "unknown"
                )
            })

        # Prepare output
        result = {
            "submitted_by": SUBMITTED_BY,
            "total_regions": len(regions),
            "regions": regions
        }

        print(json.dumps(result, indent=4))

    except (ClientError, BotoCoreError) as error:
        print(f"AWS Error: {error}")

if __name__ == "__main__":
    list_aws_regions()
