# Memora Vault

A secure and efficient data storage and management system.

## Quick Setup

### 1. Project Configuration
Create a `config` folder in the root directory to store all project configuration files.

### 2. Logs Directory
Create a `logs` folder in the root directory to store application logs.

### 3. AWS S3 Configuration (Optional)
If you want to use AWS S3 storage, create a `.aws` file with the following environment variables:

```bash
AWS_ACCESS_KEY_ID=your_access_key_here
AWS_SECRET_ACCESS_KEY=your_secret_key_here
```

**Note:** Ensure your AWS credentials have `s3:PutObject` scope permissions.

## Project Structure

```
memora-vault/
├── memora_vault/          # Main package
├── config/                # Configuration files
├── logs/                  # Application logs
└── .aws                   # AWS credentials (optional)
```

## Getting Started

1. Clone the repository
2. Install dependencies: `poetry install`
3. Set up the required directories
4. Configure AWS credentials if using S3
5. Run the application: `python -m memora_vault.main`

