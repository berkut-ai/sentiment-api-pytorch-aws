variable "aws_region" {
  type        = string
  default     = "eu-west-1"
  description = "AWS region (Ireland)"
}

variable "project_name" {
  type        = string
  default     = "sentiment-api"
}

variable "image_tag" {
  type        = string
  default     = "latest"
  description = "Tag of the image pushed to ECR"
}

variable "cpu" {
  type        = string
  default     = "1024"
  description = "App Runner vCPU units (1024 = 1 vCPU, 2048 = 2 vCPU)"
}

variable "memory" {
  type        = string
  default     = "3072"
  description = "App Runner memory in MB"
}

variable "model_name" {
  type        = string
  default     = "distilbert-base-uncased-finetuned-sst-2-english"
}