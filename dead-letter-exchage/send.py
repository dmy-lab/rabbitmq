
import pika
"""
消息的发送方
"""

# 1. 创建连接
credentials = pika.PlainCredentials('root', '201120')  # 或使用你自己的账号
parameters = pika.ConnectionParameters(
    host='192.168.6.100',
    port=5672,  # 默认端口
    credentials=credentials
)

connection = pika.BlockingConnection(parameters)

channel = connection.channel()

# channel.queue_declare(queue='hello', durable=True, arguments={'x-queue-type': 'quorum'})

channel.basic_publish(exchange='', routing_key='normal.queue', body='Hello World!1111')
print(" [x] Sent 'Hello World!'")
connection.close()