from manim import *
import numpy as np

class UniversalGravitation(Scene):
    """万有引力定律 - 行星运动与引力公式"""

    def construct(self):
        # ========== 第一部分：标题 ==========
        title = Text("万有引力定律", font_size=52, color=BLUE)
        subtitle = Text("Newton's Law of Universal Gravitation", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ========== 第二部分：历史引入——苹果落地 ==========
        t1 = Text("牛顿的思考", font_size=40, color=BLUE)
        t1.to_edge(UP)
        self.play(Write(t1), run_time=0.8)

        # 地球
        earth = Circle(radius=1.2, color=BLUE, fill_opacity=0.8)
        earth.move_to(DOWN * 1.5)
        earth_label = Text("地球", font_size=24, color=WHITE)
        earth_label.next_to(earth, DOWN, buff=0.2)

        # 苹果
        apple = Dot(color=RED, radius=0.15)
        apple.move_to(UP * 2.5 + RIGHT * 0.5)

        # 苹果下落轨迹（虚线）
        fall_path = DashedLine(
            apple.get_center(),
            earth.get_top() + UP * 0.3,
            color=RED,
            dash_length=0.08,
        )

        # 引力箭头（指向地心）
        force_arrow = Arrow(
            apple.get_center(),
            earth.get_center(),
            color=YELLOW,
            buff=0.3,
            stroke_width=3,
        )
        force_label = MathTex("F = ?", font_size=28, color=YELLOW)
        force_label.next_to(force_arrow, RIGHT, buff=0.2)

        # 文字说明
        question = Text("月球为什么不掉下来？", font_size=28, color=WHITE)
        question.move_to(RIGHT * 3.5 + UP * 1)

        self.play(
            Create(earth),
            Write(earth_label),
            Create(apple),
            run_time=1,
        )
        self.play(Create(fall_path), run_time=0.8)
        self.play(
            GrowArrow(force_arrow),
            Write(force_label),
            run_time=0.8,
        )
        self.play(Write(question), run_time=0.8)
        self.wait(1.5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第三部分：核心公式 ==========
        t2 = Text("万有引力定律", font_size=40, color=BLUE)
        t2.to_edge(UP)
        self.play(Write(t2), run_time=0.8)

        # 核心公式（大字展示）
        formula = MathTex(
            "F = G \\frac{m_1 m_2}{r^2}",
            font_size=48,
            color=YELLOW,
        )
        formula.move_to(UP * 0.5)

        # 公式框
        formula_box = SurroundingRectangle(formula, color=YELLOW, buff=0.3)

        self.play(Write(formula), run_time=1.5)
        self.play(Create(formula_box), run_time=0.5)
        self.wait(1)

        # 各物理量解释
        explanations = VGroup(
            VGroup(
                MathTex("F", font_size=28, color=RED),
                Text(" — 两物体间的引力", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("G", font_size=28, color=GREEN),
                Text(" — 引力常量  6.67×10⁻¹¹ N·m²/kg²", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("m_1, m_2", font_size=28, color=BLUE),
                Text(" — 两物体的质量", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("r", font_size=28, color=PURPLE),
                Text(" — 两物体质心间的距离", font_size=22, color=WHITE),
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

        # ========== 第四部分：行星绕日运动 ==========
        t3 = Text("行星绕日运动", font_size=40, color=BLUE)
        t3.to_edge(UP)
        self.play(Write(t3), run_time=0.8)

        # 太阳（中心）
        sun = Circle(radius=0.5, color=YELLOW, fill_opacity=1)
        sun.move_to(ORIGIN)
        sun_label = Text("太阳", font_size=20, color=YELLOW)
        sun_label.next_to(sun, DOWN, buff=0.15)

        # 行星轨道（圆形轨道）
        orbit1 = Circle(radius=2, color=GRAY, stroke_width=1, stroke_opacity=0.5)
        orbit2 = Circle(radius=3.2, color=GRAY, stroke_width=1, stroke_opacity=0.5)

        # 行星
        planet1 = Circle(radius=0.15, color=BLUE, fill_opacity=1)
        planet1.move_to(RIGHT * 2)

        planet2 = Circle(radius=0.1, color=GREEN, fill_opacity=1)
        planet2.move_to(UP * 3.2)

        planet1_label = Text("地球", font_size=16, color=BLUE)
        planet2_label = Text("火星", font_size=16, color=GREEN)

        self.play(
            Create(sun),
            Write(sun_label),
            Create(orbit1),
            Create(orbit2),
            Create(planet1),
            Create(planet2),
            run_time=1,
        )

        # 引力箭头（始终指向太阳）
        def get_force_arrow(planet, color):
            """创建从行星指向太阳的引力箭头"""
            direction = sun.get_center() - planet.get_center()
            direction_norm = direction / np.linalg.norm(direction)
            start = planet.get_center() + direction_norm * 0.2
            end = sun.get_center() - direction_norm * 0.6
            return Arrow(start, end, color=color, buff=0, stroke_width=2.5)

        force1 = get_force_arrow(planet1, RED)
        force2 = get_force_arrow(planet2, RED)

        self.play(
            GrowArrow(force1),
            GrowArrow(force2),
            run_time=0.8,
        )

        # 力的标签
        f1_label = MathTex("F_1", font_size=20, color=RED)
        f1_label.next_to(force1, LEFT, buff=0.1)
        f2_label = MathTex("F_2", font_size=20, color=RED)
        f2_label.next_to(force2, UP, buff=0.1)

        self.play(Write(f1_label), Write(f2_label), run_time=0.5)
        self.wait(1)

        # 行星绕日运动动画
        # 地球轨道周期快，火星轨道周期慢（开普勒第三定律）
        t = 0
        dt = 0.02
        omega1 = 1.5  # 地球角速度
        omega2 = 0.8  # 火星角速度（更远，更慢）
        r1 = 2
        r2 = 3.2

        # 删除静态标签（动态更新）
        self.play(FadeOut(f1_label), FadeOut(f2_label), FadeOut(planet1_label), FadeOut(planet2_label))

        # 时间显示
        time_display = Text("t = 0.0", font_size=24, color=WHITE)
        time_display.to_edge(DOWN)

        self.play(Write(time_display))

        # 运动3圈（地球一圈的时间）
        total_time = 2 * PI / omega1 * 3
        trail1_points = []
        trail2_points = []

        while t < total_time:
            t += dt

            # 行星位置
            x1 = r1 * np.cos(omega1 * t)
            y1 = r1 * np.sin(omega1 * t)
            x2 = r2 * np.cos(omega2 * t)
            y2 = r2 * np.sin(omega2 * t)

            new_p1 = Circle(radius=0.15, color=BLUE, fill_opacity=1).move_to(np.array([x1, y1, 0]))
            new_p2 = Circle(radius=0.1, color=GREEN, fill_opacity=1).move_to(np.array([x2, y2, 0]))

            # 更新引力箭头
            new_f1 = get_force_arrow(new_p1, RED)
            new_f2 = get_force_arrow(new_p2, RED)

            # 更新时间
            new_time = Text(f"t = {t:.1f}", font_size=24, color=WHITE)
            new_time.to_edge(DOWN)

            # 轨迹点
            trail1 = Dot(np.array([x1, y1, 0]), radius=0.03, color=BLUE, fill_opacity=0.5)
            trail2 = Dot(np.array([x2, y2, 0]), radius=0.03, color=GREEN, fill_opacity=0.5)

            self.play(
                Transform(planet1, new_p1),
                Transform(planet2, new_p2),
                Transform(force1, new_f1),
                Transform(force2, new_f2),
                FadeIn(trail1, scale=0.5),
                FadeIn(trail2, scale=0.5),
                ReplacementTransform(time_display, new_time),
                run_time=dt * 3,
                rate_func=linear,
            )
            time_display = new_time

        self.wait(1)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第五部分：引力与距离的关系 ==========
        t4 = Text("引力与距离的关系", font_size=40, color=BLUE)
        t4.to_edge(UP)
        self.play(Write(t4), run_time=0.8)

        # 坐标系（展示 F ∝ 1/r²）
        axes = Axes(
            x_range=[0.5, 5, 1],
            y_range=[0, 2, 0.5],
            x_length=8,
            y_length=4.5,
            axis_config={
                "include_numbers": True,
                "font_size": 20,
                "include_tip": True,
            },
        ).shift(DOWN * 0.3)

        x_label = axes.get_x_axis_label("r", direction=RIGHT)
        y_label = axes.get_y_axis_label("F", direction=UP)

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1)

        # 1/r² 曲线
        graph = axes.plot(
            lambda r: 1 / (r ** 2),
            x_range=[0.5, 4.8, 0.01],
            color=YELLOW,
        )
        graph_label = MathTex("F \\propto \\frac{1}{r^2}", font_size=28, color=YELLOW)
        graph_label.move_to(axes.c2p(3, 1.5))

        self.play(Create(graph), Write(graph_label), run_time=2)

        # 标注几个点
        points_data = [
            (1, 1, "r_0"),
            (2, 0.25, "2r_0"),
            (3, 1/9, "3r_0"),
        ]

        dots = VGroup()
        labels = VGroup()
        for r_val, f_val, label_text in points_data:
            dot = Dot(axes.c2p(r_val, f_val), color=RED, radius=0.08)
            dots.add(dot)

            # 虚线到坐标轴
            v_line = DashedLine(
                axes.c2p(r_val, 0),
                axes.c2p(r_val, f_val),
                color=RED,
                dash_length=0.08,
                stroke_width=1.5,
            )
            h_line = DashedLine(
                axes.c2p(0, f_val),
                axes.c2p(r_val, f_val),
                color=RED,
                dash_length=0.08,
                stroke_width=1.5,
            )

            label = MathTex(label_text, font_size=18, color=RED)
            label.next_to(axes.c2p(r_val, 0), DOWN, buff=0.15)

            f_label = MathTex("F", font_size=16, color=RED)
            f_label.next_to(axes.c2p(0, f_val), LEFT, buff=0.1)

            self.play(
                Create(dot),
                Create(v_line),
                Create(h_line),
                Write(label),
                run_time=0.5,
            )

        # 关键结论
        conclusion = VGroup(
            Text("距离加倍 → 引力变为", font_size=22, color=WHITE),
            MathTex("\\frac{1}{4}", font_size=28, color=RED),
        ).arrange(RIGHT, buff=0.15)
        conclusion.move_to(DOWN * 3)

        self.play(Write(conclusion), run_time=0.8)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第六部分：开普勒第三定律 ==========
        t5 = Text("开普勒第三定律", font_size=40, color=BLUE)
        t5.to_edge(UP)
        self.play(Write(t5), run_time=0.8)

        # 公式展示
        kepler_formula = MathTex(
            "T^2 \\propto r^3",
            font_size=48,
            color=YELLOW,
        )
        kepler_formula.move_to(UP * 1)

        kepler_box = SurroundingRectangle(kepler_formula, color=YELLOW, buff=0.3)

        self.play(Write(kepler_formula), run_time=1)
        self.play(Create(kepler_box), run_time=0.5)

        # 解释
        kepler_exp = Text("轨道周期的平方 ∝ 轨道半径的立方", font_size=24, color=WHITE)
        kepler_exp.move_to(DOWN * 0.5)

        self.play(Write(kepler_exp), run_time=0.8)
        self.wait(1)

        # 数据表格
        table_title = Text("太阳系行星数据", font_size=24, color=BLUE)
        table_title.move_to(DOWN * 1.5)

        # 创建简单表格（用VGroup手动排列）
        header = VGroup(
            Text("行星", font_size=16, color=BLUE),
            Text("轨道半径", font_size=16, color=BLUE),
            Text("公转周期", font_size=16, color=BLUE),
        ).arrange(RIGHT, buff=1.2)

        rows = VGroup()
        data = [
            ("水星", "0.39", "0.24"),
            ("金星", "0.72", "0.62"),
            ("地球", "1.00", "1.00"),
            ("火星", "1.52", "1.88"),
            ("木星", "5.20", "11.86"),
        ]
        for planet, radius, period in data:
            row = VGroup(
                Text(planet, font_size=14, color=WHITE),
                Text(radius, font_size=14, color=WHITE),
                Text(period, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=1.2)
            rows.add(row)

        rows.arrange(DOWN, buff=0.15)
        table = VGroup(header, rows).arrange(DOWN, buff=0.2)
        table.scale(0.9)
        table.move_to(DOWN * 2.8)

        self.play(Write(table_title), run_time=0.5)
        self.play(Create(table), run_time=1.5)

        # 验证 T²/r³ ≈ 1
        verify = MathTex(
            "\\frac{T^2}{r^3} \\approx 1",
            font_size=22,
            color=GREEN,
        )
        verify_unit = Text("(天文单位/年)", font_size=16, color=GRAY)
        verify_group = VGroup(verify, verify_unit).arrange(RIGHT, buff=0.1)
        verify_group.next_to(table, DOWN, buff=0.2)

        self.play(Write(verify_group), run_time=0.8)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第七部分：实际应用 ==========
        t6 = Text("实际应用", font_size=40, color=BLUE)
        t6.to_edge(UP)
        self.play(Write(t6), run_time=0.8)

        # 应用列表
        applications = VGroup(
            VGroup(
                Text("🛰", font_size=30),
                VGroup(
                    Text("卫星轨道设计", font_size=24, color=BLUE),
                    Text("GPS卫星、通信卫星的轨道高度计算", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("🌍", font_size=30),
                VGroup(
                    Text("潮汐现象", font_size=24, color=BLUE),
                    Text("月球和太阳引力引起海水涨落", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("🚀", font_size=30),
                VGroup(
                    Text("航天发射", font_size=24, color=BLUE),
                    Text("火箭逃逸速度、轨道转移", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("⭐", font_size=30),
                VGroup(
                    Text("双星系统", font_size=24, color=BLUE),
                    Text("两颗恒星绕共同质心旋转", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        applications.move_to(DOWN * 0.5)

        for app in applications:
            self.play(FadeIn(app, shift=RIGHT * 0.3), run_time=0.6)

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第八部分：总结 ==========
        summary = VGroup(
            Text("万有引力定律", font_size=42, color=BLUE),
            MathTex("F = G \\frac{m_1 m_2}{r^2}", font_size=40, color=YELLOW),
            VGroup(
                Text("• 任意两个物体之间都存在引力", font_size=22, color=WHITE),
                Text("• 引力大小与质量乘积成正比", font_size=22, color=WHITE),
                Text("• 引力大小与距离平方成反比", font_size=22, color=WHITE),
                Text("• 引力方向沿两物体质心连线", font_size=22, color=WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(DOWN, buff=0.4)
        summary.move_to(ORIGIN)

        for mob in summary:
            self.play(Write(mob), run_time=0.8)

        self.wait(3)
        self.play(FadeOut(summary))
