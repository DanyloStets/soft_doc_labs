import json
from kafka import KafkaProducer
from app.bll.strategies.i_output_strategy import IOutputStrategy

class KafkaStrategy(IOutputStrategy):
    def __init__(self):
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=['localhost:9092'],
                value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode('utf-8'),
                request_timeout_ms=2000 
            )
            print("[KAFKA] mess to broker")
        except Exception as e:
            print(f"[KAFKA ERROR] error Kafka: {e}")
            self.producer = None

    def output(self, message: str) -> None:
        if self.producer:
            try:
                payload = {"event": message, "status": "logged"}
                
                future = self.producer.send('tasks_topic', value=payload)
                self.producer.send('tasks_topic', value=payload)
                
                self.producer.flush()
                record_metadata = future.get(timeout=2)
                
                print(f"[KAFKA]: Надіслано в топік '{record_metadata.topic}' (partition {record_metadata.partition}) -> {message}")
            except Exception as e:
                print(f"[KAFKA WRITE ERROR]: Помилка відправки повідомлення: {e}")
        else:
            print(f"[KAFKA FALLBACK]: Сервер офлайн, лог у консоль -> {message}")