# 1. Create a KMS Key for Secret Encryption
resource "aws_kms_key" "pipeline_key" {
  description             = "KMS key for encrypting pipeline secrets"
  deletion_window_in_days = 10
  enable_key_rotation     = true
}

# 2. Store the Secret in AWS Secrets Manager
resource "aws_secretsmanager_secret" "db_creds" {
  name       = "prod/app/db_credentials"
  kms_key_id = aws_kms_key.pipeline_key.arn
}

# 3. IAM Policy for "Least Privilege" 
# This is what you tell the interviewer: "I restricted access to only this secret"
resource "aws_iam_policy" "codebuild_secrets_policy" {
  name        = "CodeBuildSecretsAccess"
  description = "Allows CodeBuild to pull specific secrets"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action   = ["secretsmanager:GetSecretValue"]
        Effect   = "Allow"
        Resource = aws_secretsmanager_secret.db_creds.arn
      },
      {
        Action   = ["kms:Decrypt"]
        Effect   = "Allow"
        Resource = aws_kms_key.pipeline_key.arn
      }
    ]
  })
}

# 4. CodeBuild Project with Secret Injection
resource "aws_codebuild_project" "app_build" {
  name           = "secure-build-process"
  service_role   = aws_iam_role.codebuild_role.arn # Assume role is created above

  artifacts {
    type = "CODEPIPELINE"
  }

  environment {
    compute_type                = "BUILD_GENERAL1_SMALL"
    image                       = "aws/codebuild/amazonlinux2-x86_64-standard:3.0"
    type                        = "LINUX_CONTAINER"

    # TECHNICAL TERM: Environment Variable Injection
    # We reference the Secret ARN here so it's available in buildspec.yml
    environment_variable {
      name  = "DATABASE_PASSWORD"
      value = "${aws_secretsmanager_secret.db_creds.arn}:password::" 
      type  = "SECRETS_MANAGER"
    }
  }

  source {
    type      = "CODEPIPELINE"
    buildspec = "buildspec.yml"
  }
}

