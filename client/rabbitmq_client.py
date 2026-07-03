import pika

credentials = pika.PlainCredentials('root', '201120')  # 或使用你自己的账号
parameters = pika.ConnectionParameters(
        host='192.168.6.100',
        port=5672,  # 默认端口
        credentials=credentials
    )