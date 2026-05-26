output "api_endpoint" {
  value = module.core.api_endpoint
}

output "s3_bucket" {
  value = module.core.bucket_name
}

output "jobs_table_name" {
  value = module.core.jobs_table_name
}

output "results_table_name" {
  value = module.core.results_table_name
}

output "sqs_queue_url" {
  value = module.core.sqs_queue_url
}
