provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  
  # Evita validaciones que fallan en local
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  # ¡SOLUCIÓN 1! Usar Path Style para S3 (localhost:4566/bucket en vez de bucket.localhost)
  s3_use_path_style           = true

  endpoints {
    # ¡SOLUCIÓN 2! Usar 127.0.0.1 en lugar de localhost para evitar IPv6
    s3  = "http://127.0.0.1:4566"
    sqs = "http://127.0.0.1:4566"
  }
}

# (Deja los recursos de abajo igual: el bucket y la cola)
resource "aws_s3_bucket" "facturas" {
  bucket = "neobank-facturas-oviedo"
}

resource "aws_sqs_queue" "notificaciones_cola" {
  name = "alertas-fraude"
}
