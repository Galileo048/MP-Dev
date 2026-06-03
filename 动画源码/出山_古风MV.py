"""
《出山》古风MV动画
演唱：花粥 / 王胜娚
风格：水墨山水 + 古风歌词动画
"""
from manim import *
import numpy as np

# ========== 配置区 ==========
# 竖屏 9:16 抖音格式
config.pixel_height = 1920
config.pixel_width = 1080
config.frame_height = 16
config.frame_width = 9

# 古风配色
BG_COLOR = "#1a1a2e"           # 深蓝黑背景（夜空感）
MOUNTAIN_COLOR = "#2d3436"     # 远山深灰
INK_COLOR = "#636e72"          # 水墨灰
TEXT_COLOR = "#f5f6fa"         # 米白文字
HIGHLIGHT_COLOR = "#ffeaa7"    # 淡金高亮
ACCENT_COLOR = "#dfe6e9"       # 浅灰点缀

# 字体（Windows系统）
FONT_CN = "Microsoft YaHei"    # 微软雅黑
FONT_SIZE_TITLE = 48
FONT_SIZE_LYRIC = 42
FONT_SIZE_SMALL = 28

# 歌词时间轴 (开始时间秒, 歌词文本)
# 根据歌曲实际节奏调整
LYRICS = [
    (0.0,  "【前奏】"),
    (3.0,  "在山间"),
    (5.0,  "山间云雾绕"),
    (8.0,  "我站在"),
    (10.0, "山顶望远眺"),
    (13.0, "山那边"),
    (15.0, "有人在喊叫"),
    (18.0, "喊着喊着"),
    (20.0, "突然就笑了"),
    (24.0, "【间奏】"),
    (27.0, "出山的时候"),
    (29.0, "我什么都没有带"),
    (32.0, "只带了"),
    (34.0, "一壶酒"),
    (36.0, "和一把琴"),
    (39.0, "出了山才发现"),
    (42.0, "外面的世界"),
    (44.0, "好奇怪"),
    (48.0, "【间奏】"),
    (51.0, "我走在山路上"),
    (53.5, "鸟儿在歌唱"),
    (56.0, "溪水在身旁"),
    (58.5, "心情多舒畅"),
    (61.0, "走着走着"),
    (63.0, "就来到了"),
    (65.0, "繁华的街"),
    (68.0, "街上的人都在忙"),
    (71.0, "忙着忙着"),
    (73.0, "就忘了笑"),
    (77.0, "【尾奏】"),
    (80.0, "出山的时候"),
    (82.0, "我什么都没有带"),
    (85.0, "只带了"),
    (87.0, "一壶酒"),
    (89.0, "和一把琴"),
    (92.0, "出了山才发现"),
    (95.0, "外面的世界"),
    (97.0, "好奇怪"),
    (100.0, "【完】"),
]
# =============================


class MountainBase(VMobject):
    """水墨山峦基类 - 用正弦波模拟远山轮廓"""

    def __init__(self, width=12, height=3, color=INK_COLOR, opacity=0.6, **kwargs):
        super().__init__(**kwargs)
        self.set_stroke(width=0)
        self.set_fill(color, opacity=opacity)

        # 用点列表创建山峦形状
        points = []
        x_start = -width / 2
        x_end = width / 2
        num_points = 50

        for i in range(num_points + 1):
            x = x_start + (x_end - x_start) * i / num_points
            # 多层正弦波叠加，模拟自然山峦
            y = (
                height * 0.3 * np.sin(x * 0.8 + 1) +
                height * 0.2 * np.sin(x * 1.5 + 2) +
                height * 0.1 * np.sin(x * 2.5)
            )
            points.append([x, y, 0])

        # 添加底部封闭点
        points.append([x_end, -height, 0])
        points.append([x_start, -height, 0])

        self.set_points_as_corners(points)


class InkCloud(VMobject):
    """水墨云雾效果"""

    def __init__(self, width=4, height=0.8, **kwargs):
        super().__init__(**kwargs)
        self.set_stroke(width=0)
        self.set_fill(WHITE, opacity=0.15)

        # 用椭圆模拟云雾
        ellipse = Ellipse(width=width, height=height)
        self.become(ellipse)


