from manim import *
import numpy as np

class ProbabilityDistribution(Scene):
    """概率分布 - 从古典概率到正态分布"""

    def construct(self):
        # ========== 第一部分：标题 ==========
        title = Text("概率分布", font_size=52, color=BLUE)
        subtitle = Text("Probability Distribution", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ========== 第二部分：什么是概率 ==========
        t1 = Text("什么是概率", font_size=40, color=BLUE)
        t1.to_edge(UP)
        self.play(Write(t1), run_time=0.8)

        # 概率公式
        prob_formula = MathTex(
            "P(A) = \\frac{n_A}{n_{total}}",
            font_size=32,
            color=YELLOW,
        )
        prob_formula.move_to(UP * 1)

        # 公式说明
        prob_exp = Text("事件A发生的次数 / 总试验次数", font_size=18, color=WHITE)
        prob_exp.next_to(prob_formula, DOWN, buff=0.2)

        self.play(Write(prob_formula), Write(prob_exp), run_time=1)

        # 抛硬币示例
        coin_title = Text("抛硬币实验", font_size=24, color=GREEN)
        coin_title.move_to(UP * 0)

        # 硬币
        coin_heads = VGroup(
            Circle(radius=0.4, color=YELLOW, fill_opacity=0.3),
            Text("正", font_size=18, color=YELLOW),
        )
        coin_heads.move_to(LEFT * 2 + DOWN * 1)

        coin_tails = VGroup(
            Circle(radius=0.4, color=BLUE, fill_opacity=0.3),
            Text("反", font_size=18, color=BLUE),
        )
        coin_tails.move_to(RIGHT * 2 + DOWN * 1)

        # 概率
        p_heads = MathTex("P(H) = \\frac{1}{2} = 0.5", font_size=24, color=YELLOW)
        p_heads.next_to(coin_heads, DOWN, buff=0.3)

        p_tails = MathTex("P(T) = \\frac{1}{2} = 0.5", font_size=24, color=BLUE)
        p_tails.next_to(coin_tails, DOWN, buff=0.3)

        self.play(
            Write(coin_title),
            Create(coin_heads),
            Create(coin_tails),
            Write(p_heads),
            Write(p_tails),
            run_time=1.5,
        )
        self.wait(1)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第三部分：离散概率分布 ==========
        t2 = Text("离散概率分布", font_size=40, color=BLUE)
        t2.to_edge(UP)
        self.play(Write(t2), run_time=0.8)

        # 骰子分布
        dice_title = Text("掷骰子：均匀分布", font_size=24, color=GREEN)
        dice_title.move_to(UP * 1.5)

        # 柱状图
        bars = VGroup()
        for i in range(1, 7):
            bar = Rectangle(
                width=0.6,
                height=2,
                color=YELLOW,
                fill_opacity=0.7,
            )
            bar.move_to(np.array([-2.5 + i * 0.9, -0.5, 0]))

            label = Text(str(i), font_size=20, color=WHITE)
            label.next_to(bar, DOWN, buff=0.1)

            p_label = MathTex("\\frac{1}{6}", font_size=16, color=YELLOW)
            p_label.next_to(bar, UP, buff=0.1)

            bars.add(VGroup(bar, label, p_label))

        self.play(Write(dice_title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.3) for b in bars], lag_ratio=0.1), run_time=1.5)

        # 特征
        dice_features = VGroup(
            Text("• 每个结果等概率", font_size=20, color=WHITE),
            Text("• P(x) = 1/6 (x = 1,2,3,4,5,6)", font_size=20, color=WHITE),
            Text("• 期望 E(X) = 3.5", font_size=20, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        dice_features.move_to(RIGHT * 3 + DOWN * 0.5)

        for f in dice_features:
            self.play(Write(f), run_time=0.5)

        self.wait(1.5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第四部分：二项分布 ==========
        t3 = Text("二项分布", font_size=40, color=BLUE)
        t3.to_edge(UP)
        self.play(Write(t3), run_time=0.8)

        # 公式
        binomial_formula = MathTex(
            "P(X = k) = C_n^k p^k (1-p)^{n-k}",
            font_size=36,
            color=YELLOW,
        )
        binomial_formula.move_to(UP * 1.5)

        self.play(Write(binomial_formula), run_time=1)

        # 不同参数的二项分布
        # n=10, p=0.3
        axes = Axes(
            x_range=[-0.5, 10.5, 1],
            y_range=[0, 0.35, 0.05],
            x_length=8,
            y_length=4,
            axis_config={
                "include_numbers": True,
                "font_size": 18,
                "include_tip": True,
            },
        ).shift(DOWN * 0.5)

        x_label = axes.get_x_axis_label("k", direction=RIGHT)
        y_label = axes.get_y_axis_label("P(X=k)", direction=UP)

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1)

        # 计算二项分布概率
        from math import comb

        n, p = 10, 0.3
        bars_binom = VGroup()
        max_prob = 0
        probs = []
        for k in range(n + 1):
            prob = comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
            probs.append(prob)
            if prob > max_prob:
                max_prob = prob

        for k in range(n + 1):
            bar_height = probs[k] / max_prob * 2.5
            bar = Rectangle(
                width=0.5,
                height=max(bar_height, 0.01),
                color=BLUE,
                fill_opacity=0.7,
            )
            bar.move_to(np.array([axes.c2p(k, 0)[0], axes.c2p(0, 0)[1] + bar_height / 2, 0]))
            bars_binom.add(bar)

        # 参数标签
        param_label = MathTex(f"n = {n}, \\, p = {p}", font_size=24, color=GREEN)
        param_label.move_to(RIGHT * 3.5 + UP * 1.5)

        self.play(
            Write(param_label),
            LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars_binom], lag_ratio=0.05),
            run_time=2,
        )

        # 期望和方差
        stats = VGroup(
            MathTex("E(X) = np = 3", font_size=22, color=WHITE),
            MathTex("D(X) = np(1-p) = 2.1", font_size=22, color=WHITE),
        ).arrange(DOWN, buff=0.15)
        stats.move_to(RIGHT * 3.5 + DOWN * 0.5)

        for s in stats:
            self.play(Write(s), run_time=0.5)

        self.wait(1.5)

        # 改变 p 值
        p_new = 0.7
        param_label2 = MathTex(f"n = {n}, \\, p = {p_new}", font_size=24, color=RED)
        param_label2.move_to(RIGHT * 3.5 + UP * 1.5)

        new_bars = VGroup()
        max_prob2 = 0
        for k in range(n + 1):
            prob = comb(n, k) * (p_new ** k) * ((1 - p_new) ** (n - k))
            if prob > max_prob2:
                max_prob2 = prob

        for k in range(n + 1):
            prob = comb(n, k) * (p_new ** k) * ((1 - p_new) ** (n - k))
            bar_height = prob / max_prob2 * 2.5
            bar = Rectangle(
                width=0.5,
                height=max(bar_height, 0.01),
                color=RED,
                fill_opacity=0.7,
            )
            bar.move_to(np.array([axes.c2p(k, 0)[0], axes.c2p(0, 0)[1] + bar_height / 2, 0]))
            new_bars.add(bar)

        self.play(
            ReplacementTransform(bars_binom, new_bars),
            ReplacementTransform(param_label, param_label2),
            run_time=1.5,
        )

        self.wait(1.5)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第五部分：正态分布 ==========
        t4 = Text("正态分布（高斯分布）", font_size=40, color=BLUE)
        t4.to_edge(UP)
        self.play(Write(t4), run_time=0.8)

        # 公式
        gaussian_formula = MathTex(
            "f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}} e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}",
            font_size=36,
            color=YELLOW,
        )
        gaussian_formula.move_to(UP * 1.5)

        self.play(Write(gaussian_formula), run_time=1.5)

        # 坐标系
        axes2 = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 0.5, 0.1],
            x_length=8,
            y_length=4,
            axis_config={
                "include_numbers": True,
                "font_size": 18,
                "include_tip": True,
            },
        ).shift(DOWN * 0.5)

        x_label2 = axes2.get_x_axis_label("x", direction=RIGHT)
        y_label2 = axes2.get_y_axis_label("f(x)", direction=UP)

        self.play(Create(axes2), Write(x_label2), Write(y_label2), run_time=1)

        # 标准正态分布曲线
        def gaussian(x, mu=0, sigma=1):
            return (1 / (sigma * np.sqrt(2 * PI))) * np.exp(-((x - mu) ** 2) / (2 * sigma ** 2))

        # μ=0, σ=1
        curve1 = axes2.plot(
            lambda x: gaussian(x, 0, 1),
            x_range=[-4, 4, 0.01],
            color=BLUE,
        )
        label1 = MathTex("\\mu = 0, \\sigma = 1", font_size=20, color=BLUE)
        label1.move_to(axes2.c2p(2.5, 0.35))

        self.play(Create(curve1), Write(label1), run_time=2)

        # μ=0, σ=0.5（更尖）
        curve2 = axes2.plot(
            lambda x: gaussian(x, 0, 0.5),
            x_range=[-4, 4, 0.01],
            color=GREEN,
        )
        label2 = MathTex("\\sigma = 0.5", font_size=20, color=GREEN)
        label2.move_to(axes2.c2p(2.5, 0.45))

        self.play(Create(curve2), Write(label2), run_time=1.5)

        # μ=0, σ=2（更平）
        curve3 = axes2.plot(
            lambda x: gaussian(x, 0, 2),
            x_range=[-4, 4, 0.01],
            color=RED,
        )
        label3 = MathTex("\\sigma = 2", font_size=20, color=RED)
        label3.move_to(axes2.c2p(3, 0.2))

        self.play(Create(curve3), Write(label3), run_time=1.5)

        # 68-95-99.7 法则
        rule = VGroup(
            Text("68-95-99.7 法则：", font_size=20, color=WHITE),
            Text("• 68% 数据在 μ±σ 内", font_size=18, color=BLUE),
            Text("• 95% 数据在 μ±2σ 内", font_size=18, color=GREEN),
            Text("• 99.7% 数据在 μ±3σ 内", font_size=18, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        rule.move_to(DOWN * 3)

        for r in rule:
            self.play(Write(r), run_time=0.4)

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第六部分：中心极限定理 ==========
        t5 = Text("中心极限定理", font_size=40, color=BLUE)
        t5.to_edge(UP)
        self.play(Write(t5), run_time=0.8)

        # 描述
        clt_desc = VGroup(
            Text("无论原始分布是什么形状", font_size=24, color=WHITE),
            Text("大量独立随机变量的均值", font_size=24, color=WHITE),
            Text("趋近于正态分布！", font_size=28, color=YELLOW),
        ).arrange(DOWN, buff=0.2)
        clt_desc.move_to(UP * 1)

        for line in clt_desc:
            self.play(Write(line), run_time=0.6)

        # 演示：均匀分布 → 均值分布
        # 均匀分布
        uni_axes = Axes(
            x_range=[0, 1, 0.2],
            y_range=[0, 1.5, 0.5],
            x_length=3,
            y_length=2.5,
            axis_config={"include_numbers": False, "include_tip": True, "font_size": 14},
        )
        uni_axes.move_to(LEFT * 4 + DOWN * 1.5)

        uni_curve = uni_axes.plot(
            lambda x: 1 if 0 <= x <= 1 else 0,
            x_range=[-0.1, 1.1, 0.01],
            color=BLUE,
        )
        uni_label = Text("均匀分布", font_size=16, color=BLUE)
        uni_label.next_to(uni_axes, UP, buff=0.1)

        # 正态分布
        norm_axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[0, 0.5, 0.1],
            x_length=3,
            y_length=2.5,
            axis_config={"include_numbers": False, "include_tip": True, "font_size": 14},
        )
        norm_axes.move_to(RIGHT * 4 + DOWN * 1.5)

        norm_curve = norm_axes.plot(
            lambda x: gaussian(x, 0, 0.5),
            x_range=[-3, 3, 0.01],
            color=RED,
        )
        norm_label = Text("均值→正态分布", font_size=16, color=RED)
        norm_label.next_to(norm_axes, UP, buff=0.1)

        # 箭头
        arrow = Arrow(
            uni_axes.get_right() + RIGHT * 0.3,
            norm_axes.get_left() + LEFT * 0.3,
            color=YELLOW,
            buff=0,
        )
        arrow_label = Text("大量采样取均值", font_size=16, color=YELLOW)
        arrow_label.next_to(arrow, UP, buff=0.1)

        self.play(
            Create(uni_axes),
            Create(uni_curve),
            Write(uni_label),
            Create(norm_axes),
            Create(norm_curve),
            Write(norm_label),
            GrowArrow(arrow),
            Write(arrow_label),
            run_time=2,
        )

        self.wait(2)

        # 清场
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5,
        )

        # ========== 第七部分：总结 ==========
        summary = VGroup(
            Text("概率分布总结", font_size=42, color=BLUE),
            VGroup(
                Text("• 均匀分布：每个结果等概率", font_size=22, color=WHITE),
                Text("• 二项分布：n次独立重复试验", font_size=22, color=WHITE),
                Text("• 正态分布：最重要的连续分布", font_size=22, color=WHITE),
                Text("• 中心极限定理：均值趋向正态", font_size=22, color=WHITE),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
            MathTex(
                "f(x) = \\frac{1}{\\sigma\\sqrt{2\\pi}} e^{-\\frac{(x-\\mu)^2}{2\\sigma^2}}",
                font_size=32,
                color=YELLOW,
            ),
        ).arrange(DOWN, buff=0.35)
        summary.move_to(ORIGIN)

        for mob in summary:
            self.play(Write(mob), run_time=0.8)

        self.wait(3)
        self.play(FadeOut(summary))
