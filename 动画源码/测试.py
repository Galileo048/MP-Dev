"""
Manim 动画 - 平抛运动（两镜）
"""
from manim import *

# 配色方案（3b1b 风格）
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


class TestScene(Scene):
    def construct(self):
        self.camera.background_color = BG

        # 九宫格辅助线
        grid_lines = VGroup()
        for x in [-14.2/3, 0, 14.2/3]:
            line = Line(start=[x, -4, 0], end=[x, 4, 0],
                       color=WHITE, stroke_width=0.5, stroke_opacity=0.2)
            grid_lines.add(line)
        for y in [-8/3, 0, 8/3]:
            line = Line(start=[-7.1, y, 0], end=[7.1, y, 0],
                       color=WHITE, stroke_width=0.5, stroke_opacity=0.2)
            grid_lines.add(line)
        center_dot = Dot(ORIGIN, radius=0.05, color=WHITE, fill_opacity=0.3)
        self.add(grid_lines, center_dot)

        # ================================================================
        # 公共：坐标轴
        # ================================================================
        axis_scale = 14.2 / 30
        origin_offset = LEFT * 6 * axis_scale + UP * 6 * axis_scale
        ax_origin = origin_offset

        def create_axes():
            """创建坐标轴"""
            x_axis = Arrow(start=ax_origin, end=ax_origin + RIGHT * 6,
                          color=WHITE, stroke_width=2, buff=0)
            x_label = Text("X(m)", font_size=20, color=WHITE).next_to(x_axis.get_end(), DOWN, buff=0.2)
            y_axis = Arrow(start=ax_origin, end=ax_origin + DOWN * 4,
                          color=WHITE, stroke_width=2, buff=0)
            y_label = Text("Y(m)", font_size=20, color=WHITE).next_to(y_axis.get_end(), LEFT, buff=0.2)
            origin_label = Text("O", font_size=18, color=GRAY).next_to(ax_origin, UL, buff=0.1)

            x_ticks = VGroup()
            for i in range(1, 7):
                x_pos = ax_origin + RIGHT * (i * 2 * axis_scale)
                tick = Line(start=x_pos + UP * 0.1, end=x_pos + DOWN * 0.1,
                           color=WHITE, stroke_width=1)
                num = Text(str(i * 2), font_size=12, color=GRAY).next_to(x_pos, DOWN, buff=0.15)
                x_ticks.add(tick, num)

            y_ticks = VGroup()
            for i in range(1, 5):
                y_pos = ax_origin + DOWN * (i * 2 * axis_scale)
                tick = Line(start=y_pos + LEFT * 0.1, end=y_pos + RIGHT * 0.1,
                           color=WHITE, stroke_width=1)
                num = Text(str(i * 2), font_size=12, color=GRAY).next_to(y_pos, LEFT, buff=0.15)
                y_ticks.add(tick, num)

            return VGroup(x_axis, y_axis, x_label, y_label, origin_label, x_ticks, y_ticks)

        # 显示坐标轴
        axes = create_axes()
        self.play(Create(axes), run_time=1)
        self.wait(0.5)

        # ================================================================
        # 镜01：单球平抛运动
        # ================================================================
        v0_single = 6.0  # 初速度 6 m/s
        g = 9.8
        t_tracker = ValueTracker(0)

        # 小球位置函数
        def get_ball_position():
            t = t_tracker.get_value()
            x = v0_single * t
            y = 0.5 * g * t**2
            return ax_origin + RIGHT * (x * axis_scale) + DOWN * (y * axis_scale)

        ball = always_redraw(lambda: Dot(get_ball_position(), radius=0.12, color=WHITE))

        # 轨迹
        def get_trajectory():
            t = t_tracker.get_value()
            if t < 0.01:
                return VMobject()
            traj_points = []
            for i in range(int(t * 60) + 1):
                ti = i / 60
                x = v0_single * ti
                y = 0.5 * g * ti**2
                traj_points.append(ax_origin + RIGHT * (x * axis_scale) + DOWN * (y * axis_scale))
            traj = VMobject()
            traj.set_points_smoothly(traj_points)
            traj.set_color(BLUE)
            traj.set_stroke(width=2)
            return traj

        trajectory = always_redraw(get_trajectory)

        # 速度矢量
        vel_scale = 0.15

        def get_vx_arrow():
            pos = get_ball_position()
            return Arrow(pos, pos + RIGHT * v0_single * vel_scale, color=RED, stroke_width=3, buff=0)

        def get_vy_arrow():
            t = t_tracker.get_value()
            pos = get_ball_position()
            return Arrow(pos, pos + DOWN * g * t * vel_scale, color=GREEN, stroke_width=3, buff=0)

        def get_v_arrow():
            t = t_tracker.get_value()
            pos = get_ball_position()
            vx = v0_single * vel_scale
            vy = g * t * vel_scale
            return Arrow(pos, pos + RIGHT * vx + DOWN * vy, color=YELLOW, stroke_width=3, buff=0)

        def get_vx_label():
            pos = get_ball_position()
            return Text("vx", font_size=16, color=RED).next_to(pos + RIGHT * v0_single * vel_scale, DOWN, buff=0.1)

        def get_vy_label():
            t = t_tracker.get_value()
            pos = get_ball_position()
            return Text("vy", font_size=16, color=GREEN).next_to(pos + DOWN * g * t * vel_scale, LEFT, buff=0.1)

        def get_v_label():
            t = t_tracker.get_value()
            pos = get_ball_position()
            vx = v0_single * vel_scale
            vy = g * t * vel_scale
            return Text("v", font_size=16, color=YELLOW).next_to(pos + RIGHT * vx + DOWN * vy, UR, buff=0.1)

        def get_parallel_lines():
            t = t_tracker.get_value()
            pos = get_ball_position()
            vx = v0_single * vel_scale
            vy = g * t * vel_scale
            line1 = DashedVMobject(Line(pos + DOWN * vy, pos + RIGHT * vx + DOWN * vy,
                                       color=GRAY, stroke_width=1), num_dashes=8)
            line2 = DashedVMobject(Line(pos + RIGHT * vx, pos + RIGHT * vx + DOWN * vy,
                                       color=GRAY, stroke_width=1), num_dashes=8)
            return VGroup(line1, line2)

        vx_arrow = always_redraw(get_vx_arrow)
        vy_arrow = always_redraw(get_vy_arrow)
        v_arrow = always_redraw(get_v_arrow)
        vx_label = always_redraw(get_vx_label)
        vy_label = always_redraw(get_vy_label)
        v_label = always_redraw(get_v_label)
        parallel_lines = always_redraw(get_parallel_lines)

        # 添加动态对象
        self.add(ball, trajectory, vx_arrow, vy_arrow, v_arrow,
                 vx_label, vy_label, v_label, parallel_lines)

        # 左上角信息面板
        info_title = Text("单球平抛", font=CN, font_size=20, color=YELLOW)
        info_title.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.5)

        vx_text = Text("水平分量 vx = ", font=CN, font_size=16, color=RED)
        vx_num = DecimalNumber(v0_single, num_decimal_places=1, font_size=16, color=RED)
        vx_unit = Text(" m/s", font=CN, font_size=16, color=RED)
        vx_info = VGroup(vx_text, vx_num, vx_unit).arrange(RIGHT, buff=0.05)
        vx_num.add_updater(lambda m: m.set_value(v0_single))

        vy_text = Text("竖直分量 vy = ", font=CN, font_size=16, color=GREEN)
        vy_num = DecimalNumber(0, num_decimal_places=1, font_size=16, color=GREEN)
        vy_unit = Text(" m/s", font=CN, font_size=16, color=GREEN)
        vy_info = VGroup(vy_text, vy_num, vy_unit).arrange(RIGHT, buff=0.05)
        vy_num.add_updater(lambda m: m.set_value(g * t_tracker.get_value()))

        v_text = Text("合速度 v = ", font=CN, font_size=16, color=YELLOW)
        v_num = DecimalNumber(v0_single, num_decimal_places=1, font_size=16, color=YELLOW)
        v_unit = Text(" m/s", font=CN, font_size=16, color=YELLOW)
        v_info = VGroup(v_text, v_num, v_unit).arrange(RIGHT, buff=0.05)
        v_num.add_updater(lambda m: m.set_value(np.sqrt(v0_single**2 + (g * t_tracker.get_value())**2)))

        t_text = Text("时间 t = ", font=CN, font_size=16, color=WHITE)
        t_num = DecimalNumber(0, num_decimal_places=2, font_size=16, color=WHITE)
        t_unit = Text(" s", font=CN, font_size=16, color=WHITE)
        t_info = VGroup(t_text, t_num, t_unit).arrange(RIGHT, buff=0.05)
        t_num.add_updater(lambda m: m.set_value(t_tracker.get_value()))

        info_panel = VGroup(info_title, vx_info, vy_info, v_info, t_info).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        info_panel.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.5)
        self.play(FadeIn(info_panel), run_time=0.5)

        # 动画：单球平抛
        self.play(t_tracker.animate.set_value(1.5), run_time=4, rate_func=linear)
        self.wait(1)

        # 清除镜头01的动态元素（保留坐标轴）
        self.play(
            *[FadeOut(m) for m in [ball, trajectory, vx_arrow, vy_arrow, v_arrow,
                                    vx_label, vy_label, v_label, parallel_lines, info_panel]],
            run_time=0.8
        )

        # ================================================================
        # 镜02：五球平抛运动对比
        # ================================================================
        velocities = [1, 3, 6, 5, 7]  # m/s
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE]
        names = ["v₁=1", "v₂=3", "v₃=6", "v₄=5", "v₅=7"]

        t_tracker2 = ValueTracker(0)

        # 创建五个小球
        balls = VGroup()
        trajectories = VGroup()

        for v0, color in zip(velocities, colors):
            def make_ball_pos(v=v0):
                def ball_pos():
                    t = t_tracker2.get_value()
                    x = v * t
                    y = 0.5 * g * t**2
                    return ax_origin + RIGHT * (x * axis_scale) + DOWN * (y * axis_scale)
                return ball_pos

            ball = always_redraw(lambda pos=make_ball_pos(v0): Dot(pos(), radius=0.1, color=color))
            balls.add(ball)

            def make_traj(v=v0, c=color):
                def traj():
                    t = t_tracker2.get_value()
                    if t < 0.01:
                        return VMobject()
                    traj_points = []
                    for j in range(int(t * 60) + 1):
                        ti = j / 60
                        x = v * ti
                        y = 0.5 * g * ti**2
                        traj_points.append(ax_origin + RIGHT * (x * axis_scale) + DOWN * (y * axis_scale))
                    line = VMobject()
                    line.set_points_smoothly(traj_points)
                    line.set_color(c)
                    line.set_stroke(width=2)
                    return line
                return traj

            traj = always_redraw(make_traj(v0, color))
            trajectories.add(traj)

        self.add(*balls, *trajectories)

        # 左上角信息面板
        info_title2 = Text("五球平抛对比", font=CN, font_size=20, color=YELLOW)
        info_title2.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.5)

        velocity_infos = VGroup()
        for v0, color, name in zip(velocities, colors, names):
            v_text = Text(f"{name} = ", font=CN, font_size=16, color=color)
            v_num = DecimalNumber(v0, num_decimal_places=0, font_size=16, color=color)
            v_unit = Text(" m/s", font=CN, font_size=16, color=color)
            v_info = VGroup(v_text, v_num, v_unit).arrange(RIGHT, buff=0.05)
            velocity_infos.add(v_info)

        velocity_infos.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        info_panel2 = VGroup(info_title2, velocity_infos).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        info_panel2.to_edge(UP, buff=0.3).to_edge(LEFT, buff=0.5)
        self.play(FadeIn(info_panel2), run_time=0.5)

        # 动画：五球同时抛出
        self.play(t_tracker2.animate.set_value(1.5), run_time=4, rate_func=linear)
        self.wait(1)

        # 清场
        self.play(*[FadeOut(m) for m in self.mobjects if m not in [grid_lines, center_dot]], run_time=1.5)
