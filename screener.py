import mss
import time
from datetime import datetime
import os

# Папка для сохранения скриншотов
save_dir = "screenshots"
os.makedirs(save_dir, exist_ok=True)

print("Начнем делать скриншоты каждые 5 секунд...")
print("Нажмите Ctrl+C для остановки.")

count = 0

try:
    with mss.mss() as sct:
        while True:
            # Делаем скриншот всего основного монитора (монитор 1)
            monitor = sct.monitors[1]
            screenshot = sct.shot(mon=monitor, output=f"{save_dir}/screenshot_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.png")
            
            count += 1
            print(f"[{count}] Сохранено: {screenshot}")

            # Ждем 5 секунд
            time.sleep(5)
except KeyboardInterrupt:
    print(f"\nОстановлено. Всего сделано скриншотов: {count}")