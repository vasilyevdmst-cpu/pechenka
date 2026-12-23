from ultralytics import YOLO

# 1. Загрузка предобученной модели
model = YOLO('yolov8n.pt')

# 2. Настройка параметров обучения (более 100 эпох)
results = model.train(
    data='data.yaml',
    epochs=300,
    imgsz=640,
    batch=16,
    patience=50,  # количество эпох без улучшения для ранней остановки
    project='runs',   # папка для сохранения результатов
    name='cookie_detector'  # название эксперимента
)