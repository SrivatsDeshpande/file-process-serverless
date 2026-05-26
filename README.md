# File Processing Platform

A production-style serverless file processing platform built with Python, FastAPI, AWS Lambda, and Terraform.

## Architecture

```mermaid
flowchart LR
  A[Frontend React + Vite] -->|HTTP| B[API Gateway HTTP API]
  B -->|Proxy| C[FastAPI Lambda]
  C -->|Presigned URL + DynamoDB| D[S3 Bucket]
  D -->|S3 Event| E[Processor Lambda]
  E -->|SQS Message| F[SQS Queue]
  F -->|Event Source| G[Worker Lambda]
  G -->|DynamoDB Writes| H[Jobs Table]
  G -->|DynamoDB Writes| I[Results Table]
  H -->|Query| C
  I -->|Query| C
```

## Folder structure

- `backend/` — Python FastAPI Lambda backend
- `frontend/` — React + Vite dashboard
- `terraform/` — Infrastructure as code modules and environment definitions
- `.github/workflows/` — CI configuration for lint and Terraform validation

## Features

- Create a processing job from the frontend
- Generate pre-signed S3 upload URLs
- Upload CSV files directly from the browser to S3
- Trigger asynchronous processing from S3 events
- Batch message routing via SQS and DLQ support
- Query job status and processed results
- Responsive React dashboard with status polling
- Production-grade Terraform modules and IAM separation

## Local development

### Backend

1. Create a virtual environment:
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
3. Start local FastAPI server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend

1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```
2. Start Vite:
   ```bash
   npm run dev
   ```

### Full local setup

From the repository root:

```bash
make install
```

Then run backend and frontend in separate terminals:

```bash
make backend
make frontend
```

## Terraform deployment

### Build Lambda packages

Create deployment packages for the backend lambdas before provisioning:

```bash
./scripts/package-lambdas.sh
```

This script builds the shared application layer and the Python dependency layer in `terraform/source`, while handler bundles are packaged from `backend/lambda` during Terraform execution.

> Requires a local `python3.12` interpreter so dependency packaging matches the AWS Lambda runtime.
>
> If `python3.12` is not available locally, the packaging script can fall back to Docker and build the dependencies inside an AWS Lambda-compatible Python 3.12 container. Install Docker if you prefer this option.

### Deploy

```bash
cd terraform/environments/dev
terraform init
terraform apply -auto-approve
```

### Validate

```bash
cd terraform/environments/dev
terraform fmt -recursive
terraform init -backend=false
terraform validate
```

## API Documentation

### POST /jobs
Create a new processing job and return an upload URL.

Response:

```json
{
  "job_id": "string",
  "upload_url": "string",
  "expires_in": 900
}
```

### GET /jobs/{job_id}
Get the status of a job.

Response:

```json
{
  "job_id": "string",
  "status": "PENDING|PROCESSING|COMPLETED|FAILED",
  "created_at": "string",
  "completed_at": "string|null",
  "total_rows": 0,
  "processed_rows": 0,
  "failed_rows": 0
}
```

### GET /jobs/{job_id}/results
Return processed rows for the job.

Response:

```json
{
  "job_id": "string",
  "rows": [
    {
      "row_id": "string",
      "name": "string",
      "email": "string",
      "amount": 0,
      "tax": 0,
      "status": "SUCCESS|FAILED",
      "error": null,
      "processed_at": "string"
    }
  ]
}
```

### GET /health
Health check endpoint.

## AWS Architecture

- **API Gateway HTTP API** proxies requests to the FastAPI Lambda
- **S3** stores raw CSV content uploaded via pre-signed URLs
- **S3 event trigger** invokes the processor Lambda for new CSV objects
- **SQS** buffers processing workload and supports retries
- **DynamoDB** stores job metadata and row-level results
- **Lambda** functions are separated by responsibility for API handling, event dispatch, and worker processing
- **IAM roles** are scoped to the minimum permissions required per Lambda

## Observability

- Structured JSON logging in backend Lambdas
- Metrics hooks with correlation context
- Error handlers for HTTP and background processing
- CloudWatch logs supported through Lambda execution roles

## Next steps

- Add unit tests for backend services and CSV validation
- Implement a Lambda packaging pipeline or CI artifact build
- Add secure authentication for the frontend and API
- Enable remote Terraform state for team collaboration
