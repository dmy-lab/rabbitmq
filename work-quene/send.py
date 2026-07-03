"""工作队列默认的工作方式，是轮询"""

"""发送方"""

import pika
import sys

from client.rabbitmq_client import parameters

connection = pika.BlockingConnection(parameters)
channel = connection.channel()
"""durable=True  将消息队列持久化，保证rabbitmq重启后队列不会丢失,这种方式，需要同时应用到生产者和消费者"""
channel.queue_declare(queue='task_queue', durable=True, arguments={'x-queue-type': 'quorum'})

message = ' '.join(sys.argv[1:]) or "Hello World!"
channel.basic_publish(
    exchange='',
    routing_key='task_queue',
    body=message,
    properties=pika.BasicProperties(
        delivery_mode=pika.DeliveryMode.Persistent
    ))   # 通过这个参数让我们的消息持久化
print(f" [x] Sent {message}")
connection.close()