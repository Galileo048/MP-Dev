"""
精确分析《出山》音频，检测人声时间点
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import librosa
import numpy as np

def analyze_vocals(audio_path):
    """分析音频中的人声"""
    print(f"加载音频: {audio_path}")

    # 加载音频
    y, sr = librosa.load(audio_path)
    duration = librosa.get_duration(y=y, sr=sr)
    print(f"音频时长: {duration:.2f} 秒")

    # 1. 检测谱质心变化（人声频率特征）
    spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]

    # 2. 检测过零率（人声通常有较高的过零率）
    zero_crossing_rate = librosa.feature.zero_crossing_rate(y)[0]

    # 3. 检测能量包络
    rms = librosa.feature.rms(y=y)[0]
    rms_times = librosa.frames_to_time(np.arange(len(rms)), sr=sr)

    # 4. 检测起始点（onset）- 专门针对人声
    onset_frames = librosa.onset.onset_detect(
        y=y,
        sr=sr,
        hop_length=512,
        backtrack=True
    )
    onset_times = librosa.frames_to_time(onset_frames, sr=sr)

    # 5. 检测静音段落（帮助分隔歌词）
    # 计算短时能量
    frame_length = 2048
    hop_length = 512
    frames = librosa.util.frame(y, frame_length=frame_length, hop_length=hop_length)
    energy = np.sum(frames**2, axis=0) / frame_length

    # 找出能量低于阈值的静音段
    threshold = np.mean(energy) * 0.3
    silence_mask = energy < threshold

    # 找出静音段的起始和结束时间
    silence_segments = []
    in_silence = False
    start = 0

    for i, is_silent in enumerate(silence_mask):
        if is_silent and not in_silence:
            in_silence = True
            start = i
        elif not is_silent and in_silence:
            in_silence = False
            if i - start > 5:  # 至少5帧的静音
                silence_segments.append((
                    librosa.frames_to_time(start, sr=sr),
                    librosa.frames_to_time(i, sr=sr)
                ))

    print(f"\n分析结果:")
    print(f"检测到 {len(onset_times)} 个起始点")
    print(f"检测到 {len(silence_segments)} 个静音段")

    # 输出可能的歌词开始时间（起始点，过滤掉太密集的）
    min_gap = 1.5  # 最小间隔1.5秒
    filtered_onsets = [onset_times[0]]
    for t in onset_times[1:]:
        if t - filtered_onsets[-1] > min_gap:
            filtered_onsets.append(t)

    print(f"\n过滤后的起始点（间隔>1.5秒）:")
    for i, t in enumerate(filtered_onsets[:30]):
        print(f"  {i+1:2d}. {t:.3f}s")

    # 输出静音段（可能的歌词间隔）
    print(f"\n静音段（可能的歌词间隔）:")
    for i, (start, end) in enumerate(silence_segments[:20]):
        print(f"  {i+1:2d}. {start:.3f}s - {end:.3f}s (持续 {end-start:.3f}s)")

    return filtered_onsets, silence_segments

if __name__ == "__main__":
    audio_path = "D:/pythonapp/open/动画视频/出山.mp3"
    onsets, silences = analyze_vocals(audio_path)
