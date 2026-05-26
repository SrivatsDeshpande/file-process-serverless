output "api_endpoint" {
  value = aws_apigatewayv2_api.api.api_endpoint
}

output "bucket_name" {
  value = aws_s3_bucket.uploads.bucket
}

output "bucket_arn" {
  value = aws_s3_bucket.uploads.arn
}

output "jobs_table_name" {
  value = aws_dynamodb_table.jobs.name
}

output "results_table_name" {
  value = aws_dynamodb_table.results.name
}

output "sqs_queue_url" {
  value = aws_sqs_queue.main.id
}

output "sqs_queue_arn" {
  value = aws_sqs_queue.main.arn
}

output "api_lambda_arn" {
  value = aws_lambda_function.api.arn
}

output "processor_lambda_arn" {
  value = aws_lambda_function.processor.arn
}

output "worker_lambda_arn" {
  value = aws_lambda_function.worker.arn
}
