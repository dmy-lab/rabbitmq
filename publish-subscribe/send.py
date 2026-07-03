import pika
import sys

from client.rabbitmq_client import parameters

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# 创建了一个日志交换机
"""fanout是广播，也就是会让所有消费者收到消息"""
channel.exchange_declare(exchange='logs', exchange_type='fanout')

message = "info: Hello World! 1111"
channel.basic_publish(exchange='logs', routing_key='', body=message)
print(f" [x] Sent {message}")
connection.close()