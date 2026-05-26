variable "aws_region" {
  type        = string
  description = "AWS region for resources."
  default     = "us-east-1"
}

variable "environment" {
  type        = string
  description = "Deployment environment suffix."
  default     = "dev"
}

variable "service_name" {
  type        = string
  description = "Service prefix for resource names."
  default     = "file-processing"
}

variable "api_package_path" {
  type        = string
  description = "Path to the API Lambda package zip file."
  default     = "api.zip"
}

variable "processor_package_path" {
  type        = string
  description = "Path to the processor Lambda package zip file."
  default     = "processor.zip"
}

variable "worker_package_path" {
  type        = string
  description = "Path to the worker Lambda package zip file."
  default     = "worker.zip"
}
