from manim import *
import numpy as np

class ElectromagneticInduction(Scene):
    """电磁感应 - 法拉第定律与楞次定律"""

    def construct(self):
        # ========== 第一部分：标题 ==========
        title = Text("电磁感应", font_size=52, color=BLUE)
        subtitle = Text("Electromagnetic Induction", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ========== 第二部分：核心发现 ==========
        t1 = Text("法拉第的发现", font_size=40, color=BLUE)
        t1.to_edge(UP)
        self.play(Write(t1), run_time=0.8)

        discovery = VGroup(
            Text("变化的磁场 → 产生电流", font_size=28, color=WHITE),
            Text("这就是电磁感应！", font_size=28, color=YELLOW),
        ).arrange(DOWN, buff=0.3)
        discovery.move_to(UP * 0.5)

        for line in discovery:
            self.play(Write(line), run_time=0.8)

        self.wait(1)

        # 磁铁插入线圈动画
        # 线圈（螺线管）
        coil_points = []
        for i in range(8):
            y = -0.8 + i * 0.2
            coil_points.append(np.array([-1.5, y, 0]))
            coil_points.append(np.array([1.5, y, 0]))

        coil = VMobject(color=BLUE, stroke_width=3)
        coil.set_points_as_corners(coil_points)

        # 磁铁
        magnet_n = Rectangle(width=0.6, height=1.2, color=RED, fill_opacity=1)
        magnet_n.shift(UP * 3)
        n_label = Text("N", font_size=20, color=WHITE).move_to(magnet_n)

        magnet_s = Rectangle(width=0.6, height=1.2, color=BLUE_B, fill_opacity=1)
        magnet_s.next_to(magnet_n, UP, buff=0)
        s_label = Text("S", font_size=20, color=WHITE).move_to(magnet_s)

        magnet = VGroup(magnet_n, n_label, magnet_s, s_label)

        # 电流表
        meter = Circle(radius=0.5, color=GREEN, stroke_width=2)
        meter.move_to(RIGHT * 3)
        meter_label = Text("G", font_size=20, color=GREEN).move_to(meter)
        meter_group = VGroup(meter, meter_label)

        # 连接线
        wire_left = Line(coil.get_start(), meter.get_left(), color=GRAY, stroke_width=2)
        wire_right = Line(coil.get_end(), meter.get_right(), color=GRAY, stroke_width=2)

        self.play(
            Create(coil),
            Create(magnet),
            Create(meter_group),
            Create(wire_left),
            Create(wire_right),
            run_time=1,
        )
        self.wait(0.5)

        # 磁铁插入 → 指针偏转
        self.play(
            magnet.animate.shift(DOWN * 2),
            run_time=1.5,
        )

        # 指针偏转效果
        needle = Arrow(meter.get_center(), meter.get_center() + RIGHT * 0.3, color=RED, buff=0, stroke_width=2)
        self.play(Rotate(needle, angle=-PI/3, about_point=meter.get_center()), run_time=0.5)

        # 感应电流方向箭头
        current_arrow = CurvedArrow(
            coil.get_bottom() + DOWN * 0.3,
            coil.get_top() + UP * 0.3,
            color=YELLOW,
            angle=-PI/2,
        )
        current_label = Text("感应电流", font_size=18, color=YELLOW)
        current_label.next_to(current_arrow, LEFT, buff=0.1)

        self.play(
            Create(current_arrow),
            Write(current_label),
            run_time=0.8,
        )
        self.wait(1.5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第三部分：法拉第定律 ==========
        t2 = Text("法拉第电磁感应定律", font_size=40, color=BLUE)
        t2.to_edge(UP)
        self.play(Write(t2), run_time=0.8)

        # 核心公式
        faraday = MathTex(
            "\\varepsilon = -\\frac{\\Delta \\Phi}{\\Delta t}",
            font_size=48,
            color=YELLOW,
        )
        faraday.move_to(UP * 0.5)

        faraday_box = SurroundingRectangle(faraday, color=YELLOW, buff=0.3)

        self.play(Write(faraday), run_time=1.5)
        self.play(Create(faraday_box), run_time=0.5)
        self.wait(1)

        # 物理量解释
        explanations = VGroup(
            VGroup(
                MathTex("\\varepsilon", font_size=28, color=RED),
                Text(" — 感应电动势 (V)", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("\\Phi", font_size=28, color=GREEN),
                Text(" — 磁通量  Φ = B·S·cosθ", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Text("负号表示", font_size=22, color=WHITE),
                MathTex("\\varepsilon", font_size=22, color=RED),
                Text("的方向遵循楞次定律", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        explanations.move_to(DOWN * 2)

        for exp in explanations:
            self.play(Write(exp), run_time=0.6)

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第四部分：楞次定律 ==========
        t3 = Text("楞次定律", font_size=40, color=BLUE)
        t3.to_edge(UP)
        self.play(Write(t3), run_time=0.8)

        lenz_text = VGroup(
            Text("感应电流的方向", font_size=26, color=WHITE),
            Text("总是使感应电流产生的磁场", font_size=26, color=WHITE),
            Text("阻碍引起感应电流的磁通量变化", font_size=26, color=YELLOW),
        ).arrange(DOWN, buff=0.2)
        lenz_text.move_to(UP * 0.5)

        for line in lenz_text:
            self.play(Write(line), run_time=0.6)

        self.wait(1)

        # 两种情况对比
        # 情况1：磁铁靠近
        case1_title = Text("磁铁靠近", font_size=24, color=GREEN)
        case1_title.move_to(LEFT * 3 + UP * 1.5)

        # 磁铁靠近线圈
        coil1 = Circle(radius=0.8, color=BLUE, stroke_width=2)
        coil1.move_to(LEFT * 3 + DOWN * 0.5)

        magnet1 = Rectangle(width=0.4, height=0.8, color=RED, fill_opacity=1)
        magnet1.move_to(LEFT * 3 + UP * 0.5)

        # 原磁场方向（向下）
        b_orig1 = Arrow(
            LEFT * 3 + DOWN * 0.5 + UP * 0.3,
            LEFT * 3 + DOWN * 0.5 + DOWN * 0.3,
            color=BLUE,
            buff=0,
            stroke_width=2,
        )
        b_orig1_label = MathTex("B_{orig}", font_size=16, color=BLUE)
        b_orig1_label.next_to(b_orig1, LEFT, buff=0.05)

        # 感应磁场方向（向上，阻碍变化）
        b_ind1 = Arrow(
            LEFT * 3 + DOWN * 0.5 + DOWN * 0.3,
            LEFT * 3 + DOWN * 0.5 + UP * 0.3,
            color=RED,
            buff=0,
            stroke_width=2,
        )
        b_ind1_label = MathTex("B_{ind}", font_size=16, color=RED)
        b_ind1_label.next_to(b_ind1, RIGHT, buff=0.05)

        self.play(
            Create(case1_title),
            Create(coil1),
            Create(magnet1),
            GrowArrow(b_orig1),
            Write(b_orig1_label),
            run_time=1,
        )
        self.play(
            GrowArrow(b_ind1),
            Write(b_ind1_label),
            run_time=0.8,
        )

        # 情况2：磁铁远离
        case2_title = Text("磁铁远离", font_size=24, color=GREEN)
        case2_title.move_to(RIGHT * 3 + UP * 1.5)

        coil2 = Circle(radius=0.8, color=BLUE, stroke_width=2)
        coil2.move_to(RIGHT * 3 + DOWN * 0.5)

        magnet2 = Rectangle(width=0.4, height=0.8, color=RED, fill_opacity=1)
        magnet2.move_to(RIGHT * 3 + UP * 1.5)

        # 原磁场方向（向下）
        b_orig2 = Arrow(
            RIGHT * 3 + DOWN * 0.5 + UP * 0.3,
            RIGHT * 3 + DOWN * 0.5 + DOWN * 0.3,
            color=BLUE,
            buff=0,
            stroke_width=2,
        )
        b_orig2_label = MathTex("B_{orig}", font_size=16, color=BLUE)
        b_orig2_label.next_to(b_orig2, LEFT, buff=0.05)

        # 感应磁场方向（向下，阻碍变化）
        b_ind2 = Arrow(
            RIGHT * 3 + DOWN * 0.5 + UP * 0.3,
            RIGHT * 3 + DOWN * 0.5 + DOWN * 0.3,
            color=RED,
            buff=0,
            stroke_width=2,
        )
        b_ind2_label = MathTex("B_{ind}", font_size=16, color=RED)
        b_ind2_label.next_to(b_ind2, RIGHT, buff=0.05)

        self.play(
            Create(case2_title),
            Create(coil2),
            Create(magnet2),
            GrowArrow(b_orig2),
            Write(b_orig2_label),
            run_time=1,
        )
        self.play(
            GrowArrow(b_ind2),
            Write(b_ind2_label),
            run_time=0.8,
        )

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第五部分：磁通量变化 ==========
        t4 = Text("磁通量变化", font_size=40, color=BLUE)
        t4.to_edge(UP)
        self.play(Write(t4), run_time=0.8)

        # 坐标系
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 1.2, 0.2],
            x_length=8,
            y_length=4,
            axis_config={
                "include_numbers": True,
                "font_size": 20,
                "include_tip": True,
            },
        ).shift(DOWN * 0.3)

        t_label = axes.get_x_axis_label("t", direction=RIGHT)
        phi_label = axes.get_y_axis_label("\\Phi", direction=UP)

        self.play(Create(axes), Write(t_label), Write(phi_label), run_time=1)

        # 磁通量变化曲线
        phi_graph = axes.plot(
            lambda t: 0.5 + 0.4 * np.sin(PI * t),
            x_range=[0, 4.8, 0.01],
            color=BLUE,
        )
        phi_label_graph = MathTex("\\Phi = B \\cdot S", font_size=24, color=BLUE)
        phi_label_graph.move_to(axes.c2p(1, 1.1))

        self.play(Create(phi_graph), Write(phi_label_graph), run_time=2)

        # 感应电动势（磁通量的导数）
        emf_graph = axes.plot(
            lambda t: 0.5 + 0.4 * PI * np.cos(PI * t) * 0.3,
            x_range=[0, 4.8, 0.01],
            color=RED,
        )
        emf_label_graph = MathTex("\\varepsilon = -\\frac{d\\Phi}{dt}", font_size=24, color=RED)
        emf_label_graph.move_to(axes.c2p(3, 0.3))

        self.play(Create(emf_graph), Write(emf_label_graph), run_time=2)

        # 标注关键点
        # Φ最大时，ε=0
        dot_max = Dot(axes.c2p(1, 0.9), color=BLUE, radius=0.08)
        dot_zero = Dot(axes.c2p(1, 0.5), color=RED, radius=0.08)

        max_text = Text("Φ最大 → ε = 0", font_size=18, color=WHITE)
        max_text.move_to(axes.c2p(1, 1.3))

        self.play(
            Create(dot_max),
            Create(dot_zero),
            Write(max_text),
            run_time=0.8,
        )

        # 图例
        legend = VGroup(
            VGroup(
                Line(LEFT * 0.3, RIGHT * 0.3, color=BLUE, stroke_width=2),
                MathTex("\\Phi", font_size=20, color=BLUE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                Line(LEFT * 0.3, RIGHT * 0.3, color=RED, stroke_width=2),
                MathTex("\\varepsilon", font_size=20, color=RED),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(RIGHT, buff=0.5)
        legend.move_to(DOWN * 3)

        self.play(Write(legend), run_time=0.5)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第六部分：应用 ==========
        t5 = Text("电磁感应应用", font_size=40, color=BLUE)
        t5.to_edge(UP)
        self.play(Write(t5), run_time=0.8)

        applications = VGroup(
            VGroup(
                Text("• 发电机", font_size=26, color=YELLOW),
                Text("机械能 → 电能", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("• 变压器", font_size=26, color=YELLOW),
                Text("交流电压变换", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("• 电磁炉", font_size=26, color=YELLOW),
                Text("涡流加热金属", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("• 磁悬浮", font_size=26, color=YELLOW),
                Text("感应电流产生排斥力", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        applications.move_to(DOWN * 0.5)

        for app in applications:
            self.play(FadeIn(app, shift=RIGHT * 0.3), run_time=0.5)

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第七部分：总结 ==========
        summary = VGroup(
            Text("电磁感应总结", font_size=42, color=BLUE),
            MathTex("\\varepsilon = -\\frac{\\Delta \\Phi}{\\Delta t}", font_size=40, color=YELLOW),
            VGroup(
                Text("• 变化的磁场产生感应电流", font_size=22, color=WHITE),
                Text("• 感应电动势 = 磁通量变化率", font_size=22, color=WHITE),
                Text("• 负号体现楞次定律（阻碍变化）", font_size=22, color=WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(DOWN, buff=0.4)
        summary.move_to(ORIGIN)

        for mob in summary:
            self.play(Write(mob), run_time=0.8)

        self.wait(3)
        self.play(FadeOut(summary))
