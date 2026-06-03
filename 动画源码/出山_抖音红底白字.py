"""
《出山》抖音红底白字歌词动画
演唱：花粥 / 王胜娚
风格：红底白字 + 卡拉OK逐字高亮 + 节拍卡点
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

# ========== 歌词数据 ==========
# 格式: (歌词文本, 开始时间秒, 每字显示时间)
# 根据音频分析结果（BPM 103.4）和实际歌曲节奏调整
LYRICS_DATA = [
    # 前奏 (0-3秒)
    ("在山间", 3.2, 0.35),
    ("山间云雾绕", 5.0, 0.3),
    ("我站在", 8.5, 0.35),
    ("山顶望远眺", 10.2, 0.3),

    # 第一段
    ("山那边", 13.8, 0.35),
    ("有人在喊叫", 15.5, 0.3),
    ("喊着喊着", 19.0, 0.35),
    ("突然就笑了", 20.8, 0.3),

    # 第二段
    ("出山的时候", 25.0, 0.28),
    ("我什么都没有带", 27.2, 0.25),
    ("只带了", 30.5, 0.35),
    ("一壶酒", 32.2, 0.4),
    ("和一把琴", 34.5, 0.35),

    # 第三段
    ("出了山才发现", 38.0, 0.28),
    ("外面的世界", 40.5, 0.3),
    ("好奇怪", 42.8, 0.4),

    # 间奏后
    ("我走在山路上", 52.0, 0.28),
    ("鸟儿在歌唱", 54.2, 0.3),
    ("溪水在身旁", 56.8, 0.3),
    ("心情多舒畅", 59.2, 0.3),

    # 第四段
    ("走着走着", 62.5, 0.35),
    ("就来到了", 64.5, 0.35),
    ("繁华的街", 66.5, 0.4),
    ("街上的人都在忙", 69.5, 0.25),
    ("忙着忙着", 72.0, 0.35),
    ("就忘了笑", 74.0, 0.4),

    # 尾声
    ("出山的时候", 78.0, 0.28),
    ("我什么都没有带", 80.2, 0.25),
    ("只带了", 83.5, 0.35),
    ("一壶酒", 85.2, 0.4),
    ("和一把琴", 87.5, 0.35),
    ("出了山才发现", 91.0, 0.28),
    ("外面的世界", 93.5, 0.3),
    ("好奇怪", 95.8, 0.4),
]
# =============================


class ChushanDouyin(Scene):
    """《出山》抖音红底白字MV"""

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
        for idx, (text_str, start_time, char_time) in enumerate(LYRICS_DATA):
            # 等待到指定时间
            if idx == 0:
                self.wait(start_time)
            else:
                prev_time = LYRICS_DATA[idx-1][1]
                wait_duration = start_time - prev_time
                if wait_duration > 0:
                    self.wait(wait_duration)

            # 播放歌词动画
            self._play_lyric_line(text_str, char_time)

            # 句间转场
            if idx < len(LYRICS_DATA) - 1:
                # 淡出当前歌词
                mobs_to_fade = [m for m in self.mobjects if m != background]
                if mobs_to_fade:
                    self.play(
                        *[FadeOut(m, shift=UP * 0.3) for m in mobs_to_fade],
                        run_time=0.3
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
        self.play(Write(full_text), run_time=0.3)
        self.wait(0.1)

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
            run_time=0.2
        )
        self.wait(0.3)


class ChushanDouyin_Loop(Scene):
    """《出山》抖音红底白字MV - 循环播放版本（不含音乐，用于测试）"""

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

        # 显示歌词（测试用，加速播放）
        for idx, (text_str, start_time, char_time) in enumerate(LYRICS_DATA):
            # 测试时缩短等待时间
            if idx > 0:
                prev_time = LYRICS_DATA[idx-1][1]
                wait_duration = (start_time - prev_time) * 0.3  # 加速3倍
                if wait_duration > 0:
                    self.wait(wait_duration)

            # 播放歌词动画（加速）
            self._play_lyric_line(text_str, char_time * 0.5)

            # 句间转场
            if idx < len(LYRICS_DATA) - 1:
                mobs_to_fade = [m for m in self.mobjects if m != background]
                if mobs_to_fade:
                    self.play(
                        *[FadeOut(m, shift=UP * 0.3) for m in mobs_to_fade],
                        run_time=0.2
                    )

        self.wait(2)

    def _play_lyric_line(self, text_str: str, char_time: float = 0.2):
        """播放一行歌词"""
        full_text = Text(
            text_str,
            font=FONT_CN,
            font_size=FONT_SIZE,
            color=TEXT_COLOR,
            weight=BOLD
        )
        full_text.move_to(ORIGIN)

        self.play(Write(full_text), run_time=0.2)
        self.wait(0.05)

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

        # 句末弹跳
        self.play(
            full_text.animate.scale(1.15),
            *[gc.animate.scale(1.15) for gc in gold_chars],
            rate_func=there_and_back,
            run_time=0.15
        )
        self.wait(0.15)


# ========== 快速测试 ==========
class QuickTest(Scene):
    """快速测试"""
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
