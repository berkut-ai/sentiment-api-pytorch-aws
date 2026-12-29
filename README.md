# Sentiment Analysis API

Offline sentiment analysis REST API built with FastAPI and Hugging Face Transformers, packaged as a CPU-only Docker image and deployed to AWS ECS Express Mode via Terraform.

### **Article:**  
[AWS Community](https://builder.aws.com/content/3NhBA5cksCZuDgwWPKJqKk36Ugc/from-pytorch-to-aws-building-a-batch-enabled-inference-api-with-fastapi-and-terraform)  
[Dev.to](https://dev.to/dmr4ik/from-pytorch-to-aws-building-a-batch-enabled-inference-api-with-fastapi-and-terraform-jb8)

## What's Where

* src/api/ — FastAPI app, schemas, and offline CPU inference (inference.py, main.py, schemas.py).

* src/tests/ — pytest suites for health, single, and batch endpoints.

* Dockerfile — multi-stage CPU-only build with pre-baked weights in /opt/hf_cache.

* infra/terraform/ — ECR repository, IAM roles, and ECS Express Mode deployment.

## Quick Run
```hcl
docker build -t sentiment-api:local .
docker run -d --name sentiment-api -p 8000:8000 sentiment-api:local
```
## Deploy/Destroy via Terraform:

```hcl
cd infra/terraform
terraform init
terraform apply -target=aws_ecr_repository.app # creates ECR Repo

export REGION="eu-west-1" # or your region
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_URL="${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com/sentiment-api"

aws ecr get-login-password --region "$REGION" \
  | docker login --username AWS --password-stdin "${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com"

docker tag sentiment-api:local "${ECR_URL}:latest"
docker push "${ECR_URL}:latest"

terraform apply

terraform destroy # --force to delete non empty ECR Repo
```

