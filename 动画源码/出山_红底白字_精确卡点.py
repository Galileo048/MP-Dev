"""
《出山》红底白字歌词动画 - 精确卡点版
演唱：花粥 / 王胜娚
使用音频分析结果精确对齐歌词
"""
from manim import *
import numpy as np

# ========== 竖屏配置 ==========
config.pixel_height = 1920
config.pixel_width = 1080
config.frame_height = 16
config.frame_width = 9
config.frame_rate = 30

# ========== 颜色配置 ==========
BG_COLOR = "#E60012"           # 抖音红
TEXT_COLOR = WHITE              # 歌词白色
HIGHLIGHT_COLOR = "#FFD700"    # 卡拉OK金色

# ========== 字体配置 ==========
FONT_CN = "Microsoft YaHei"    # 微软雅黑（Windows）
FONT_SIZE = 72                 # 字号

# ========== 精确歌词时间轴 ==========
# 根据音频分析结果（BPM 103.4）和实际歌曲节奏精确调整
# 格式: (歌词文本, 开始时间秒, 结束时间秒)
# 时间点基于音频分析的起始点和静音段落

LYRICS_DATA = [
    # 前奏 0-3秒
    ("在山间", 3.2, 5.0),
    ("山间云雾绕", 5.0, 7.0),
    ("我站在", 8.5, 10.2),
    ("山顶望远眺", 10.2, 12.0),

    # 第一段
    ("山那边", 13.7, 15.5),
    ("有人在喊叫", 15.5, 18.6),
    ("喊着喊着", 18.6, 20.2),
    ("突然就笑了", 20.2, 23.5),

    # 第二段
    ("出山的时候", 25.1, 26.8),
    ("我什么都没有带", 26.8, 30.3),
    ("只带了", 30.3, 32.0),
    ("一壶酒", 32.0, 33.5),
    ("和一把琴", 33.5, 37.0),

    # 第三段
    ("出了山才发现", 37.0, 38.8),
    ("外面的世界", 38.8, 40.4),
    ("好奇怪", 40.4, 43.7),

    # 间奏后
    ("我走在山路上", 52.0, 54.2),
    ("鸟儿在歌唱", 54.2, 56.8),
    ("溪水在身旁", 56.8, 59.2),
    ("心情多舒畅", 59.2, 62.5),

    # 第四段
    ("走着走着", 62.5, 64.5),
    ("就来到了", 64.5, 66.5),
    ("繁华的街", 66.5, 69.5),
    ("街上的人都在忙", 69.5, 72.0),
    ("忙着忙着", 72.0, 74.0),
    ("就忘了笑", 74.0, 78.0),

    # 尾声
    ("出山的时候", 78.0, 80.2),
    ("我什么都没有带", 80.2, 83.5),
    ("只带了", 83.5, 85.2),
    ("一壶酒", 85.2, 87.5),
    ("和一把琴", 87.5, 91.0),
    ("出了山才发现", 91.0, 93.5),
    ("外面的世界", 93.5, 95.8),
    ("好奇怪", 95.8, 100.0),
]
# =============================


