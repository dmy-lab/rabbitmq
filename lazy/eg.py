import pika

from client.rabbitmq_client import parameters

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# 1. 声明一个延迟交换机
channel.exchange_declare(
    exchange='my-delayed-exchange',
    exchange_type='x-delayed-message',  # 交换机的类型
    arguments={'x-delayed-type': 'direct'}  # 指定内部路由类型
)

# 2. 声明一个普通业务队列，并绑定到延迟交换机
channel.queue_declare(queue='my-queue', durable=True)
channel.queue_bind(
    exchange='my-delayed-exchange',
    queue='my-queue',
    routing_key='my-routing-key'
)

# 3. 发布一条延迟10秒的消息
channel.basic_publish(
    exchange='my-delayed-exchange',
    routing_key='my-routing-key',
    body='这条消息将在10秒后投递到 my-queue',
    properties=pika.BasicProperties(
        headers={'x-delay': 10000},  # 延迟10000毫秒
        delivery_mode=2
    )
)

print(" [x] 延迟消息已发送")
connection.close()