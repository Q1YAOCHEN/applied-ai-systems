"""
Agent 2: Food Delivery Service
Subscribes to weather updates and adjusts delivery strategy
Publishes delivery updates to 'delivery-updates' topic
"""

from kafka import KafkaConsumer, KafkaProducer
import json
import time
from datetime import datetime

def create_consumer():
    """Initialize Kafka consumer"""
    try:
        consumer = KafkaConsumer(
            'weather-updates',
            bootstrap_servers=['localhost:9092'],
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='latest',
            group_id='food-delivery-group'
        )
        print("[SUCCESS] Consumer connected")
        return consumer
    except Exception as e:
        print(f"[ERROR] Consumer failed: {e}")
        return None

def create_producer():
    """Initialize Kafka producer"""
    try:
        producer = KafkaProducer(
            bootstrap_servers=['localhost:9092'],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        print("[SUCCESS] Producer connected")
        return producer
    except Exception as e:
        print(f"[ERROR] Producer failed: {e}")
        return None

def adjust_delivery_strategy(weather_data):
    """Adjust delivery fee and time based on weather"""
    condition = weather_data['condition']
    city = weather_data['city']
    
    # Default values
    base_fee = 5.00
    base_time = 30
    extra_fee = 0
    extra_time = 0
    reason = "Normal weather conditions"
    
    # Adjust based on weather
    if condition in ['Rainy', 'Heavy Rain']:
        extra_fee = 3.00
        extra_time = 15
        reason = "Rainy weather - slower delivery expected"
    elif condition in ['Snowy', 'Stormy']:
        extra_fee = 5.00
        extra_time = 25
        reason = "Severe weather - limited drivers available"
    
    # Calculate final values
    final_fee = base_fee + extra_fee
    final_time = base_time + extra_time
    
    return {
        'city': city,
        'weather_condition': condition,
        'delivery_fee': final_fee,
        'estimated_time': final_time,
        'adjustment_reason': reason,
        'timestamp': time.time()
    }

def main():
    """Main function"""
    consumer = create_consumer()
    producer = create_producer()
    
    if consumer is None or producer is None:
        return
    
    print("=" * 70)
    print("Food Delivery Service started")
    print("Subscribing to: weather-updates")
    print("Publishing to: delivery-updates")
    print("Press Ctrl+C to stop")
    print("=" * 70)
    print()
    
    received_count = 0
    published_count = 0
    
    try:
        for message in consumer:
            weather_data = message.value
            received_count += 1
            
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            # Display received weather data
            print(f"[{timestamp}] Received weather update #{received_count}")
            print(f"  City: {weather_data['city']}")
            print(f"  Condition: {weather_data['condition']}")
            print(f"  Temperature: {weather_data['temperature']}C")
            
            # Adjust delivery strategy
            delivery_update = adjust_delivery_strategy(weather_data)
            
            # Publish to Kafka
            producer.send('delivery-updates', value=delivery_update)
            published_count += 1
            
            # Display adjustment
            print(f"  Delivery strategy updated:")
            print(f"    Fee: ${delivery_update['delivery_fee']:.2f}")
            print(f"    Time: {delivery_update['estimated_time']} minutes")
            print(f"    Reason: {delivery_update['adjustment_reason']}")
            
            print(f"  Stats: Received={received_count} | Published={published_count}")
            print("-" * 70)
            
    except KeyboardInterrupt:
        print("\nFood Delivery Service stopped")
    except Exception as e:
        print(f"\n[ERROR] {e}")
    finally:
        print(f"\nFinal statistics:")
        print(f"  Weather updates received: {received_count}")
        print(f"  Delivery updates published: {published_count}")
        consumer.close()
        producer.close()
        print("Consumer and Producer closed")

if __name__ == "__main__":
    main()
