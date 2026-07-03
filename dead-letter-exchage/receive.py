import pika

from client.rabbitmq_client import parameters

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

def callback(ch, method, properties, body):
    print(f" [x] {body}")

channel.basic_consume(
    queue="dlx.queue", on_message_callback=callback, auto_ack=True)

channel.start_consuming()