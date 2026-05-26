variable "service_name" {
  type        = string
  description = "Service name prefix for resources."
}

variable "environment" {
  type        = string
  description = "Deployment environment (dev/stage/prod)."
}

variable "aws_region" {
  type        = string
  description = "AWS region for resources."
}

variable "api_package_path" {
  type        = string
  description = "Path to the API Lambda package zip file."
}

variable "processor_package_path" {
  type        = string
  description = "Path to the processor Lambda package zip file."
}

variable "worker_package_path" {
  type        = string
  description = "Path to the worker Lambda package zip file."
}

variable "api_handler" {
  type        = string
  description = "Lambda handler for API lambda"
  default     = "backend.lambda.api_handler.lambda_handler"
}

variable "processor_handler" {
  type        = string
  description = "Lambda handler for processor lambda"
  default     = "backend.lambda.processor_handler.lambda_handler"
}

variable "worker_handler" {
  type        = string
  description = "Lambda handler for worker lambda"
  default     = "backend.lambda.worker_handler.lambda_handler"
}