class ChushanMV(Scene):
    """《出山》主MV场景"""

    def construct(self):
        # 设置背景色
        self.camera.background_color = BG_COLOR

        # ========== 第一幕：标题 ==========
        self.show_title()

        # ========== 第二幕：歌词动画 ==========
        self.show_lyrics()

        # ========== 第三幕：结尾 ==========
        self.show_ending()

    def show_title(self):
        """显示标题动画"""
        # 标题
        title = Text(
            "出山",
            font=FONT_CN,
            font_size=72,
            color=TEXT_COLOR,
            weight=BOLD,
        ).move_to(ORIGIN + UP * 0.5)

        # 副标题
        subtitle = Text(
            "花粥 / 王胜娚",
            font=FONT_CN,
            font_size=FONT_SIZE_SMALL,
            color=ACCENT_COLOR,
        ).next_to(title, DOWN, buff=0.5)

        # 装饰线
        line = Line(
            LEFT * 2, RIGHT * 2,
            color=HIGHLIGHT_COLOR,
            stroke_width=1.5,
        ).next_to(subtitle, DOWN, buff=0.3)

        # 动画：标题淡入
        self.play(
            FadeIn(title, shift=UP * 0.5),
            FadeIn(subtitle, shift=UP * 0.3),
            run_time=1.5,
        )
        self.play(Create(line), run_time=0.8)
        self.wait(1.5)

        # 标题淡出
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            FadeOut(line),
            run_time=1,
        )

    def show_lyrics(self):
        """显示歌词动画 - 核心部分"""
        prev_text = None
        prev_small = None

        for idx, (start_time, text) in enumerate(LYRICS):
            # 计算等待时间
            if idx == 0:
                wait_time = start_time
            else:
                wait_time = start_time - LYRICS[idx - 1][0]

            if wait_time > 0:
                self.wait(wait_time)

            # 跳过间奏和标题
            if text.startswith("【"):
                self.show_interlude(text)
                prev_text = None
                prev_small = None
                continue

            # 创建当前歌词（居中，大字）
            current = Text(
                text,
                font=FONT_CN,
                font_size=FONT_SIZE_LYRIC,
                color=TEXT_COLOR,
            ).move_to(ORIGIN)

            # 动画：当前行出现
            animations = [FadeIn(current, shift=UP * 0.3)]

            # 如果有上一行，将其上移变小变淡
            if prev_text is not None:
                animations.append(
                    prev_text.animate.shift(UP * 2).set_opacity(0.2).scale(0.7)
                )
                self.remove(prev_text)

            self.play(*animations, run_time=0.5)

            # 更新上一行引用
            prev_text = current
            self.wait(0.1)

        # 最后一行淡出
        if prev_text:
            self.play(FadeOut(prev_text), run_time=1)

    def show_interlude(self, text):
        """显示间奏提示"""
        interlude = Text(
            text,
            font=FONT_CN,
            font_size=FONT_SIZE_SMALL,
            color=ACCENT_COLOR,
        ).set_opacity(0.5).move_to(ORIGIN + DOWN * 3)

        self.play(FadeIn(interlude), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(interlude), run_time=0.5)

    def show_ending(self):
        """显示结尾"""
        # 结尾文字
        end_text = Text(
            "完",
            font=FONT_CN,
            font_size=64,
            color=TEXT_COLOR,
        ).move_to(ORIGIN)

        # 淡入
        self.play(FadeIn(end_text), run_time=1.5)
        self.wait(2)

        # 淡出
        self.play(FadeOut(end_text), run_time=2)


class ChushanMV_Enhanced(Scene):
    """《出山》增强版MV - 带水墨山水装饰"""

    def construct(self):
        self.camera.background_color = BG_COLOR

        # 添加背景装饰元素
        self.add_background_elements()

        # 显示歌词
        self.show_lyrics_with_bg()

    def add_background_elements(self):
        """添加背景装饰元素"""
        # 远山1（最远，最淡）
        mountain1 = MountainBase(width=14, height=4, color="#4a4a5a", opacity=0.3)
        mountain1.shift(DOWN * 2.5)
        self.add(mountain1)

        # 远山2（中等距离）
        mountain2 = MountainBase(width=12, height=3, color="#3d3d4a", opacity=0.4)
        mountain2.shift(DOWN * 3)
        self.add(mountain2)

        # 近山（最深）
        mountain3 = MountainBase(width=10, height=2.5, color="#2d2d3a", opacity=0.5)
        mountain3.shift(DOWN * 3.5)
        self.add(mountain3)

        # 云雾效果
        for i in range(3):
            cloud = InkCloud(width=3 + i, height=0.5)
            cloud.move_to(ORIGIN + LEFT * (3 - i * 3) + UP * (2 + i * 0.5))
            cloud.set_opacity(0.1 + i * 0.05)
            self.add(cloud)

    def show_lyrics_with_bg(self):
        """显示带背景的歌词"""
        prev_text = None

        for idx, (start_time, text) in enumerate(LYRICS):
            # 计算等待时间
            if idx == 0:
                wait_time = start_time
            else:
                wait_time = start_time - LYRICS[idx - 1][0]

            if wait_time > 0:
                self.wait(wait_time)

            # 跳过间奏
            if text.startswith("【"):
                self.wait(1)
                continue

            # 创建歌词
            current = Text(
                text,
                font=FONT_CN,
                font_size=FONT_SIZE_LYRIC,
                color=TEXT_COLOR,
            ).move_to(ORIGIN + UP * 1)  # 略微上移，避开山峦

            # 动画
            animations = [FadeIn(current, shift=UP * 0.3)]

            if prev_text is not None:
                animations.append(
                    FadeOut(prev_text, shift=UP * 0.5)
                )

            self.play(*animations, run_time=0.5)
            prev_text = current
            self.wait(0.1)

        # 最后淡出
        if prev_text:
            self.play(FadeOut(prev_text), run_time=1.5)

        # 结尾
        end = Text(
            "出山",
            font=FONT_CN,
            font_size=72,
            color=HIGHLIGHT_COLOR,
        ).move_to(ORIGIN)

        self.play(FadeIn(end), run_time=1.5)
        self.wait(2)
        self.play(FadeOut(end), run_time=2)


# ========== 测试用 ==========
class QuickTest(Scene):
    """快速测试用"""
    def construct(self):
        self.camera.background_color = "#1a1a2e"

        text = Text(
            "出山 · 测试",
            font="Microsoft YaHei",
            font_size=48,
            color="#f5f6fa",
        ).move_to(ORIGIN)

        self.add(text)
        self.wait(2)