class ChushanPrecise(Scene):
    """《出山》红底白字精确卡点MV"""

    def construct(self):
        # 红色背景
        background = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=BG_COLOR,
            fill_opacity=1.0,
            stroke_width=0
        )
        self.add(background)

        # 开始播放音乐
        self.add_sound("动画视频/出山.mp3")

        # 显示歌词
        for idx, (text_str, start_time, end_time) in enumerate(LYRICS_DATA):
            # 等待到指定时间
            if idx == 0:
                self.wait(start_time)
            else:
                prev_end = LYRICS_DATA[idx-1][2]
                wait_duration = start_time - prev_end
                if wait_duration > 0:
                    self.wait(wait_duration)

            # 计算每个字的时间
            duration = end_time - start_time
            char_time = duration / len(text_str)

            # 播放歌词动画
            self._play_lyric_line(text_str, char_time)

            # 淡出
            mobs_to_fade = [m for m in self.mobjects if m != background]
            if mobs_to_fade:
                self.play(
                    *[FadeOut(m) for m in mobs_to_fade],
                    run_time=0.2
                )

        # 结尾
        self.wait(3)

    def _play_lyric_line(self, text_str: str, char_time: float = 0.2):
        """播放一行歌词的卡拉OK动画"""
        # 创建白色文字
        full_text = Text(
            text_str,
            font=FONT_CN,
            font_size=FONT_SIZE,
            color=TEXT_COLOR,
            weight=BOLD
        )
        full_text.move_to(ORIGIN)

        # 淡入显示
        self.play(Write(full_text), run_time=0.2)
        self.wait(0.05)

        # 逐字卡拉OK高亮（金色）
        gold_chars = []
        for i in range(len(text_str)):
            gold = Text(
                text_str[i],
                font=FONT_CN,
                font_size=FONT_SIZE,
                color=HIGHLIGHT_COLOR,
                weight=BOLD
            )
            gold.move_to(full_text[i])

            self.play(FadeIn(gold, scale=1.1), run_time=char_time)
            gold_chars.append(gold)

        # 句末卡点弹跳
        self.play(
            full_text.animate.scale(1.15),
            *[gc.animate.scale(1.15) for gc in gold_chars],
            rate_func=there_and_back,
            run_time=0.15
        )
        self.wait(0.1)


# ========== 快速测试（3倍速，不含音乐）==========
class ChushanPrecise_Test(Scene):
    """快速测试版（3倍速）"""

    def construct(self):
        background = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=BG_COLOR,
            fill_opacity=1.0,
            stroke_width=0
        )
        self.add(background)

        for idx, (text_str, start_time, end_time) in enumerate(LYRICS_DATA):
            if idx > 0:
                prev_end = LYRICS_DATA[idx-1][2]
                wait_duration = (start_time - prev_end) * 0.3  # 3倍速
                if wait_duration > 0:
                    self.wait(wait_duration)

            duration = (end_time - start_time) * 0.3
            char_time = duration / len(text_str)

            self._play_lyric_line(text_str, char_time)

            mobs_to_fade = [m for m in self.mobjects if m != background]
            if mobs_to_fade:
                self.play(
                    *[FadeOut(m) for m in mobs_to_fade],
                    run_time=0.15
                )

        self.wait(1)

    def _play_lyric_line(self, text_str: str, char_time: float = 0.1):
        full_text = Text(
            text_str,
            font=FONT_CN,
            font_size=FONT_SIZE,
            color=TEXT_COLOR,
            weight=BOLD
        )
        full_text.move_to(ORIGIN)

        self.play(Write(full_text), run_time=0.15)
        self.wait(0.03)

        gold_chars = []
        for i in range(len(text_str)):
            gold = Text(
                text_str[i],
                font=FONT_CN,
                font_size=FONT_SIZE,
                color=HIGHLIGHT_COLOR,
                weight=BOLD
            )
            gold.move_to(full_text[i])
            self.play(FadeIn(gold, scale=1.1), run_time=char_time)
            gold_chars.append(gold)

        self.play(
            full_text.animate.scale(1.15),
            *[gc.animate.scale(1.15) for gc in gold_chars],
            rate_func=there_and_back,
            run_time=0.1
        )
        self.wait(0.08)


# ========== 快速测试 ==========
class QuickTest(Scene):
    def construct(self):
        bg = Rectangle(
            width=config.frame_width,
            height=config.frame_height,
            fill_color=BG_COLOR,
            fill_opacity=1.0,
            stroke_width=0
        )
        self.add(bg)

        text = Text(
            "出山 · 测试",
            font=FONT_CN,
            font_size=48,
            color=TEXT_COLOR,
            weight=BOLD
        )
        self.add(text)
        self.wait(2)
