import time
import random

def check_obstacle():
    """Эмуляция проверки ИК-датчика"""
    return random.choice([True, False])

print("🔍 Система обнаружения препятствий запущена")
print("Нажмите Ctrl+C для выхода\n")

try:
    while True:
        if check_obstacle():
            print(f"[{time.strftime('%H:%M:%S')}] ⚠️ ПРЕПЯТСТВИЕ! ⚠️")
        else:
            print(f"[{time.strftime('%H:%M:%S')}] ✅ Путь свободен")
        time.sleep(1)
except KeyboardInterrupt:
    print("\n👋 Программа завершена")
