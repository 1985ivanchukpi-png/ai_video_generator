import os

def generate_video_concept(topic):
    print(f"Генерация сценария для темы: {topic}")
    return f"Видео на тему {topic} готово к монтажу!"

if __name__ == "__main__":
    topic = "Автоматизация на Python"
    print(generate_video_concept(topic))
