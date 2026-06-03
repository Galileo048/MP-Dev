from manim import *
import numpy as np

class RefractionAndTIR(Scene):
    """光的折射与全反射"""

    def construct(self):
        # ========== 第一部分：标题 ==========
        title = Text("光的折射与全反射", font_size=48, color=BLUE)
        subtitle = Text("Refraction & Total Internal Reflection", font_size=22, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ========== 第二部分：折射定律 ==========
        t1 = Text("折射定律（斯涅尔定律）", font_size=40, color=BLUE)
        t1.to_edge(UP)
        self.play(Write(t1), run_time=0.8)

        # 介质分界面
        interface = Line(LEFT * 6, RIGHT * 6, color=WHITE, stroke_width=2)
        interface_label_top = Text("空气 n₁ = 1.0", font_size=18, color=GRAY)
        interface_label_top.move_to(UP * 0.8)
        interface_label_bottom = Text("玻璃 n₂ = 1.5", font_size=18, color=GRAY)
        interface_label_bottom.move_to(DOWN * 0.8)

        # 法线
        normal = DashedLine(UP * 2.5, DOWN * 2.5, color=GRAY, dash_length=0.1, stroke_width=1)

        self.play(
            Create(interface),
            Write(interface_label_top),
            Write(interface_label_bottom),
            Create(normal),
            run_time=1,
        )

        # 入射光线
        incident_angle = 45 * DEGREES
        incident_start = np.array([-2, 2, 0])
        incident_end = np.array([0, 0, 0])

        incident_ray = Arrow(
            incident_start,
            incident_end,
            color=YELLOW,
            buff=0,
            stroke_width=3,
        )

        # 折射角（斯涅尔定律：n1*sin(θ1) = n2*sin(θ2)）
        n1, n2 = 1.0, 1.5
        refracted_angle = np.arcsin(n1 * np.sin(incident_angle) / n2)
        refracted_end = np.array([1.5 * np.sin(refracted_angle), -2, 0])

        refracted_ray = Arrow(
            np.array([0, 0, 0]),
            refracted_end,
            color=GREEN,
            buff=0,
            stroke_width=3,
        )

        # 角度弧线
        def get_arc(start_angle, end_angle, radius=0.6):
            """创建角度弧线"""
            arc = Arc(
                radius=radius,
                start_angle=start_angle,
                angle=end_angle - start_angle,
                color=YELLOW,
                stroke_width=2,
            )
            return arc

        # 入射角弧线
        incident_arc = get_arc(-PI/2 - incident_angle, -PI/2, 0.8)
        incident_arc.move_to(ORIGIN)

        # 折射角弧线
        refracted_arc = get_arc(-PI/2, -PI/2 + refracted_angle, 0.8)
        refracted_arc.move_to(ORIGIN)

        # 角度标签
        theta1_label = MathTex("\\theta_1", font_size=22, color=YELLOW)
        theta1_label.move_to(np.array([-0.5, -0.5, 0]))

        theta2_label = MathTex("\\theta_2", font_size=22, color=GREEN)
        theta2_label.move_to(np.array([0.3, -0.5, 0]))

        self.play(
            GrowArrow(incident_ray),
            run_time=0.8,
        )
        self.play(
            Create(incident_arc),
            Write(theta1_label),
            run_time=0.5,
        )
        self.play(
            GrowArrow(refracted_ray),
            Create(refracted_arc),
            Write(theta2_label),
            run_time=0.8,
        )

        # 公式
        formula = MathTex(
            "n_1 \\sin\\theta_1 = n_2 \\sin\\theta_2",
            font_size=36,
            color=YELLOW,
        )
        formula.move_to(RIGHT * 3.5 + UP * 1.5)

        formula_box = SurroundingRectangle(formula, color=YELLOW, buff=0.2)

        self.play(Write(formula), run_time=1)
        self.play(Create(formula_box), run_time=0.5)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第三部分：折射率与光速 ==========
        t2 = Text("折射率与光速", font_size=40, color=BLUE)
        t2.to_edge(UP)
        self.play(Write(t2), run_time=0.8)

        # 公式
        n_formula = MathTex(
            "n = \\frac{c}{v}",
            font_size=40,
            color=YELLOW,
        )
        n_formula.move_to(UP * 1)

        n_exp = VGroup(
            MathTex("n", font_size=24, color=RED),
            Text(" — 折射率", font_size=20, color=WHITE),
            MathTex("c", font_size=24, color=GREEN),
            Text(" — 真空中光速", font_size=20, color=WHITE),
            MathTex("v", font_size=24, color=BLUE),
            Text(" — 介质中光速", font_size=20, color=WHITE),
        ).arrange(RIGHT, buff=0.15)
        n_exp.move_to(DOWN * 0.5)

        self.play(Write(n_formula), run_time=1)
        self.play(Write(n_exp), run_time=0.8)

        # 常见介质折射率表格（手动创建）
        header = VGroup(
            Text("介质", font_size=16, color=BLUE),
            Text("折射率 n", font_size=16, color=BLUE),
            Text("光速 (×10⁸ m/s)", font_size=16, color=BLUE),
        ).arrange(RIGHT, buff=1.2)

        rows = VGroup()
        data = [
            ("真空", "1.00", "3.00"),
            ("空气", "1.00", "3.00"),
            ("水", "1.33", "2.26"),
            ("玻璃", "1.50", "2.00"),
            ("钻石", "2.42", "1.24"),
        ]
        for medium, n, speed in data:
            row = VGroup(
                Text(medium, font_size=14, color=WHITE),
                Text(n, font_size=14, color=WHITE),
                Text(speed, font_size=14, color=WHITE),
            ).arrange(RIGHT, buff=1.2)
            rows.add(row)

        rows.arrange(DOWN, buff=0.15)
        table = VGroup(header, rows).arrange(DOWN, buff=0.2)
        table.scale(0.9)
        table.move_to(DOWN * 2.5)

        self.play(Create(table), run_time=1.5)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第四部分：全反射 ==========
        t3 = Text("全反射", font_size=40, color=BLUE)
        t3.to_edge(UP)
        self.play(Write(t3), run_time=0.8)

        # 介质分界面
        interface2 = Line(LEFT * 6, RIGHT * 6, color=WHITE, stroke_width=2)
        interface2.move_to(UP * 0.5)

        # 填充介质区域
        medium = Rectangle(
            width=12,
            height=3,
            color=BLUE,
            fill_opacity=0.15,
        )
        medium.move_to(DOWN * 1)

        label_top = Text("光疏介质 (n₁)", font_size=18, color=GRAY)
        label_top.move_to(UP * 1.5)
        label_bottom = Text("光密介质 (n₂ > n₁)", font_size=18, color=GRAY)
        label_bottom.move_to(DOWN * 1.5)

        normal2 = DashedLine(UP * 2, DOWN * 2, color=GRAY, dash_length=0.1, stroke_width=1)

        self.play(
            Create(medium),
            Create(interface2),
            Write(label_top),
            Write(label_bottom),
            Create(normal2),
            run_time=1,
        )

        # 入射角从0逐渐增大
        angle_tracker = ValueTracker(0)

        # 入射光线
        def get_incident_ray():
            theta = angle_tracker.get_value()
            start = np.array([-2 * np.sin(theta), 2 * np.cos(theta), 0])
            return Arrow(start, ORIGIN, color=YELLOW, buff=0, stroke_width=3)

        # 折射光线
        def get_refracted_ray():
            theta = angle_tracker.get_value()
            n1, n2 = 1.0, 1.5
            sin_theta2 = n1 * np.sin(theta) / n2
            if abs(sin_theta2) >= 1:
                return VMobject()  # 全反射，无折射
            theta2 = np.arcsin(sin_theta2)
            end = np.array([2 * np.sin(theta2), -2 * np.cos(theta2), 0])
            return Arrow(ORIGIN, end, color=GREEN, buff=0, stroke_width=3)

        # 反射光线
        def get_reflected_ray():
            theta = angle_tracker.get_value()
            end = np.array([-2 * np.sin(theta), 2 * np.cos(theta), 0])
            return Arrow(ORIGIN, end, color=RED, buff=0, stroke_width=2, stroke_opacity=0.5)

        incident_ray = always_redraw(get_incident_ray)
        refracted_ray = always_redraw(get_refracted_ray)
        reflected_ray = always_redraw(get_reflected_ray)

        # 角度显示
        angle_display = always_redraw(lambda: MathTex(
            f"\\theta_1 = {angle_tracker.get_value() * 180 / PI:.0f}°",
            font_size=24,
            color=YELLOW,
        ).move_to(LEFT * 3 + UP * 1.5))

        # 临界角标记
        critical_angle = np.arcsin(1.0 / 1.5)  # ≈ 41.8°
        critical_text = Text(
            f"临界角 ≈ {critical_angle * 180 / PI:.1f}°",
            font_size=20,
            color=RED,
        )
        critical_text.move_to(RIGHT * 3 + UP * 1.5)

        self.add(incident_ray, refracted_ray, reflected_ray, angle_display)
        self.play(Write(critical_text), run_time=0.5)

        # 动画：入射角从0增大到60度
        self.play(
            angle_tracker.animate.set_value(30 * DEGREES),
            run_time=2,
        )
        self.wait(0.5)

        self.play(
            angle_tracker.animate.set_value(critical_angle - 0.01),
            run_time=2,
        )
        self.wait(0.5)

        # 全反射！
        tir_text = Text("全反射！", font_size=36, color=RED)
        tir_text.move_to(RIGHT * 3 + DOWN * 1)

        self.play(
            angle_tracker.animate.set_value(55 * DEGREES),
            Write(tir_text),
            run_time=2,
        )
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第五部分：应用 ==========
        t4 = Text("全反射应用", font_size=40, color=BLUE)
        t4.to_edge(UP)
        self.play(Write(t4), run_time=0.8)

        # 光纤示意图
        fiber_title = Text("光纤通信", font_size=24, color=GREEN)
        fiber_title.move_to(LEFT * 3.5 + UP * 1.5)

        # 光纤外壁
        fiber_top = Line(LEFT * 5 + UP * 0.5, RIGHT * 1 + UP * 0.5, color=GRAY, stroke_width=3)
        fiber_bottom = Line(LEFT * 5 + DOWN * 0.5, RIGHT * 1 + DOWN * 0.5, color=GRAY, stroke_width=3)

        # 光线在光纤内全反射
        fiber_points = [LEFT * 5]
        x = -5
        direction = 1
        while x < 1:
            y_top = 0.4
            y_bottom = -0.4
            if direction == 1:
                fiber_points.append(np.array([x + 1, y_top, 0]))
                x += 1
                direction = -1
            else:
                fiber_points.append(np.array([x + 1, y_bottom, 0]))
                x += 1
                direction = 1

        fiber_ray = VMobject(color=YELLOW, stroke_width=2)
        fiber_ray.set_points_as_corners(fiber_points)

        self.play(
            Write(fiber_title),
            Create(fiber_top),
            Create(fiber_bottom),
            run_time=1,
        )
        self.play(Create(fiber_ray), run_time=2)

        # 棱镜全反射
        prism_title = Text("棱镜全反射", font_size=24, color=GREEN)
        prism_title.move_to(RIGHT * 3.5 + UP * 1.5)

        # 三棱镜
        prism = Polygon(
            RIGHT * 2 + UP * 0.5,
            RIGHT * 4 + DOWN * 1,
            RIGHT * 2 + DOWN * 1,
            color=BLUE_B,
            fill_opacity=0.3,
            stroke_width=2,
        )

        # 入射光线
        prism_incident = Arrow(
            LEFT * 0.5 + UP * 0.3,
            RIGHT * 2 + UP * 0.5,
            color=YELLOW,
            buff=0,
            stroke_width=2,
        )

        # 全反射光线
        prism_reflected = Arrow(
            RIGHT * 2 + UP * 0.5,
            RIGHT * 2 + DOWN * 0.5,
            color=RED,
            buff=0,
            stroke_width=2,
        )

        self.play(
            Write(prism_title),
            Create(prism),
            run_time=1,
        )
        self.play(
            GrowArrow(prism_incident),
            run_time=0.8,
        )
        self.play(
            GrowArrow(prism_reflected),
            run_time=0.8,
        )

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第六部分：总结 ==========
        summary = VGroup(
            Text("折射与全反射总结", font_size=42, color=BLUE),
            MathTex("n_1 \\sin\\theta_1 = n_2 \\sin\\theta_2", font_size=36, color=YELLOW),
            MathTex("\\sin C = \\frac{n_1}{n_2} \\, (n_1 < n_2)", font_size=36, color=RED),
            VGroup(
                Text("• 光从光密介质射向光疏介质", font_size=22, color=WHITE),
                Text("• 入射角 ≥ 临界角时发生全反射", font_size=22, color=WHITE),
                Text("• 应用：光纤、棱镜、钻石闪耀", font_size=22, color=WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(DOWN, buff=0.35)
        summary.move_to(ORIGIN)

        for mob in summary:
            self.play(Write(mob), run_time=0.8)

        self.wait(3)
        self.play(FadeOut(summary))
