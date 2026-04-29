"""
Agent 3: System Monitor
Subscribes to both weather-updates and delivery-updates topics
Monitors all system activity
"""

from kafka import KafkaConsumer
import json
from datetime import datetime

def create_monitor_consumer():
    """Initialize Kafka consumer for multiple topics"""
    try:
        consumer = KafkaConsumer(
            'weather-updates',
            'delivery-updates',
            bootstrap_servers=['localhost:9092'],
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            auto_offset_reset='latest',
            group_id='system-monitor-group'
        )
        print("[SUCCESS] Monitor consumer connected")
        print("Subscribed to: weather-updates, delivery-updates")
        return consumer
    except Exception as e:
        print(f"[ERROR] Consumer failed: {e}")
        return None

def format_weather_message(data):
    """Format weather update message"""
    print("  Type: WEATHER UPDATE")
    print(f"  City: {data.get('city', 'N/A')}")
    print(f"  Temperature: {data.get('temperature', 'N/A')}C")
    print(f"  Condition: {data.get('condition', 'N/A')}")
    print(f"  Wind Level: {data.get('wind_level', 'N/A')}/5")
    print(f"  Humidity: {data.get('humidity', 'N/A')}%")

def format_delivery_message(data):
    """Format delivery update message"""
    print("  Type: DELIVERY UPDATE")
    print(f"  City: {data.get('city', 'N/A')}")
    print(f"  Weather Condition: {data.get('weather_condition', 'N/A')}")
    print(f"  Delivery Fee: ${data.get('delivery_fee', 0):.2f}")
    print(f"  Estimated Time: {data.get('estimated_time', 0)} minutes")
    print(f"  Reason: {data.get('adjustment_reason', 'N/A')}")

def main():
    """Main function"""
    consumer = create_monitor_consumer()
    
    if consumer is None:
        return
    
    print("=" * 70)
    print("System Monitor started")
    print("Monitoring all system activity")
    print("Press Ctrl+C to stop")
    print("=" * 70)
    print()
    
    # Statistics counters
    total_messages = 0
    weather_count = 0
    delivery_count = 0
    
    try:
        for message in consumer:
            topic = message.topic
            data = message.value
            total_messages += 1
            
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # Display message header
            print("=" * 70)
            print(f"[{timestamp}] Message #{total_messages}")
            print(f"Topic: {topic}")
            print("-" * 70)
            
            # Format message based on topic
            if topic == 'weather-updates':
                weather_count += 1
                format_weather_message(data)
            elif topic == 'delivery-updates':
                delivery_count += 1
                format_delivery_message(data)
            else:
                print(f"  Unknown topic: {topic}")
                print(f"  Data: {json.dumps(data, indent=4)}")
            
            # Display statistics
            print("-" * 70)
            print("Real-time Statistics:")
            print(f"  Total Messages: {total_messages}")
            print(f"  Weather Updates: {weather_count} ({weather_count/total_messages*100:.1f}%)")
            print(f"  Delivery Updates: {delivery_count} ({delivery_count/total_messages*100:.1f}%)")
            
            # System health indicator
            if weather_count > 0 and delivery_count > 0:
                ratio = delivery_count / weather_count
                if 0.8 <= ratio <= 1.2:
                    health = "HEALTHY (message flow normal)"
                else:
                    health = "WARNING (message ratio abnormal)"
                print(f"  System Status: {health}")
            
            print("=" * 70)
            print()
            
    except KeyboardInterrupt:
        print("\nSystem Monitor stopped")
    except Exception as e:
        print(f"\n[ERROR] {e}")
    finally:
        print("=" * 70)
        print("Monitoring Session Summary")
        print("=" * 70)
        print(f"  Total Messages: {total_messages}")
        print(f"  Weather Updates: {weather_count}")
        print(f"  Delivery Updates: {delivery_count}")
        
        if total_messages > 0:
            print(f"\n  Message Distribution:")
            print(f"    Weather: {weather_count/total_messages*100:.1f}%")
            print(f"    Delivery: {delivery_count/total_messages*100:.1f}%")
        
        print("=" * 70)
        consumer.close()
        print("Consumer closed")

if __name__ == "__main__":
    main()
