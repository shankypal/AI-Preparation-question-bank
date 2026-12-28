terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.20"
    }
  }
}

variable "region" {
  type = string
}

variable "prefix" {
  type    = string
  default = "interview-demo"
}

provider "aws" {
  region = var.region
}

resource "aws_sqs_queue" "failed" {
  name                      = "${var.prefix}-failed"
  message_retention_seconds = 1209600
  sqs_managed_sse_enabled   = true
}

resource "aws_sqs_queue" "ingestion" {
  name                       = "${var.prefix}-ingestion"
  visibility_timeout_seconds = 180
  receive_wait_time_seconds  = 20
  message_retention_seconds  = 345600
  sqs_managed_sse_enabled    = true
  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.failed.arn
    maxReceiveCount     = 5
  })
}

output "ingestion_url" {
  value = aws_sqs_queue.ingestion.url
}
