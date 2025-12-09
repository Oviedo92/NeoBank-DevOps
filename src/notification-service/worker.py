import boto3
import time
import os

# Conectamos a LocalStack (AWS Falso)
sqs = boto3.client('sqs', 
                  endpoint_url='http://localstack:4566',
                  region_name='us-east-1',
                  aws_access_key_id='test',
                  aws_secret_access_key='test')

print("Iniciando Worker de Notificaciones...")

while True:
    try:
        # Simulamos leer cola
        print("Buscando mensajes en SQS...")
        time.sleep(5)
    except Exception as e:
        print(f"Esperando a LocalStack... {e}")
        time.sleep(5)
