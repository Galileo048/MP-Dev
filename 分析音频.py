"""
分析《出山》音频，获取节拍和节奏信息
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import librosa
import numpy as np
import json

def analyze_audio(audio_path):
    """分析音频文件"""
    print(f"加载音频: {audio_path}")

    # 加载音频
    y, sr = librosa.load(audio_path)
    duration = librosa.get_duration(y=y, sr=sr)
    print(f"音频时长: {duration:.2f} 秒")
    print(f"采样率: {sr}")

    # 1. 检测BPM（每分钟节拍数）
    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    tempo = float(tempo) if isinstance(tempo, np.floating) else float(tempo[0])
    beat_times = librosa.frames_to_time(beat_frames, sr=sr)
    print(f"\nBPM: {tempo:.1f}")
    print(f"节拍数: {len(beat_times)}")

    # 2. 计算每个节拍的时间间隔
    beat_intervals = np.diff(beat_times)
    avg_interval = np.mean(beat_intervals)
    print(f"平均节拍间隔: {avg_interval:.3f} 秒")

    # 3. 检测能量变化（用于判断歌词段落）
    # 计算RMS能量
    rms = librosa.feature.rms(y=y)[0]
    rms_times = librosa.frames_to_time(np.arange(len(rms)), sr=sr)

    # 4. 检测起始点（onset）- 可能对应歌词开始
    onset_frames = librosa.onset.onset_detect(y=y, sr=sr)
    onset_times = librosa.frames_to_time(onset_frames, sr=sr)
    print(f"检测到 {len(onset_times)} 个起始点")

    # 5. 输出前30个节拍时间（用于手动对齐歌词）
    print("\n前30个节拍时间点:")
    for i, t in enumerate(beat_times[:30]):
        print(f"  拍 {i+1}: {t:.3f}s")

    # 保存分析结果
    result = {
        "duration": float(duration),
        "bpm": tempo,
        "avg_beat_interval": float(avg_interval),
        "beat_times": beat_times.tolist()[:100],  # 前100个节拍
        "onset_times": onset_times.tolist()[:50],  # 前50个起始点
    }

    with open("audio_analysis.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("\n分析结果已保存到 audio_analysis.json")

    return result

if __name__ == "__main__":
    audio_path = "D:/pythonapp/open/动画视频/出山.mp3"
    analyze_audio(audio_path)
