"""
Agent 1: Weather Service
Publishes weather data to 'weather-updates' topic every 3 seconds
"""

from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

def create_producer():
    """Initialize Kafka producer"""
    try:
        producer = KafkaProducer(
            bootstrap_servers=['localhost:9092'],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        print("[SUCCESS] Connected to Kafka broker")
        return producer
    except Exception as e:
        print(f"[ERROR] Failed to connect: {e}")
        return None

def generate_weather_data():
    """Generate random weather data"""
    cities = ['Boston', 'New York', 'San Francisco', 'Seattle', 'Chicago', 'Miami']
    conditions = ['Sunny', 'Cloudy', 'Rainy', 'Heavy Rain', 'Snowy', 'Stormy', 'Foggy']
    
    return {
        'city': random.choice(cities),
        'temperature': random.randint(-10, 38),
        'condition': random.choice(conditions),
        'wind_level': random.randint(1, 5),
        'humidity': random.randint(30, 95),
        'timestamp': time.time()
    }

def main():
    """Main function"""
    producer = create_producer()
    
    if producer is None:
        return
    
    TOPIC = 'weather-updates'
    
    print("=" * 70)
    print("Weather Service started")
    print(f"Publishing to topic: {TOPIC}")
    print("Press Ctrl+C to stop")
    print("=" * 70)
    print()
    
    count = 0
    
    try:
        while True:
            # Generate and send weather data
            weather_data = generate_weather_data()
            producer.send(TOPIC, value=weather_data)
            
            count += 1
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            # Display published message
            print(f"[{timestamp}] Message #{count}")
            print(f"  City: {weather_data['city']}")
            print(f"  Temperature: {weather_data['temperature']}C")
            print(f"  Condition: {weather_data['condition']}")
            print(f"  Wind Level: {weather_data['wind_level']}/5")
            print(f"  Humidity: {weather_data['humidity']}%")
            print("-" * 70)
            
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\nWeather Service stopped")
    except Exception as e:
        print(f"\n[ERROR] {e}")
    finally:
        print(f"\nTotal messages published: {count}")
        producer.close()
        print("Producer closed")

if __name__ == "__main__":
    main()
