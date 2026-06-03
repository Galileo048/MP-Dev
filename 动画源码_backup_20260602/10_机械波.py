from manim import *
import numpy as np

class MechanicalWave(Scene):
    """机械波 - 横波与纵波"""

    def construct(self):
        # ========== 第一部分：标题 ==========
        title = Text("机械波", font_size=52, color=BLUE)
        subtitle = Text("Mechanical Waves", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ========== 第二部分：波的形成 ==========
        t1 = Text("波的形成", font_size=40, color=BLUE)
        t1.to_edge(UP)
        self.play(Write(t1), run_time=0.8)

        # 波源（左侧的振动手柄）
        source = Circle(radius=0.2, color=YELLOW, fill_opacity=1)
        source.move_to(LEFT * 5)

        # 弹簧/绳子上的质点
        n_dots = 20
        dots = VGroup()
        for i in range(n_dots):
            dot = Dot(
                np.array([-4.5 + i * 0.45, 0, 0]),
                radius=0.06,
                color=BLUE,
            )
            dots.add(dot)

        self.play(Create(source), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.1), run_time=1.5)

        # 波动动画
        t = 0
        dt = 0.03
        omega = 3
        k = 2
        amplitude = 0.8

        # 标注
        wave_label = Text("横波：质点振动方向 ⊥ 波传播方向", font_size=20, color=WHITE)
        wave_label.to_edge(DOWN)

        self.play(Write(wave_label))

        # 运动几圈
        for _ in range(60):
            t += dt
            new_dots = VGroup()
            for i in range(n_dots):
                x = -4.5 + i * 0.45
                # 波动方程：y = A sin(ωt - kx)
                y = amplitude * np.sin(omega * t - k * i * 0.5)
                # 越远的质点，振幅越小（阻尼效果）
                decay = np.exp(-0.05 * i)
                y *= decay
                new_dot = Dot(
                    np.array([x, y, 0]),
                    radius=0.06,
                    color=BLUE,
                )
                new_dots.add(new_dot)

            self.play(
                Transform(dots, new_dots),
                run_time=dt * 2,
                rate_func=linear,
            )

        self.wait(1)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第三部分：波的参数 ==========
        t2 = Text("波的基本参数", font_size=40, color=BLUE)
        t2.to_edge(UP)
        self.play(Write(t2), run_time=0.8)

        # 正弦波
        axes = Axes(
            x_range=[0, 4 * PI + 0.5, PI],
            y_range=[-1.5, 1.5, 0.5],
            x_length=10,
            y_length=5,
            axis_config={
                "include_numbers": False,
                "font_size": 18,
                "include_tip": True,
            },
        ).shift(DOWN * 0.3)

        # x轴标签
        pi_labels = VGroup()
        for val, text in [(1, "\\pi"), (2, "2\\pi"), (3, "3\\pi"), (4, "4\\pi")]:
            label = MathTex(text, font_size=16)
            label.next_to(axes.c2p(val * PI, 0), DOWN, buff=0.15)
            pi_labels.add(label)

        zero_label = MathTex("0", font_size=16)
        zero_label.next_to(axes.c2p(0, 0), DOWN + LEFT, buff=0.1)
        pi_labels.add(zero_label)

        x_label = axes.get_x_axis_label("x", direction=RIGHT)
        y_label = axes.get_y_axis_label("y", direction=UP)

        self.play(Create(axes), Write(pi_labels), Write(x_label), Write(y_label), run_time=1)

        # 波形曲线
        wave_graph = axes.plot(
            lambda x: np.sin(x),
            x_range=[0, 4 * PI, 0.01],
            color=BLUE,
        )

        self.play(Create(wave_graph), run_time=2)

        # 标注波长
        wavelength_arrow = Arrow(
            axes.c2p(0, -1.3),
            axes.c2p(2 * PI, -1.3),
            color=YELLOW,
            buff=0,
        )
        wavelength_label = MathTex("\\lambda", font_size=24, color=YELLOW)
        wavelength_label.next_to(wavelength_arrow, DOWN, buff=0.1)

        self.play(GrowArrow(wavelength_arrow), Write(wavelength_label), run_time=0.8)

        # 标注振幅
        amp_arrow = Arrow(
            axes.c2p(PI / 2, 0),
            axes.c2p(PI / 2, 1),
            color=RED,
            buff=0,
        )
        amp_label = MathTex("A", font_size=24, color=RED)
        amp_label.next_to(amp_arrow, RIGHT, buff=0.1)

        self.play(GrowArrow(amp_arrow), Write(amp_label), run_time=0.8)

        # 标注平衡位置
        eq_line = DashedLine(
            axes.c2p(0, 0),
            axes.c2p(4 * PI, 0),
            color=GRAY,
            dash_length=0.1,
            stroke_width=1,
        )
        eq_label = Text("平衡位置", font_size=16, color=GRAY)
        eq_label.next_to(axes.c2p(4 * PI, 0), RIGHT, buff=0.1)

        self.play(Create(eq_line), Write(eq_label), run_time=0.5)

        # 公式
        formula = MathTex(
            "y = A \\sin(\\omega t - kx + \\varphi)",
            font_size=28,
            color=YELLOW,
        )
        formula.move_to(RIGHT * 3.5 + UP * 1.5)

        self.play(Write(formula), run_time=0.8)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第四部分：波速公式 ==========
        t3 = Text("波速公式", font_size=40, color=BLUE)
        t3.to_edge(UP)
        self.play(Write(t3), run_time=0.8)

        # 三个公式
        formulas = VGroup(
            MathTex("v = \\frac{\\lambda}{T}", font_size=40, color=YELLOW),
            MathTex("v = \\lambda f", font_size=40, color=YELLOW),
            MathTex("v = \\frac{\\omega}{k}", font_size=40, color=YELLOW),
        ).arrange(DOWN, buff=0.5)
        formulas.move_to(UP * 0.5)

        for f in formulas:
            self.play(Write(f), run_time=0.8)

        # 关系图
        relations = VGroup(
            VGroup(
                MathTex("T", font_size=24, color=GREEN),
                Text(" = 周期", font_size=20, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("f", font_size=24, color=GREEN),
                Text(" = 频率 = 1/T", font_size=20, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("\\lambda", font_size=24, color=GREEN),
                Text(" = 波长", font_size=20, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("v", font_size=24, color=GREEN),
                Text(" = 波速（由介质决定）", font_size=20, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        relations.move_to(DOWN * 2.5)

        for r in relations:
            self.play(Write(r), run_time=0.5)

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第五部分：横波与纵波对比 ==========
        t4 = Text("横波与纵波", font_size=40, color=BLUE)
        t4.to_edge(UP)
        self.play(Write(t4), run_time=0.8)

        # 横波
        trans_title = Text("横波", font_size=28, color=GREEN)
        trans_title.move_to(LEFT * 3.5 + UP * 1.5)

        trans_desc = Text("振动方向 ⊥ 传播方向", font_size=18, color=GRAY)
        trans_desc.move_to(LEFT * 3.5 + UP * 1)

        # 横波点
        trans_dots = VGroup()
        for i in range(15):
            x = -5 + i * 0.5
            y = 0.6 * np.sin(i * 0.8)
            dot = Dot(np.array([x, y - 0.5, 0]), radius=0.06, color=GREEN)
            trans_dots.add(dot)

        # 横波箭头（表示振动方向）
        trans_arrows = VGroup()
        for i in [2, 5, 8, 11]:
            x = -5 + i * 0.5
            y = 0.6 * np.sin(i * 0.8)
            arrow = Arrow(
                np.array([x, y - 0.5, 0]),
                np.array([x, y - 0.5 + 0.3 * np.sign(np.sin(i * 0.8)), 0]),
                color=GREEN,
                buff=0,
                stroke_width=1.5,
            )
            trans_arrows.add(arrow)

        self.play(
            Write(trans_title),
            Write(trans_desc),
            run_time=0.8,
        )
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.5) for d in trans_dots], lag_ratio=0.05),
            run_time=1,
        )
        self.play(LaggedStart(*[GrowArrow(a) for a in trans_arrows], lag_ratio=0.1), run_time=0.8)

        # 纵波
        long_title = Text("纵波", font_size=28, color=RED)
        long_title.move_to(RIGHT * 3.5 + UP * 1.5)

        long_desc = Text("振动方向 ∥ 传播方向", font_size=18, color=GRAY)
        long_desc.move_to(RIGHT * 3.5 + UP * 1)

        # 纵波点（疏密分布）
        long_dots = VGroup()
        for i in range(20):
            # 用正弦控制间距
            base_x = -2 + i * 0.3
            compression = 0.2 * np.sin(i * 0.5)
            x = base_x + compression
            dot = Dot(np.array([x, -0.5, 0]), radius=0.06, color=RED)
            long_dots.add(dot)

        # 纵波箭头
        long_arrows = VGroup()
        for i in [3, 7, 11, 15]:
            base_x = -2 + i * 0.3
            compression = 0.2 * np.sin(i * 0.5)
            x = base_x + compression
            arrow = Arrow(
                np.array([x, -0.5, 0]),
                np.array([x + 0.3 * np.sign(np.sin(i * 0.5)), -0.5, 0]),
                color=RED,
                buff=0,
                stroke_width=1.5,
            )
            long_arrows.add(arrow)

        self.play(
            Write(long_title),
            Write(long_desc),
            run_time=0.8,
        )
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.5) for d in long_dots], lag_ratio=0.05),
            run_time=1,
        )
        self.play(LaggedStart(*[GrowArrow(a) for a in long_arrows], lag_ratio=0.1), run_time=0.8)

        # 举例
        examples = VGroup(
            VGroup(
                Text("横波：", font_size=20, color=GREEN),
                Text("绳波、电磁波、地震S波", font_size=18, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Text("纵波：", font_size=20, color=RED),
                Text("声波、弹簧波、地震P波", font_size=18, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, buff=0.2)
        examples.move_to(DOWN * 2.5)

        for ex in examples:
            self.play(Write(ex), run_time=0.5)

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第六部分：波的叠加 ==========
        t5 = Text("波的叠加原理", font_size=40, color=BLUE)
        t5.to_edge(UP)
        self.play(Write(t5), run_time=0.8)

        # 两个波源
        source1 = Dot(LEFT * 5, color=YELLOW, radius=0.1)
        source2 = Dot(RIGHT * 5, color=GREEN, radius=0.1)

        s1_label = Text("波源1", font_size=16, color=YELLOW)
        s1_label.next_to(source1, DOWN, buff=0.1)
        s2_label = Text("波源2", font_size=16, color=GREEN)
        s2_label.next_to(source2, DOWN, buff=0.1)

        self.play(
            Create(source1), Write(s1_label),
            Create(source2), Write(s2_label),
            run_time=0.8,
        )

        # 波1和波2
        wave1 = always_redraw(lambda: FunctionGraph(
            lambda x: 0.5 * np.sin(3 * x + 3 * self.time),
            x_range=[-5, 5, 0.01],
            color=YELLOW,
            stroke_width=2,
        ))

        wave2 = always_redraw(lambda: FunctionGraph(
            lambda x: 0.5 * np.sin(3 * x - 3 * self.time + PI),
            x_range=[-5, 5, 0.01],
            color=GREEN,
            stroke_width=2,
        ))

        # 合成波
        combined = always_redraw(lambda: FunctionGraph(
            lambda x: 0.5 * np.sin(3 * x + 3 * self.time) + 0.5 * np.sin(3 * x - 3 * self.time + PI),
            x_range=[-5, 5, 0.01],
            color=RED,
            stroke_width=3,
        ))

        # 图例
        legend = VGroup(
            VGroup(
                Line(LEFT * 0.3, RIGHT * 0.3, color=YELLOW, stroke_width=2),
                Text("波1", font_size=16, color=YELLOW),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Line(LEFT * 0.3, RIGHT * 0.3, color=GREEN, stroke_width=2),
                Text("波2", font_size=16, color=GREEN),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Line(LEFT * 0.3, RIGHT * 0.3, color=RED, stroke_width=3),
                Text("合成波", font_size=16, color=RED),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(RIGHT, buff=0.5)
        legend.move_to(DOWN * 2.5)

        self.add(wave1, wave2, combined)
        self.play(Write(legend), run_time=0.5)
        self.wait(5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第七部分：总结 ==========
        summary = VGroup(
            Text("机械波总结", font_size=42, color=BLUE),
            MathTex("v = \\lambda f", font_size=36, color=YELLOW),
            VGroup(
                Text("• 波是振动在介质中的传播", font_size=22, color=WHITE),
                Text("• 横波：振动 ⊥ 传播（绳波）", font_size=22, color=WHITE),
                Text("• 纵波：振动 ∥ 传播（声波）", font_size=22, color=WHITE),
                Text("• 波的叠加：相遇区域位移相加", font_size=22, color=WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(DOWN, buff=0.35)
        summary.move_to(ORIGIN)

        for mob in summary:
            self.play(Write(mob), run_time=0.8)

        self.wait(3)
        self.play(FadeOut(summary))
