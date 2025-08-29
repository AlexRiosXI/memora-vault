from memora_vault.utils.printing import print_cyan
from memora_vault.utils.question import ask_question
from memora_vault.apis.aws import upload_bytes_to_s3
from memora_vault.utils.redundancy import get_file_name

def create_s3_storage_config():
    bucket_name = None
    region = None
    print_cyan("Creating s3 storage config")
    bucket_name = ask_question("Enter the name of the bucket: ", nullable=False)
    region = ask_question("Enter the region: ", nullable=False, options=["us-east-1", "us-east-2", "us-west-2", "eu-west-1", "eu-central-1", "ap-northeast-1", "ap-northeast-2", "ap-southeast-1", "ap-southeast-2", "ap-south-1", "sa-east-1", "ca-central-1", "cn-north-1", "cn-northwest-1", "eu-north-1", "me-south-1", "af-south-1", "ap-east-1", "ap-south-2", "eu-south-1", "il-central-1", "me-central-1", "us-gov-east-1", "us-gov-west-1", "us-iso-east-1", "us-iso-west-1", "us-isob-east-1", "us-isob-west-1"])
    return {
        "type": "s3",
        "bucket_name": bucket_name,
        "region": region
    }

def execute_s3_storage_work(storage_config: dict, dump: bytes, work_name: str):
    print_cyan("Uploading dump to s3")
    file_name = get_file_name(work_name)
    upload_bytes_to_s3(storage_config["bucket_name"], file_name, dump, storage_config["region"])