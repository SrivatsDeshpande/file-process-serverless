locals {
  bucket_name     = "${var.service_name}-${var.environment}-uploads"
  jobs_table_name = "${var.service_name}-${var.environment}-jobs"
  results_table_name = "${var.service_name}-${var.environment}-results"
  queue_name      = "${var.service_name}-${var.environment}-queue"
}

module "s3" {
  source      = "../../modules/s3"
  bucket_name = local.bucket_name
}

module "sqs" {
  source = "../../modules/sqs"
  name   = local.queue_name
}

module "jobs_table" {
  source     = "../../modules/dynamodb"
  table_name = local.jobs_table_name
  hash_key   = "job_id"
}

module "results_table" {
  source     = "../../modules/dynamodb"
  table_name = local.results_table_name
  hash_key   = "job_id"
  sort_key   = "row_id"
}

module "iam" {
  source = "../../modules/iam"

  api_role_name       = "${var.service_name}-${var.environment}-api-role"
  processor_role_name = "${var.service_name}-${var.environment}-processor-role"
  worker_role_name    = "${var.service_name}-${var.environment}-worker-role"

  jobs_table_arn    = module.jobs_table.table_arn
  results_table_arn = module.results_table.table_arn
  sqs_queue_arn     = module.sqs.queue_arn
  s3_bucket_arn     = module.s3.bucket_arn
}

module "api_lambda" {
  source       = "../../modules/lambda"
  function_name = "${var.service_name}-${var.environment}-api"
  handler       = "backend.lambda.api_handler.lambda_handler"
  role_arn      = module.iam.api_role_arn
  package_path  = var.api_package_path
  environment = {
    ENVIRONMENT          = var.environment
    AWS_REGION           = var.aws_region
    S3_BUCKET            = module.s3.bucket_name
    JOBS_TABLE           = module.jobs_table.table_name
    RESULTS_TABLE        = module.results_table.table_name
    SQS_QUEUE_URL        = module.sqs.queue_url
    UPLOAD_URL_TTL_SECONDS = "900"
    PROCESSOR_LAMBDA_NAME = "${var.service_name}-${var.environment}-processor"
  }
}

module "processor_lambda" {
  source       = "../../modules/lambda"
  function_name = "${var.service_name}-${var.environment}-processor"
  handler       = "backend.lambda.processor_handler.lambda_handler"
  role_arn      = module.iam.processor_role_arn
  package_path  = var.processor_package_path
  environment = {
    AWS_REGION    = var.aws_region
    SQS_QUEUE_URL = module.sqs.queue_url
  }
}

module "worker_lambda" {
  source       = "../../modules/lambda"
  function_name = "${var.service_name}-${var.environment}-worker"
  handler       = "backend.lambda.worker_handler.lambda_handler"
  module "core" {
    source = "../../modules/core"

    service_name = var.service_name
    environment  = var.environment
    aws_region   = var.aws_region

    api_package_path       = var.api_package_path
    processor_package_path = var.processor_package_path
    worker_package_path    = var.worker_package_path
  }
}
