"""
《出山》MV视频+音频合成脚本
使用 moviepy 2.x 版本
"""
import sys
import os

# 设置编码
sys.stdout.reconfigure(encoding='utf-8')

def merge_video_audio(video_path, audio_path, output_path):
    """合并视频和音频"""
    from moviepy import VideoFileClip, AudioFileClip

    print(f"加载视频: {video_path}")
    video = VideoFileClip(video_path)

    print(f"加载音频: {audio_path}")
    audio = AudioFileClip(audio_path)

    # 调整音频长度匹配视频
    if audio.duration > video.duration:
        audio = audio.subclipped(0, video.duration)
        print(f"音频截断到 {video.duration:.1f} 秒")

    # 合成
    print("合成中...")
    final = video.with_audio(audio)

    # 导出
    print(f"导出到: {output_path}")
    final.write_videofile(
        output_path,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        fps=video.fps
    )

    # 清理
    video.close()
    audio.close()
    final.close()

    print(f"合成完成!")
    print(f"输出文件: {output_path}")
    print(f"文件大小: {os.path.getsize(output_path) / 1024 / 1024:.1f} MB")

def main():
    print("=" * 50)
    print("《出山》MV合成脚本")
    print("=" * 50)
    print()

    # 文件路径
    base_dir = "D:/pythonapp/open"
    video_path = f"{base_dir}/media/videos/出山_古风MV/1920p15/ChushanMV_Enhanced.mp4"
    audio_path = f"{base_dir}/动画视频/出山.mp3"
    output_path = f"{base_dir}/动画视频/出山_MV_完整版.mp4"

    # 检查文件是否存在
    if not os.path.exists(video_path):
        print(f"视频文件不存在: {video_path}")
        return

    if not os.path.exists(audio_path):
        print(f"音频文件不存在: {audio_path}")
        return

    print(f"视频: {video_path}")
    print(f"  大小: {os.path.getsize(video_path) / 1024 / 1024:.1f} MB")
    print()
    print(f"音频: {audio_path}")
    print(f"  大小: {os.path.getsize(audio_path) / 1024 / 1024:.1f} MB")
    print()

    # 合成
    merge_video_audio(video_path, audio_path, output_path)

    print()
    print("=" * 50)
    print("完成!")
    print("=" * 50)

if __name__ == "__main__":
    main()
