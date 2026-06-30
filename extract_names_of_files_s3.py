import boto3
import pandas as pd

# Configuration
bucket_name = "ol-rd4ai-multimodal-dev"
prefix = "atlas_pdf_image_output/"  # S3 prefix (folder path)
output_csv = "s3_image_files.csv"

# Create S3 client
s3 = boto3.client("s3")

files_data = []

# Handle pagination for large folders
paginator = s3.get_paginator("list_objects_v2")

for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
    if "Contents" in page:
        for obj in page["Contents"]:
            # Skip folder placeholders
            if obj["Key"].endswith("/"):
                continue

            files_data.append({
                "file_name": obj["Key"].split("/")[-1],
                "file_path": obj["Key"],
                "size_bytes": obj["Size"]
            })

# Save to CSV
df = pd.DataFrame(files_data)
df.to_csv(output_csv, index=False)

print(f"Saved {len(df)} records to {output_csv}")