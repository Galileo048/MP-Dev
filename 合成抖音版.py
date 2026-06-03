"""
合成《出山》抖音红底白字MV
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from moviepy import VideoFileClip, AudioFileClip

def main():
    print("=" * 50)
    print("合成《出山》抖音红底白字MV")
    print("=" * 50)

    video_path = "D:/pythonapp/open/media/videos/出山_抖音红底白字/1920p30/ChushanDouyin_Loop.mp4"
    audio_path = "D:/pythonapp/open/动画视频/出山.mp3"
    output_path = "D:/pythonapp/open/动画视频/出山_抖音红底白字_MV.mp4"

    print(f"\n加载视频: {video_path}")
    video = VideoFileClip(video_path)
    print(f"  视频时长: {video.duration:.2f} 秒")

    print(f"\n加载音频: {audio_path}")
    audio = AudioFileClip(audio_path)
    print(f"  音频时长: {audio.duration:.2f} 秒")

    # 截断音频到视频长度
    if audio.duration > video.duration:
        audio = audio.subclipped(0, video.duration)
        print(f"  音频截断到 {video.duration:.2f} 秒")

    # 合成
    print("\n合成中...")
    final = video.with_audio(audio)

    print(f"导出到: {output_path}")
    final.write_videofile(
        output_path,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        fps=30
    )

    video.close()
    audio.close()
    final.close()

    print("\n" + "=" * 50)
    print("合成完成!")
    print("=" * 50)

if __name__ == "__main__":
    main()
