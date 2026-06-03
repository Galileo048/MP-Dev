"""
第7期：矩阵变换可视化 - 参数化连续变换
时长：约5分钟 | 8镜
知识点：矩阵变换的连续变化 | 难度：⭐⭐⭐
讲解重点：用参数控制矩阵变换，实时展示空间扭曲效果
"""
from manim import *
import numpy as np

# 3b1b 配色
BG = "#1C1C1C"
BLUE = "#58C4DD"
GREEN = "#83C167"
YELLOW = "#FFFF00"
RED = "#FF6666"
WHITE = "#FFFFFF"
GRAY = "#888888"
DARK_GRAY = "#444444"
ORANGE = "#FF8C42"
PINK = "#FF69B4"

CN = "Microsoft YaHei"


class MatrixTransformScene(Scene):
    """参数化连续矩阵变换可视化"""

    def construct(self):
        self.camera.background_color = BG

        # ================================================================
        # 镜01：标题
        # ================================================================
        title = Text("矩阵变换可视化", font=CN, font_size=44, color=WHITE)
        subtitle = Text("参数化连续变换", font=CN, font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title, run_time=2))
        self.play(FadeIn(subtitle, shift=UP * 0.2, run_time=1))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle), run_time=0.8)

        # ================================================================
        # 镜02：坐标系 + 网格 + 单位正方形
        # ================================================================
        # 创建坐标系
        axes = Axes(
            x_range=[-3, 3, 1], y_range=[-3, 3, 1],
            x_length=7, y_length=7,
            axis_config={"include_tip": True, "color": GRAY, "stroke_width": 1.5},
        )

        # 创建网格线（展示空间变形）
        grid_lines = VGroup()
        # 水平线
        for y in range(-3, 4):
            line = Line(
                axes.c2p(-3, y), axes.c2p(3, y),
                color=DARK_GRAY, stroke_width=0.5
            )
            grid_lines.add(line)
        # 垂直线
        for x in range(-3, 4):
            line = Line(
                axes.c2p(x, -3), axes.c2p(x, 3),
                color=DARK_GRAY, stroke_width=0.5
            )
            grid_lines.add(line)

        # 单位正方形
        unit_square = Polygon(
            axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(1, 1), axes.c2p(0, 1),
            fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
        )

        # 基向量
        origin = axes.c2p(0, 0)
        i_vec = Arrow(origin, axes.c2p(1, 0), color=RED, stroke_width=3, buff=0)
        j_vec = Arrow(origin, axes.c2p(0, 1), color=GREEN, stroke_width=3, buff=0)

        i_label = Text("i", font_size=28, color=RED, weight=BOLD).next_to(i_vec, DOWN, buff=0.12)
        j_label = Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(j_vec, LEFT, buff=0.12)

        self.play(Create(axes), run_time=1)
        self.play(FadeIn(grid_lines), run_time=0.5)
        self.play(Create(unit_square), run_time=0.8)
        self.play(GrowArrow(i_vec), GrowArrow(j_vec), FadeIn(i_label), FadeIn(j_label), run_time=1)
        self.wait(1)

        # ================================================================
        # 镜03：旋转变换（参数连续变化）
        # ================================================================
        # 旋转变换说明
        rot_title = Text("旋转变换", font=CN, font_size=28, color=YELLOW)
        rot_title.to_edge(UP, buff=0.3)

        rot_matrix_tex = MathTex(
            "R(\\theta) = \\begin{bmatrix} \\cos\\theta & -\\sin\\theta \\\\ \\sin\\theta & \\cos\\theta \\end{bmatrix}",
            color=YELLOW
        ).scale(0.7).next_to(rot_title, DOWN, buff=0.3)

        # 角度显示
        theta_value = ValueTracker(0)
        theta_display = always_redraw(lambda: MathTex(
            f"\\theta = {theta_value.get_value():.1f}°",
            color=WHITE
        ).scale(0.6).to_edge(RIGHT, buff=0.5).shift(UP * 2))

        self.play(FadeIn(rot_title), FadeIn(rot_matrix_tex), run_time=0.8)
        self.play(FadeIn(theta_display), run_time=0.5)

        # 定义变换后的网格
        def get_transformed_grid():
            """根据当前角度变换网格"""
            theta = np.radians(theta_value.get_value())
            cos_t, sin_t = np.cos(theta), np.sin(theta)

            transformed_lines = VGroup()
            # 水平线变换
            for y in range(-3, 4):
                points = []
                for x in np.arange(-3, 3.1, 0.5):
                    new_x = cos_t * x - sin_t * y
                    new_y = sin_t * x + cos_t * y
                    points.append(axes.c2p(new_x, new_y))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                transformed_lines.add(line)
            # 垂直线变换
            for x in range(-3, 4):
                points = []
                for y in np.arange(-3, 3.1, 0.5):
                    new_x = cos_t * x - sin_t * y
                    new_y = sin_t * x + cos_t * y
                    points.append(axes.c2p(new_x, new_y))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                transformed_lines.add(line)
            return transformed_lines

        # 定义变换后的正方形
        def get_transformed_square():
            """根据当前角度变换正方形"""
            theta = np.radians(theta_value.get_value())
            cos_t, sin_t = np.cos(theta), np.sin(theta)

            points = [
                axes.c2p(0, 0),
                axes.c2p(cos_t, sin_t),
                axes.c2p(cos_t - sin_t, sin_t + cos_t),
                axes.c2p(-sin_t, cos_t),
            ]
            return Polygon(
                *points,
                fill_color=BLUE, fill_opacity=0.3,
                stroke_color=BLUE, stroke_width=2
            )

        # 定义变换后的基向量
        def get_transformed_i():
            theta = np.radians(theta_value.get_value())
            return Arrow(origin, axes.c2p(np.cos(theta), np.sin(theta)),
                         color=RED, stroke_width=3, buff=0)

        def get_transformed_j():
            theta = np.radians(theta_value.get_value())
            return Arrow(origin, axes.c2p(-np.sin(theta), np.cos(theta)),
                         color=GREEN, stroke_width=3, buff=0)

        def get_transformed_i_label():
            theta = np.radians(theta_value.get_value())
            return Text("i", font_size=28, color=RED, weight=BOLD).next_to(
                axes.c2p(np.cos(theta), np.sin(theta)), DOWN, buff=0.12)

        def get_transformed_j_label():
            theta = np.radians(theta_value.get_value())
            return Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(
                axes.c2p(-np.sin(theta), np.cos(theta)), LEFT, buff=0.12)

        # 创建动态对象
        transformed_grid = always_redraw(get_transformed_grid)
        transformed_square = always_redraw(get_transformed_square)
        transformed_i = always_redraw(get_transformed_i)
        transformed_j = always_redraw(get_transformed_j)
        transformed_i_label = always_redraw(get_transformed_i_label)
        transformed_j_label = always_redraw(get_transformed_j_label)

        # 添加动态对象
        self.add(transformed_grid, transformed_square, transformed_i, transformed_j,
                 transformed_i_label, transformed_j_label)

        # 隐藏原始对象
        self.remove(grid_lines, unit_square, i_vec, j_vec, i_label, j_label)

        # 动画：连续旋转
        self.play(theta_value.animate.set_value(90), run_time=4, rate_func=smooth)
        self.wait(1)
        self.play(theta_value.animate.set_value(0), run_time=3, rate_func=smooth)
        self.wait(1)

        # 清除旋转场景
        self.play(
            *[FadeOut(m) for m in [rot_title, rot_matrix_tex, theta_display,
                                   transformed_grid, transformed_square,
                                   transformed_i, transformed_j,
                                   transformed_i_label, transformed_j_label]],
            run_time=0.8
        )

        # ================================================================
        # 镜04：缩放变换（参数连续变化）
        # ================================================================
        # 重新添加原始网格和正方形
        grid_lines2 = VGroup()
        for y in range(-3, 4):
            line = Line(axes.c2p(-3, y), axes.c2p(3, y), color=DARK_GRAY, stroke_width=0.5)
            grid_lines2.add(line)
        for x in range(-3, 4):
            line = Line(axes.c2p(x, -3), axes.c2p(x, 3), color=DARK_GRAY, stroke_width=0.5)
            grid_lines2.add(line)

        unit_square2 = Polygon(
            axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(1, 1), axes.c2p(0, 1),
            fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
        )

        origin2 = axes.c2p(0, 0)
        i_vec2 = Arrow(origin2, axes.c2p(1, 0), color=RED, stroke_width=3, buff=0)
        j_vec2 = Arrow(origin2, axes.c2p(0, 1), color=GREEN, stroke_width=3, buff=0)
        i_label2 = Text("i", font_size=28, color=RED, weight=BOLD).next_to(i_vec2, DOWN, buff=0.12)
        j_label2 = Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(j_vec2, LEFT, buff=0.12)

        self.play(FadeIn(grid_lines2), FadeIn(unit_square2),
                  FadeIn(i_vec2), FadeIn(j_vec2), FadeIn(i_label2), FadeIn(j_label2),
                  run_time=0.5)

        # 缩放变换说明
        scale_title = Text("缩放变换", font=CN, font_size=28, color=GREEN)
        scale_title.to_edge(UP, buff=0.3)

        scale_matrix_tex = MathTex(
            "S(s) = \\begin{bmatrix} s & 0 \\\\ 0 & s \\end{bmatrix}",
            color=GREEN
        ).scale(0.7).next_to(scale_title, DOWN, buff=0.3)

        # 缩放因子显示
        scale_value = ValueTracker(1)
        scale_display = always_redraw(lambda: MathTex(
            f"s = {scale_value.get_value():.2f}",
            color=WHITE
        ).scale(0.6).to_edge(RIGHT, buff=0.5).shift(UP * 2))

        self.play(FadeIn(scale_title), FadeIn(scale_matrix_tex), run_time=0.8)
        self.play(FadeIn(scale_display), run_time=0.5)

        # 定义缩放变换
        def get_scaled_grid():
            s = scale_value.get_value()
            scaled_lines = VGroup()
            for y in range(-3, 4):
                points = []
                for x in np.arange(-3, 3.1, 0.5):
                    points.append(axes.c2p(x * s, y * s))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                scaled_lines.add(line)
            for x in range(-3, 4):
                points = []
                for y in np.arange(-3, 3.1, 0.5):
                    points.append(axes.c2p(x * s, y * s))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                scaled_lines.add(line)
            return scaled_lines

        def get_scaled_square():
            s = scale_value.get_value()
            return Polygon(
                axes.c2p(0, 0), axes.c2p(s, 0), axes.c2p(s, s), axes.c2p(0, s),
                fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
            )

        def get_scaled_i():
            s = scale_value.get_value()
            return Arrow(origin2, axes.c2p(s, 0), color=RED, stroke_width=3, buff=0)

        def get_scaled_j():
            s = scale_value.get_value()
            return Arrow(origin2, axes.c2p(0, s), color=GREEN, stroke_width=3, buff=0)

        def get_scaled_i_label():
            s = scale_value.get_value()
            return Text("i", font_size=28, color=RED, weight=BOLD).next_to(axes.c2p(s, 0), DOWN, buff=0.12)

        def get_scaled_j_label():
            s = scale_value.get_value()
            return Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(axes.c2p(0, s), LEFT, buff=0.12)

        scaled_grid = always_redraw(get_scaled_grid)
        scaled_square = always_redraw(get_scaled_square)
        scaled_i = always_redraw(get_scaled_i)
        scaled_j = always_redraw(get_scaled_j)
        scaled_i_label = always_redraw(get_scaled_i_label)
        scaled_j_label = always_redraw(get_scaled_j_label)

        self.add(scaled_grid, scaled_square, scaled_i, scaled_j,
                 scaled_i_label, scaled_j_label)
        self.remove(grid_lines2, unit_square2, i_vec2, j_vec2, i_label2, j_label2)

        # 动画：连续缩放
        self.play(scale_value.animate.set_value(2), run_time=3, rate_func=smooth)
        self.wait(1)
        self.play(scale_value.animate.set_value(0.5), run_time=2, rate_func=smooth)
        self.wait(1)
        self.play(scale_value.animate.set_value(1), run_time=2, rate_func=smooth)
        self.wait(1)

        # 清除缩放场景
        self.play(
            *[FadeOut(m) for m in [scale_title, scale_matrix_tex, scale_display,
                                   scaled_grid, scaled_square,
                                   scaled_i, scaled_j,
                                   scaled_i_label, scaled_j_label]],
            run_time=0.8
        )

        # ================================================================
        # 镜05：剪切变换（参数连续变化）
        # ================================================================
        # 重新添加原始网格和正方形
        grid_lines3 = VGroup()
        for y in range(-3, 4):
            line = Line(axes.c2p(-3, y), axes.c2p(3, y), color=DARK_GRAY, stroke_width=0.5)
            grid_lines3.add(line)
        for x in range(-3, 4):
            line = Line(axes.c2p(x, -3), axes.c2p(x, 3), color=DARK_GRAY, stroke_width=0.5)
            grid_lines3.add(line)

        unit_square3 = Polygon(
            axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(1, 1), axes.c2p(0, 1),
            fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
        )

        origin3 = axes.c2p(0, 0)
        i_vec3 = Arrow(origin3, axes.c2p(1, 0), color=RED, stroke_width=3, buff=0)
        j_vec3 = Arrow(origin3, axes.c2p(0, 1), color=GREEN, stroke_width=3, buff=0)
        i_label3 = Text("i", font_size=28, color=RED, weight=BOLD).next_to(i_vec3, DOWN, buff=0.12)
        j_label3 = Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(j_vec3, LEFT, buff=0.12)

        self.play(FadeIn(grid_lines3), FadeIn(unit_square3),
                  FadeIn(i_vec3), FadeIn(j_vec3), FadeIn(i_label3), FadeIn(j_label3),
                  run_time=0.5)

        # 剪切变换说明
        shear_title = Text("剪切变换", font=CN, font_size=28, color=ORANGE)
        shear_title.to_edge(UP, buff=0.3)

        shear_matrix_tex = MathTex(
            "H(k) = \\begin{bmatrix} 1 & k \\\\ 0 & 1 \\end{bmatrix}",
            color=ORANGE
        ).scale(0.7).next_to(shear_title, DOWN, buff=0.3)

        # 剪切参数显示
        shear_value = ValueTracker(0)
        shear_display = always_redraw(lambda: MathTex(
            f"k = {shear_value.get_value():.2f}",
            color=WHITE
        ).scale(0.6).to_edge(RIGHT, buff=0.5).shift(UP * 2))

        self.play(FadeIn(shear_title), FadeIn(shear_matrix_tex), run_time=0.8)
        self.play(FadeIn(shear_display), run_time=0.5)

        # 定义剪切变换
        def get_sheared_grid():
            k = shear_value.get_value()
            sheared_lines = VGroup()
            for y in range(-3, 4):
                points = []
                for x in np.arange(-3, 3.1, 0.5):
                    points.append(axes.c2p(x + k * y, y))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                sheared_lines.add(line)
            for x in range(-3, 4):
                points = []
                for y in np.arange(-3, 3.1, 0.5):
                    points.append(axes.c2p(x + k * y, y))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                sheared_lines.add(line)
            return sheared_lines

        def get_sheared_square():
            k = shear_value.get_value()
            return Polygon(
                axes.c2p(0, 0), axes.c2p(1, 0),
                axes.c2p(1 + k, 1), axes.c2p(k, 1),
                fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
            )

        def get_sheared_i():
            k = shear_value.get_value()
            return Arrow(origin3, axes.c2p(1, 0), color=RED, stroke_width=3, buff=0)

        def get_sheared_j():
            k = shear_value.get_value()
            return Arrow(origin3, axes.c2p(k, 1), color=GREEN, stroke_width=3, buff=0)

        def get_sheared_i_label():
            return Text("i", font_size=28, color=RED, weight=BOLD).next_to(axes.c2p(1, 0), DOWN, buff=0.12)

        def get_sheared_j_label():
            k = shear_value.get_value()
            return Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(axes.c2p(k, 1), LEFT, buff=0.12)

        sheared_grid = always_redraw(get_sheared_grid)
        sheared_square = always_redraw(get_sheared_square)
        sheared_i = always_redraw(get_sheared_i)
        sheared_j = always_redraw(get_sheared_j)
        sheared_i_label = always_redraw(get_sheared_i_label)
        sheared_j_label = always_redraw(get_sheared_j_label)

        self.add(sheared_grid, sheared_square, sheared_i, sheared_j,
                 sheared_i_label, sheared_j_label)
        self.remove(grid_lines3, unit_square3, i_vec3, j_vec3, i_label3, j_label3)

        # 动画：连续剪切
        self.play(shear_value.animate.set_value(1), run_time=3, rate_func=smooth)
        self.wait(1)
        self.play(shear_value.animate.set_value(-0.5), run_time=2, rate_func=smooth)
        self.wait(1)
        self.play(shear_value.animate.set_value(0), run_time=2, rate_func=smooth)
        self.wait(1)

        # 清除剪切场景
        self.play(
            *[FadeOut(m) for m in [shear_title, shear_matrix_tex, shear_display,
                                   sheared_grid, sheared_square,
                                   sheared_i, sheared_j,
                                   sheared_i_label, sheared_j_label]],
            run_time=0.8
        )

        # ================================================================
        # 镜06：组合变换
        # ================================================================
        # 重新添加原始网格和正方形
        grid_lines4 = VGroup()
        for y in range(-3, 4):
            line = Line(axes.c2p(-3, y), axes.c2p(3, y), color=DARK_GRAY, stroke_width=0.5)
            grid_lines4.add(line)
        for x in range(-3, 4):
            line = Line(axes.c2p(x, -3), axes.c2p(x, 3), color=DARK_GRAY, stroke_width=0.5)
            grid_lines4.add(line)

        unit_square4 = Polygon(
            axes.c2p(0, 0), axes.c2p(1, 0), axes.c2p(1, 1), axes.c2p(0, 1),
            fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
        )

        origin4 = axes.c2p(0, 0)
        i_vec4 = Arrow(origin4, axes.c2p(1, 0), color=RED, stroke_width=3, buff=0)
        j_vec4 = Arrow(origin4, axes.c2p(0, 1), color=GREEN, stroke_width=3, buff=0)
        i_label4 = Text("i", font_size=28, color=RED, weight=BOLD).next_to(i_vec4, DOWN, buff=0.12)
        j_label4 = Text("j", font_size=28, color=GREEN, weight=BOLD).next_to(j_vec4, LEFT, buff=0.12)

        self.play(FadeIn(grid_lines4), FadeIn(unit_square4),
                  FadeIn(i_vec4), FadeIn(j_vec4), FadeIn(i_label4), FadeIn(j_label4),
                  run_time=0.5)

        # 组合变换说明
        combo_title = Text("组合变换：旋转 + 缩放", font=CN, font_size=28, color=PINK)
        combo_title.to_edge(UP, buff=0.3)

        # 参数
        theta_val = ValueTracker(0)
        scale_val = ValueTracker(1)

        # 使用 Text 替代 MathTex 避免重影
        theta_text = Text("θ = ", font=CN, font_size=20, color=WHITE)
        theta_num = DecimalNumber(0, num_decimal_places=1, font_size=20, color=WHITE)
        theta_deg = Text("°", font=CN, font_size=20, color=WHITE)
        theta_group = VGroup(theta_text, theta_num, theta_deg).arrange(RIGHT, buff=0.05)
        theta_num.add_updater(lambda m: m.set_value(theta_val.get_value()))

        scale_text = Text("s = ", font=CN, font_size=20, color=WHITE)
        scale_num = DecimalNumber(1, num_decimal_places=2, font_size=20, color=WHITE)
        scale_group = VGroup(scale_text, scale_num).arrange(RIGHT, buff=0.05)
        scale_num.add_updater(lambda m: m.set_value(scale_val.get_value()))

        param_display = VGroup(theta_group, scale_group).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        param_display.to_edge(RIGHT, buff=0.5).shift(UP * 2)

        self.play(FadeIn(combo_title), run_time=0.8)
        self.play(FadeIn(param_display), run_time=0.5)

        # 定义组合变换
        def get_combo_grid():
            theta = np.radians(theta_val.get_value())
            s = scale_val.get_value()
            cos_t, sin_t = np.cos(theta), np.sin(theta)

            combo_lines = VGroup()
            for y in range(-3, 4):
                points = []
                for x in np.arange(-3, 3.1, 0.5):
                    new_x = s * (cos_t * x - sin_t * y)
                    new_y = s * (sin_t * x + cos_t * y)
                    points.append(axes.c2p(new_x, new_y))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                combo_lines.add(line)
            for x in range(-3, 4):
                points = []
                for y in np.arange(-3, 3.1, 0.5):
                    new_x = s * (cos_t * x - sin_t * y)
                    new_y = s * (sin_t * x + cos_t * y)
                    points.append(axes.c2p(new_x, new_y))
                line = VMobject()
                line.set_points_smoothly(points)
                line.set_color(DARK_GRAY)
                line.set_stroke(width=0.5)
                combo_lines.add(line)
            return combo_lines

        def get_combo_square():
            theta = np.radians(theta_val.get_value())
            s = scale_val.get_value()
            cos_t, sin_t = np.cos(theta), np.sin(theta)

            points = [
                axes.c2p(0, 0),
                axes.c2p(s * cos_t, s * sin_t),
                axes.c2p(s * (cos_t - sin_t), s * (sin_t + cos_t)),
                axes.c2p(-s * sin_t, s * cos_t),
            ]
            return Polygon(
                *points,
                fill_color=BLUE, fill_opacity=0.3, stroke_color=BLUE, stroke_width=2
            )

        def get_combo_i():
            theta = np.radians(theta_val.get_value())
            s = scale_val.get_value()
            return Arrow(origin4, axes.c2p(s * np.cos(theta), s * np.sin(theta)),
                         color=RED, stroke_width=3, buff=0)

        def get_combo_j():
            theta = np.radians(theta_val.get_value())
            s = scale_val.get_value()
            return Arrow(origin4, axes.c2p(-s * np.sin(theta), s * np.cos(theta)),
                         color=GREEN, stroke_width=3, buff=0)

        combo_grid = always_redraw(get_combo_grid)
        combo_square = always_redraw(get_combo_square)
        combo_i = always_redraw(get_combo_i)
        combo_j = always_redraw(get_combo_j)

        self.add(combo_grid, combo_square, combo_i, combo_j)
        self.remove(grid_lines4, unit_square4, i_vec4, j_vec4, i_label4, j_label4)

        # 动画：同时旋转和缩放
        self.play(theta_val.animate.set_value(45), scale_val.animate.set_value(1.5),
                  run_time=3, rate_func=smooth)
        self.wait(1)
        self.play(theta_val.animate.set_value(90), scale_val.animate.set_value(2),
                  run_time=3, rate_func=smooth)
        self.wait(1)
        self.play(theta_val.animate.set_value(0), scale_val.animate.set_value(1),
                  run_time=3, rate_func=smooth)
        self.wait(1)

        # 清除组合场景（包括坐标系）
        self.play(
            *[FadeOut(m) for m in [axes, combo_title, param_display,
                                   combo_grid, combo_square,
                                   combo_i, combo_j]],
            run_time=0.8
        )

        # ================================================================
        # 镜07：总结
        # ================================================================
        summary_title = Text("矩阵变换可视化总结", font=CN, font_size=32, color=YELLOW)
        summary_title.to_edge(UP, buff=0.4)

        # 三种变换对比
        def make_transform_scene(mat, label_text, color):
            ax = Axes(
                x_range=[-2, 2, 1], y_range=[-2, 2, 1],
                x_length=3, y_length=3,
                axis_config={"stroke_width": 1, "color": DARK_GRAY},
            )

            def small_tp(point):
                x, y = point
                nx = mat[0][0] * x + mat[0][1] * y
                ny = mat[1][0] * x + mat[1][1] * y
                return ax.c2p(nx, ny)

            orig = DashedVMobject(Polygon(
                ax.c2p(0, 0), ax.c2p(1, 0), ax.c2p(1, 1), ax.c2p(0, 1),
                stroke_color=GRAY, stroke_width=1.5, fill_opacity=0,
            ), num_dashes=20)

            trans = Polygon(
                small_tp((0, 0)), small_tp((1, 0)), small_tp((1, 1)), small_tp((0, 1)),
                fill_color=color, fill_opacity=0.3, stroke_color=color, stroke_width=2,
            )

            label = Text(label_text, font=CN, font_size=18, color=color)
            label.next_to(ax, DOWN, buff=0.15)

            mat_display = MathTex(
                f"\\begin{{bmatrix}} {mat[0][0]} & {mat[0][1]} \\\\ {mat[1][0]} & {mat[1][1]} \\end{{bmatrix}}",
                color=color,
            ).scale(0.4).next_to(label, DOWN, buff=0.1)

            return VGroup(ax, orig, trans, label, mat_display)

        # 创建三种变换对比
        rot_scene = make_transform_scene([[0, -1], [1, 0]], "旋转 90°", RED)
        scale_scene = make_transform_scene([[1.5, 0], [0, 1.5]], "缩放 1.5倍", GREEN)
        shear_scene = make_transform_scene([[1, 1], [0, 1]], "水平剪切", ORANGE)

        all_scenes = VGroup(rot_scene, scale_scene, shear_scene).arrange(RIGHT, buff=0.5)
        all_scenes.move_to(ORIGIN)

        self.play(FadeIn(summary_title, run_time=0.5))
        self.play(FadeIn(all_scenes, run_time=1))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

        # ================================================================
        # 镜08：核心概念总结
        # ================================================================
        core1 = VGroup(
            Text("矩阵", font=CN, font_size=28, color=BLUE),
            MathTex("\\leftrightarrow", color=GRAY).scale(0.7),
            Text("空间变换", font=CN, font_size=28, color=BLUE),
        ).arrange(RIGHT, buff=0.2)

        core2 = VGroup(
            Text("参数", font=CN, font_size=28, color=GREEN),
            MathTex("\\leftrightarrow", color=GRAY).scale(0.7),
            Text("连续变化", font=CN, font_size=28, color=GREEN),
        ).arrange(RIGHT, buff=0.2)

        core = VGroup(core1, core2).arrange(DOWN, buff=0.5).move_to(UP * 0.3)

        self.play(FadeIn(core1, shift=UP * 0.3, run_time=1))
        self.wait(1)
        self.play(FadeIn(core2, shift=UP * 0.3, run_time=1))
        self.wait(2)

        end = Text("矩阵变换，让空间动起来！", font=CN, font_size=28, color=YELLOW)
        end.next_to(core, DOWN, buff=0.6)
        self.play(FadeIn(end, shift=UP * 0.2, run_time=1))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.5)


# 运行命令：
# python -m manim render -ql 动画源码/第7期_矩阵变换可视化.py MatrixTransformScene
# python -m manim render -pqh 动画源码/第7期_矩阵变换可视化.py MatrixTransformScene
