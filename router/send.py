
import pika
import sys

from client.rabbitmq_client import parameters

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# 创建了一个直接的交换机
channel.exchange_declare(exchange='direct_logs', exchange_type='direct')

severity = "error"
message = "error message"
channel.basic_publish(
    exchange='direct_logs', routing_key=severity, body=message)
print(f" [x] Sent {severity}:{message}")
connection.close()