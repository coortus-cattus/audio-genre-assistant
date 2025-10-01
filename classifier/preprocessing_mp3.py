from pydub import AudioSegment
import numpy as np

def preprocess_mp3(file_path, segment_duration=30, target_sr=16000):
    """
    Загружает MP3 и возвращает список numpy-массивов (30 секунд, 16kHz, моно).
    """
    # Загружаем MP3
    audio = AudioSegment.from_file(file_path, format="mp3")
    
    # Конвертируем в моно и 16kHz
    audio = audio.set_channels(1)
    audio = audio.set_frame_rate(target_sr)

    # Длительность в миллисекундах
    segment_ms = segment_duration * 1000
    audio_length = len(audio)

    segments = []
    for start in range(0, audio_length, segment_ms):
        end = min(start + segment_ms, audio_length)
        chunk = audio[start:end]

        # В numpy array (float32, нормализованный в [-1, 1])
        samples = np.array(chunk.get_array_of_samples()).astype(np.float32)
        samples /= np.iinfo(chunk.array_type).max  
        segments.append(samples)

    return segments
