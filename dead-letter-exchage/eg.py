import pika
import time

from client.rabbitmq_client import parameters

# 建立连接和通道
connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# --- 1. 声明死信交换机 (DLX) 和 死信队列 (DLQ) ---
# 死信交换机，类型为 direct
channel.exchange_declare(exchange='dlx.exchange', exchange_type='direct')
# 死信队列
channel.queue_declare(queue='dlx.queue', durable=True)
# 将死信队列绑定到死信交换机，路由键为 'dlx.routing.key'
channel.queue_bind(queue='dlx.queue', exchange='dlx.exchange', routing_key='dlx.routing.key')

# --- 2. 声明普通业务队列，并为其配置死信交换机 ---
# 关键参数：x-dead-letter-exchange 指定死信交换机
#           x-dead-letter-routing-key 指定死信消息的路由键（可选，默认使用原消息路由键）
queue_args = {
    'x-dead-letter-exchange': 'dlx.exchange',          # 指定死信交换机 [citation:1][citation:5]
    'x-dead-letter-routing-key': 'dlx.routing.key',    # 指定死信路由键 [citation:1]
    # 可选的，用于演示触发死信的参数
    # 'x-message-ttl': 5000,                           # 消息5秒后过期，触发死信 [citation:1][citation:5]
    # 'x-max-length': 2,                               # 队列最大长度，超限触发死信 [citation:1][citation:5]
}
channel.queue_declare(queue='normal.queue', durable=True, arguments=queue_args)

print("✅ 队列和交换机声明完成")

# --- 3. 模拟触发死信：消费者拒绝消息 ---
def callback(ch, method, properties, body):
    print(f" [消费者] 收到消息: {body.decode()}")
    # 手动拒绝消息，并设置 requeue=False，这条消息会被发送到死信交换机 [citation:1][citation:5][citation:12]
    ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
    print(f" [消费者] 已拒绝消息: {body.decode()}")

# 消费者监听普通队列，关闭自动确认，开启手动确认
channel.basic_consume(queue='normal.queue', on_message_callback=callback, auto_ack=False)

# 启动消费者
print(' [*] 等待普通队列消息，按 CTRL+C 退出')
channel.start_consuming()