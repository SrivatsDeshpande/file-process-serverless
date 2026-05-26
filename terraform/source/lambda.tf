data "archive_file" "api" {
  type        = "zip"
  source_dir  = "${path.module}/../../backend/lambda"
  output_path = "${path.module}/api.zip"
}

data "archive_file" "processor" {
  type        = "zip"
  source_dir  = "${path.module}/../../backend/lambda"
  output_path = "${path.module}/processor.zip"
}

data "archive_file" "worker" {
  type        = "zip"
  source_dir  = "${path.module}/../../backend/lambda"
  output_path = "${path.module}/worker.zip"
}

resource "aws_lambda_layer_version" "dependencies_layer" {
  layer_name          = "${local.name_prefix}-python-dependencies"
  compatible_runtimes = ["python3.12"]
  filename            = "${path.module}/layer_artifacts/deps_layer.zip"
  source_code_hash    = filebase64sha256("${path.module}/layer_artifacts/deps_layer.zip")
}

resource "aws_lambda_layer_version" "shared_code_layer" {
  layer_name          = "${local.name_prefix}-shared-code"
  compatible_runtimes = ["python3.12"]
  filename            = "${path.module}/layer_artifacts/shared_layer.zip"
  source_code_hash    = filebase64sha256("${path.module}/layer_artifacts/shared_layer.zip")
}

resource "aws_lambda_function" "api" {
  function_name    = "${local.name_prefix}-api"
  role             = aws_iam_role.api_role.arn
  handler          = var.api_handler
  runtime          = "python3.12"
  filename         = data.archive_file.api.output_path
  source_code_hash = data.archive_file.api.output_base64sha256
  layers           = [aws_lambda_layer_version.dependencies_layer.arn, aws_lambda_layer_version.shared_code_layer.arn]
  environment {
    variables = {
      ENVIRONMENT   = var.environment
      S3_BUCKET     = aws_s3_bucket.uploads.bucket
      JOBS_TABLE    = aws_dynamodb_table.jobs.name
      RESULTS_TABLE = aws_dynamodb_table.results.name
      SQS_QUEUE_URL = aws_sqs_queue.main.id
    }
  }
}

resource "aws_lambda_function" "processor" {
  function_name    = "${local.name_prefix}-processor"
  role             = aws_iam_role.processor_role.arn
  handler          = var.processor_handler
  runtime          = "python3.12"
  filename         = data.archive_file.processor.output_path
  source_code_hash = data.archive_file.processor.output_base64sha256
  layers           = [aws_lambda_layer_version.dependencies_layer.arn, aws_lambda_layer_version.shared_code_layer.arn]
  environment {
    variables = {
      SQS_QUEUE_URL = aws_sqs_queue.main.id
    }
  }
}

resource "aws_lambda_function" "worker" {
  function_name    = "${local.name_prefix}-worker"
  role             = aws_iam_role.worker_role.arn
  handler          = var.worker_handler
  runtime          = "python3.12"
  filename         = data.archive_file.worker.output_path
  source_code_hash = data.archive_file.worker.output_base64sha256
  layers           = [aws_lambda_layer_version.dependencies_layer.arn, aws_lambda_layer_version.shared_code_layer.arn]
  environment {
    variables = {
    }
  }
}
