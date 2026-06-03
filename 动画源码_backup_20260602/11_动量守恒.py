from manim import *
import numpy as np

class MomentumConservation(Scene):
    """动量守恒定律 - 碰撞与守恒"""

    def construct(self):
        # ========== 第一部分：标题 ==========
        title = Text("动量守恒定律", font_size=52, color=BLUE)
        subtitle = Text("Conservation of Momentum", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ========== 第二部分：动量定义 ==========
        t1 = Text("什么是动量", font_size=40, color=BLUE)
        t1.to_edge(UP)
        self.play(Write(t1), run_time=0.8)

        # 动量公式
        momentum_formula = MathTex(
            "\\vec{p} = m \\vec{v}",
            font_size=48,
            color=YELLOW,
        )
        momentum_formula.move_to(UP * 0.5)

        momentum_box = SurroundingRectangle(momentum_formula, color=YELLOW, buff=0.3)

        self.play(Write(momentum_formula), run_time=1)
        self.play(Create(momentum_box), run_time=0.5)

        # 解释
        explanations = VGroup(
            VGroup(
                MathTex("\\vec{p}", font_size=28, color=RED),
                Text(" — 动量 (kg·m/s)", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("m", font_size=28, color=GREEN),
                Text(" — 质量 (kg)", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
            VGroup(
                MathTex("\\vec{v}", font_size=28, color=BLUE),
                Text(" — 速度 (m/s)", font_size=22, color=WHITE),
            ).arrange(RIGHT, buff=0.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        explanations.move_to(DOWN * 1.5)

        for exp in explanations:
            self.play(Write(exp), run_time=0.5)

        # 动量是矢量
        vector_note = Text("动量是矢量，方向与速度相同", font_size=20, color=WHITE)
        vector_note.move_to(DOWN * 3)

        self.play(Write(vector_note), run_time=0.5)
        self.wait(1.5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第三部分：碰撞演示 ==========
        t2 = Text("碰撞演示", font_size=40, color=BLUE)
        t2.to_edge(UP)
        self.play(Write(t2), run_time=0.8)

        # 地面
        ground = Line(LEFT * 6 + DOWN * 1.5, RIGHT * 6 + DOWN * 1.5, color=GRAY, stroke_width=2)

        # 两个小球
        ball_a = Circle(radius=0.3, color=RED, fill_opacity=1)
        ball_a.move_to(LEFT * 4 + DOWN * 1.2)

        ball_b = Circle(radius=0.3, color=BLUE, fill_opacity=1)
        ball_b.move_to(RIGHT * 0.5 + DOWN * 1.2)

        # 速度箭头
        v_a = Arrow(
            ball_a.get_center() + RIGHT * 0.4,
            ball_a.get_center() + RIGHT * 2,
            color=RED,
            buff=0,
            stroke_width=3,
        )
        v_a_label = MathTex("v_A", font_size=20, color=RED)
        v_a_label.next_to(v_a, UP, buff=0.1)

        v_b_label = MathTex("v_B = 0", font_size=20, color=BLUE)
        v_b_label.next_to(ball_b, UP, buff=0.2)

        # 质量标签
        m_a = MathTex("m_A", font_size=18, color=RED)
        m_a.next_to(ball_a, DOWN, buff=0.1)
        m_b = MathTex("m_B", font_size=18, color=BLUE)
        m_b.next_to(ball_b, DOWN, buff=0.1)

        # 公式
        formula_text = MathTex(
            "m_A v_A + m_B v_B = m_A v_A' + m_B v_B'",
            font_size=24,
            color=YELLOW,
        )
        formula_text.to_edge(DOWN)

        self.play(
            Create(ground),
            Create(ball_a),
            Create(ball_b),
            GrowArrow(v_a),
            Write(v_a_label),
            Write(v_b_label),
            Write(m_a),
            Write(m_b),
            Write(formula_text),
            run_time=1.5,
        )
        self.wait(0.5)

        # 碰撞动画（A撞B）
        # 完全弹性碰撞：m_A = m_B 时，速度交换
        self.play(FadeOut(v_a), FadeOut(v_a_label), FadeOut(v_b_label))

        # A向右运动
        self.play(
            ball_a.animate.shift(RIGHT * 3.5),
            run_time=1,
            rate_func=linear,
        )

        # 碰撞闪烁效果
        flash = Flash(ball_b.get_center(), color=YELLOW, line_length=0.3, num_lines=12)
        self.play(flash, run_time=0.3)

        # A停下，B向右运动
        v_b_new = Arrow(
            ball_b.get_center() + RIGHT * 0.4,
            ball_b.get_center() + RIGHT * 2,
            color=BLUE,
            buff=0,
            stroke_width=3,
        )
        v_b_new_label = MathTex("v_B'", font_size=20, color=BLUE)
        v_b_new_label.next_to(v_b_new, UP, buff=0.1)

        result_text = Text("A停下，B获得全部速度", font_size=20, color=WHITE)
        result_text.move_to(UP * 1)

        self.play(
            GrowArrow(v_b_new),
            Write(v_b_new_label),
            Write(result_text),
            run_time=0.8,
        )

        # B向右运动
        self.play(
            ball_b.animate.shift(RIGHT * 3),
            run_time=1,
            rate_func=linear,
        )

        self.wait(1.5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第四部分：动量守恒定律 ==========
        t3 = Text("动量守恒定律", font_size=40, color=BLUE)
        t3.to_edge(UP)
        self.play(Write(t3), run_time=0.8)

        # 条件
        condition = VGroup(
            Text("条件：系统不受外力或合外力为零", font_size=24, color=WHITE),
        )
        condition.move_to(UP * 1.5)

        self.play(Write(condition), run_time=0.8)

        # 守恒公式
        conservation = MathTex(
            "\\sum \\vec{p}_{before} = \\sum \\vec{p}_{after}",
            font_size=48,
            color=YELLOW,
        )
        conservation.move_to(UP * 0.5)

        conservation_box = SurroundingRectangle(conservation, color=YELLOW, buff=0.3)

        self.play(Write(conservation), run_time=1.5)
        self.play(Create(conservation_box), run_time=0.5)

        # 展开形式
        expanded = MathTex(
            "m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'",
            font_size=32,
            color=WHITE,
        )
        expanded.move_to(DOWN * 1)

        self.play(Write(expanded), run_time=1)

        # 举例
        example_title = Text("例：两球碰撞", font_size=22, color=GREEN)
        example_title.move_to(DOWN * 2)

        example = VGroup(
            MathTex("m_1 = 2\\,kg, \\, v_1 = 3\\,m/s", font_size=22, color=RED),
            MathTex("m_2 = 1\\,kg, \\, v_2 = 0", font_size=22, color=BLUE),
            MathTex("v_1' = 1\\,m/s \\, \\Rightarrow \\, v_2' = ?", font_size=22, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        example.move_to(DOWN * 3)

        self.play(Write(example_title), run_time=0.5)
        for ex in example:
            self.play(Write(ex), run_time=0.5)

        # 求解
        solution = MathTex(
            "2 \\times 3 + 0 = 2 \\times 1 + 1 \\times v_2' \\, \\Rightarrow \\, v_2' = 4\\,m/s",
            font_size=24,
            color=YELLOW,
        )
        solution.move_to(DOWN * 3.5)

        self.play(Write(solution), run_time=1)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第五部分：三种碰撞类型 ==========
        t4 = Text("碰撞类型", font_size=40, color=BLUE)
        t4.to_edge(UP)
        self.play(Write(t4), run_time=0.8)

        # 三种碰撞
        types = VGroup(
            VGroup(
                Text("完全弹性碰撞", font_size=24, color=GREEN),
                Text("动量守恒 + 动能守恒", font_size=18, color=WHITE),
                MathTex("e = 1", font_size=22, color=GREEN),
                Text("例：理想弹簧碰撞", font_size=16, color=GRAY),
            ).arrange(DOWN, buff=0.15),
            VGroup(
                Text("非弹性碰撞", font_size=24, color=YELLOW),
                Text("动量守恒，动能不守恒", font_size=18, color=WHITE),
                MathTex("0 < e < 1", font_size=22, color=YELLOW),
                Text("例：汽车碰撞", font_size=16, color=GRAY),
            ).arrange(DOWN, buff=0.15),
            VGroup(
                Text("完全非弹性碰撞", font_size=24, color=RED),
                Text("动量守恒，动能损失最大", font_size=18, color=WHITE),
                MathTex("e = 0", font_size=22, color=RED),
                Text("例：子弹打木块（粘在一起）", font_size=16, color=GRAY),
            ).arrange(DOWN, buff=0.15),
        ).arrange(RIGHT, buff=0.8)
        types.move_to(DOWN * 0.5)

        for t in types:
            self.play(FadeIn(t, shift=UP * 0.3), run_time=0.8)

        # 恢复系数
        e_formula = MathTex(
            "e = \\frac{v_2' - v_1'}{v_1 - v_2}",
            font_size=28,
            color=WHITE,
        )
        e_formula.move_to(DOWN * 2.8)

        e_label = Text("恢复系数 e", font_size=20, color=WHITE)
        e_label.next_to(e_formula, UP, buff=0.2)

        self.play(Write(e_label), Write(e_formula), run_time=0.8)
        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第六部分：实际应用 ==========
        t5 = Text("动量守恒应用", font_size=40, color=BLUE)
        t5.to_edge(UP)
        self.play(Write(t5), run_time=0.8)

        applications = VGroup(
            VGroup(
                Text("🚀", font_size=30),
                VGroup(
                    Text("火箭发射", font_size=24, color=BLUE),
                    Text("燃料向下喷射，火箭向上运动", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("🎱", font_size=30),
                VGroup(
                    Text("台球碰撞", font_size=24, color=BLUE),
                    Text("白球撞击目标球，动量传递", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("💥", font_size=30),
                VGroup(
                    Text("爆炸过程", font_size=24, color=BLUE),
                    Text("内力远大于外力，近似守恒", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                Text("🛰", font_size=30),
                VGroup(
                    Text("航天对接", font_size=24, color=BLUE),
                    Text("两个航天器的动量交换", font_size=18, color=GRAY),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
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
            Text("动量守恒定律", font_size=42, color=BLUE),
            MathTex("\\sum \\vec{p}_{before} = \\sum \\vec{p}_{after}", font_size=40, color=YELLOW),
            VGroup(
                Text("• 动量 p = mv，是矢量", font_size=22, color=WHITE),
                Text("• 系统合外力为零时动量守恒", font_size=22, color=WHITE),
                Text("• 碰撞、爆炸、火箭都遵循", font_size=22, color=WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
        ).arrange(DOWN, buff=0.35)
        summary.move_to(ORIGIN)

        for mob in summary:
            self.play(Write(mob), run_time=0.8)

        self.wait(3)
        self.play(FadeOut(summary))
