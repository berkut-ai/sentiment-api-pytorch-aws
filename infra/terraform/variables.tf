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


variable "memory" {
  type        = string
  default     = "3072"
  description = "App Runner memory in MB"
}

variable "model_name" {
  type        = string
  default     = "distilbert-base-uncased-finetuned-sst-2-english"
}