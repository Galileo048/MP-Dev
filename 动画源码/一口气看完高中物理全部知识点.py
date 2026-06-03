"""
一口气看完高中物理全部知识点 - 横屏版 Manim 动画
每个知识点：名字+应用+公式 → 应用消失 → 名字公式缩小左移 → 右侧可视化动画
"""

from manim import *
import numpy as np

# ============================================================
# 横屏配置 (16:9)
# ============================================================
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_width = 16
config.frame_height = 9
config.frame_rate = 30

# ============================================================
# 配色方案
# ============================================================
BG_COLOR = "#1A1A2E"           # 深蓝黑背景
ACCENT_RED = "#E94560"         # 科技红
ACCENT_BLUE = "#00D9FF"        # 电光蓝
ACCENT_GOLD = "#FFD700"        # 金黄
ACCENT_GREEN = "#83C167"       # 绿色
ACCENT_PURPLE = "#7B68EE"      # 紫罗兰
TEXT_WHITE = "#FFFFFF"
TEXT_GRAY = "#B0B0B0"

# ============================================================
# 字体
# ============================================================
CN_FONT = "Microsoft YaHei"


class HighSchoolPhysics(Scene):
    """高中物理全部知识点 - 横屏版"""

    def construct(self):
        """主流程"""
        # 背景
        self.background = Rectangle(
            width=config.frame_width, height=config.frame_height,
            fill_color=BG_COLOR, fill_opacity=1.0, stroke_width=0
        )
        self.add(self.background)

        # 钩子
        self.hook_scene()

        # 7大模块
        self.module_1_mechanics()
        self.module_2_curvilinear_energy()
        self.module_3_momentum()
        self.module_4_electric_field()
        self.module_5_circuit()
        self.module_6_magnetic_field()
        self.module_7_optics_modern()

        # 结尾
        self.ending()

    # ========================================================
    # 工具方法
    # ========================================================

    def get_bg(self):
        """获取背景"""
        return Rectangle(
            width=config.frame_width, height=config.frame_height,
            fill_color=BG_COLOR, fill_opacity=1.0, stroke_width=0
        )

    def show_knowledge_point(self, name: str, application: str, formula: str = None,
                             visualize_func=None):
        """
        知识点展示流程：
        1. 显示名字 + 应用 + 公式
        2. 应用消失
        3. 名字公式缩小并移到左侧
        4. 右侧显示可视化动画
        """
        # ========== 第1步：显示名字 + 应用 + 公式 ==========
        # 名字
        name_text = Text(name, font=CN_FONT, font_size=56, color=ACCENT_RED, weight=BOLD)
        name_text.move_to(UP * 2)

        # 应用
        app_text = Text(application, font=CN_FONT, font_size=32, color=TEXT_WHITE)
        app_text.move_to(ORIGIN)

        # 公式
        formula_tex = None
        if formula:
            formula_tex = MathTex(formula, font_size=56, color=ACCENT_GOLD)
            formula_tex.move_to(DOWN * 2)

        # 显示动画
        self.play(FadeIn(name_text, shift=UP), run_time=0.4)
        self.play(FadeIn(app_text), run_time=0.3)
        if formula_tex:
            self.play(Write(formula_tex), run_time=0.5)
        self.wait(0.8)

        # ========== 第2步：应用消失 ==========
        self.play(FadeOut(app_text), run_time=0.3)

        # ========== 第3步：名字公式缩小并移到左侧 ==========
        # 创建左侧组合
        left_group = VGroup()
        left_group.add(name_text)
        if formula_tex:
            left_group.add(formula_tex)

        # 缩小并移动到左侧
        target_name_size = 36
        target_formula_size = 36

        # 目标位置
        name_target = Text(name, font=CN_FONT, font_size=target_name_size,
                          color=ACCENT_RED, weight=BOLD)
        name_target.move_to(LEFT * 5.5 + UP * 2)

        if formula_tex:
            formula_target = MathTex(formula, font_size=target_formula_size, color=ACCENT_GOLD)
            formula_target.move_to(LEFT * 5.5 + DOWN * 0.5)
        else:
            formula_target = None

        # 变换动画
        if formula_tex:
            self.play(
                Transform(name_text, name_target),
                Transform(formula_tex, formula_target),
                run_time=0.5
            )
        else:
            self.play(Transform(name_text, name_target), run_time=0.5)

        # 分隔线
        divider = Line(UP * 4, DOWN * 4, color=TEXT_GRAY, stroke_width=1)
        divider.move_to(LEFT * 2.5)
        self.play(Create(divider), run_time=0.3)

        # ========== 第4步：右侧可视化动画 ==========
        if visualize_func:
            visualize_func()

        # 停留后清除
        self.wait(0.5)
        self.clear_all()

    def clear_all(self):
        """清除所有内容"""
        self.play(
            *[FadeOut(m) for m in self.mobjects if m != self.background],
            run_time=0.3
        )

    def module_transition(self, num: int, name: str):
        """模块过渡"""
        bg = self.get_bg()
        self.add(bg)

        num_text = Text(f"0{num}", font=CN_FONT, font_size=120,
                       color=ACCENT_RED, weight=BOLD)
        num_text.move_to(LEFT * 3 + UP * 0.5)

        name_text = Text(name, font=CN_FONT, font_size=64,
                        color=TEXT_WHITE, weight=BOLD)
        name_text.move_to(RIGHT * 2 + DOWN * 0.5)

        self.play(FadeIn(num_text, shift=RIGHT), FadeIn(name_text, shift=LEFT), run_time=0.5)
        self.wait(0.5)
        self.play(FadeOut(num_text), FadeOut(name_text), run_time=0.3)

    # ========================================================
    # 钩子场景
    # ========================================================

    def hook_scene(self):
        """开头"""
        bg = self.get_bg()
        self.add(bg)

        title = Text("一口气看完", font=CN_FONT, font_size=80,
                     color=ACCENT_RED, weight=BOLD)
        title.move_to(UP * 2)

        sub = Text("高中物理全部知识点", font=CN_FONT, font_size=56,
                   color=TEXT_WHITE, weight=BOLD)
        sub.move_to(DOWN * 0.5)

        info = Text("7大模块 · 50+核心公式 · 可视化动画", font=CN_FONT,
                   font_size=28, color=ACCENT_BLUE)
        info.move_to(DOWN * 2.5)

        self.play(FadeIn(title, scale=1.3), run_time=0.5)
        self.play(FadeIn(sub, shift=UP), run_time=0.4)
        self.play(FadeIn(info), run_time=0.3)
        self.wait(1)
        self.clear_all()

    # ========================================================
    # 模块1：力学基础
    # ========================================================

    def module_1_mechanics(self):
        """力学基础"""
        self.module_transition(1, "力学基础")

        # 1. 速度
        self.show_knowledge_point(
            "速度", "描述物体运动快慢", r"v = \frac{\Delta x}{\Delta t}",
            self.vis_velocity
        )

        # 2. 加速度
        self.show_knowledge_point(
            "加速度", "速度变化的快慢", r"a = \frac{\Delta v}{\Delta t}",
            self.vis_acceleration
        )

        # 3. 匀变速直线运动
        self.show_knowledge_point(
            "匀变速直线运动", "速度随时间均匀变化", r"v = v_0 + at",
            self.vis_uniform_acceleration
        )

        # 4. 位移公式
        self.show_knowledge_point(
            "位移公式", "匀变速运动位移", r"x = v_0 t + \frac{1}{2}at^2",
            self.vis_displacement
        )

        # 5. 速度位移公式
        self.show_knowledge_point(
            "速度位移公式", "不含时间的运动方程", r"v^2 - v_0^2 = 2ax",
            self.vis_velocity_displacement
        )

        # 6. 牛顿第二定律
        self.show_knowledge_point(
            "牛顿第二定律", "力与加速度的关系", r"F = ma",
            self.vis_newton_second
        )

        # 7. 重力
        self.show_knowledge_point(
            "重力", "地球对物体的吸引力", r"G = mg",
            self.vis_gravity
        )

        # 8. 弹力
        self.show_knowledge_point(
            "弹力", "弹簧的弹力与形变成正比", r"F = kx",
            self.vis_spring
        )

        # 9. 摩擦力
        self.show_knowledge_point(
            "摩擦力", "阻碍相对运动的力", r"f = \mu N",
            self.vis_friction
        )

        # 10. 牛顿第三定律
        self.show_knowledge_point(
            "牛顿第三定律", "作用力与反作用力", r"F_{12} = -F_{21}",
            self.vis_newton_third
        )

    # ========================================================
    # 模块2：曲线运动与能量
    # ========================================================

    def module_2_curvilinear_energy(self):
        """曲线运动与能量"""
        self.module_transition(2, "曲线运动与能量")

        # 1. 平抛运动
        self.show_knowledge_point(
            "平抛运动", "水平匀速 + 竖直自由落体", r"y = \frac{1}{2}gt^2",
            self.vis_projectile
        )

        # 2. 圆周运动
        self.show_knowledge_point(
            "圆周运动", "线速度与角速度", r"v = \omega r",
            self.vis_circular
        )

        # 3. 向心加速度
        self.show_knowledge_point(
            "向心加速度", "指向圆心的加速度", r"a = \frac{v^2}{r}",
            self.vis_centripetal_accel
        )

        # 4. 向心力
        self.show_knowledge_point(
            "向心力", "使物体做圆周运动的力", r"F = m\frac{v^2}{r}",
            self.vis_centripetal_force
        )

        # 5. 功
        self.show_knowledge_point(
            "功", "力与位移的点积", r"W = Fs\cos\theta",
            self.vis_work
        )

        # 6. 动能
        self.show_knowledge_point(
            "动能", "物体由于运动而具有的能量", r"E_k = \frac{1}{2}mv^2",
            self.vis_kinetic_energy
        )

        # 7. 动能定理
        self.show_knowledge_point(
            "动能定理", "合外力做功等于动能变化", r"W_{net} = \Delta E_k",
            self.vis_work_energy
        )

        # 8. 重力势能
        self.show_knowledge_point(
            "重力势能", "物体由于被举高而具有的能量", r"E_p = mgh",
            self.vis_potential_energy
        )

        # 9. 机械能守恒
        self.show_knowledge_point(
            "机械能守恒", "只有重力做功时机械能守恒", r"E_k + E_p = const",
            self.vis_energy_conservation
        )

    # ========================================================
    # 模块3：动量与碰撞
    # ========================================================

    def module_3_momentum(self):
        """动量与碰撞"""
        self.module_transition(3, "动量与碰撞")

        # 1. 动量
        self.show_knowledge_point(
            "动量", "质量与速度的乘积", r"p = mv",
            self.vis_momentum
        )

        # 2. 冲量
        self.show_knowledge_point(
            "冲量", "力与时间的乘积", r"I = Ft",
            self.vis_impulse
        )

        # 3. 动量定理
        self.show_knowledge_point(
            "动量定理", "合外力冲量等于动量变化", r"I = \Delta p",
            self.vis_momentum_theorem
        )

        # 4. 动量守恒
        self.show_knowledge_point(
            "动量守恒定律", "系统不受外力时动量守恒", r"m_1v_1 + m_2v_2 = const",
            self.vis_momentum_conservation
        )

        # 5. 完全弹性碰撞
        self.show_knowledge_point(
            "完全弹性碰撞", "动量守恒 + 动能守恒", r"E_k = const",
            self.vis_elastic_collision
        )

        # 6. 完全非弹性碰撞
        self.show_knowledge_point(
            "完全非弹性碰撞", "碰撞后粘在一起", r"m_1v_1 = (m_1+m_2)v'",
            self.vis_inelastic_collision
        )

    # ========================================================
    # 模块4：电场
    # ========================================================

    def module_4_electric_field(self):
        """电场"""
        self.module_transition(4, "电场")

        # 1. 库仑定律
        self.show_knowledge_point(
            "库仑定律", "两点电荷间的作用力", r"F = k\frac{q_1q_2}{r^2}",
            self.vis_coulomb
        )

        # 2. 电场强度
        self.show_knowledge_point(
            "电场强度", "描述电场强弱", r"E = \frac{F}{q}",
            self.vis_electric_field
        )

        # 3. 电势
        self.show_knowledge_point(
            "电势", "电势能与电荷量之比", r"\varphi = \frac{E_p}{q}",
            self.vis_potential
        )

        # 4. 电势能
        self.show_knowledge_point(
            "电势能", "电荷在电场中具有的势能", r"E_p = q\varphi",
            self.vis_electric_potential_energy
        )

        # 5. 电容器
        self.show_knowledge_point(
            "电容器", "储存电荷的容器", r"C = \frac{Q}{U}",
            self.vis_capacitor
        )

    # ========================================================
    # 模块5：电路
    # ========================================================

    def module_5_circuit(self):
        """电路"""
        self.module_transition(5, "电路")

        # 1. 电流
        self.show_knowledge_point(
            "电流", "电荷的定向移动", r"I = \frac{q}{t}",
            self.vis_current
        )

        # 2. 欧姆定律
        self.show_knowledge_point(
            "欧姆定律", "电流与电压成正比", r"I = \frac{U}{R}",
            self.vis_ohm
        )

        # 3. 电功率
        self.show_knowledge_point(
            "电功率", "电流做功的快慢", r"P = UI",
            self.vis_power
        )

        # 4. 焦耳定律
        self.show_knowledge_point(
            "焦耳定律", "电流产生的热量", r"Q = I^2Rt",
            self.vis_joule
        )

        # 5. 闭合电路欧姆定律
        self.show_knowledge_point(
            "闭合电路欧姆定律", "整个电路的电流", r"I = \frac{E}{R+r}",
            self.vis_closed_circuit
        )

    # ========================================================
    # 模块6：磁场
    # ========================================================

    def module_6_magnetic_field(self):
        """磁场"""
        self.module_transition(6, "磁场")

        # 1. 磁感应强度
        self.show_knowledge_point(
            "磁感应强度", "描述磁场强弱", r"B = \frac{F}{IL}",
            self.vis_magnetic_field_strength
        )

        # 2. 磁通量
        self.show_knowledge_point(
            "磁通量", "穿过面积的磁感线条数", r"\Phi = BS\cos\theta",
            self.vis_magnetic_flux
        )

        # 3. 安培力
        self.show_knowledge_point(
            "安培力", "磁场对通电导线的作用力", r"F = BIL\sin\theta",
            self.vis_ampere_force
        )

        # 4. 洛伦兹力
        self.show_knowledge_point(
            "洛伦兹力", "磁场对运动电荷的作用力", r"f = qvB\sin\theta",
            self.vis_lorentz_force
        )

        # 5. 带电粒子圆周运动
        self.show_knowledge_point(
            "带电粒子圆周运动", "洛伦兹力提供向心力", r"qvB = m\frac{v^2}{r}",
            self.vis_charged_particle
        )

        # 6. 法拉第电磁感应定律
        self.show_knowledge_point(
            "法拉第定律", "感应电动势与磁通量变化率", r"E = n\frac{\Delta\Phi}{\Delta t}",
            self.vis_faraday
        )

    # ========================================================
    # 模块7：光学与近代物理
    # ========================================================

    def module_7_optics_modern(self):
        """光学与近代物理"""
        self.module_transition(7, "光学与近代物理")

        # 1. 光的反射
        self.show_knowledge_point(
            "光的反射", "反射角等于入射角", r"\theta_r = \theta_i",
            self.vis_reflection
        )

        # 2. 光的折射
        self.show_knowledge_point(
            "光的折射", "入射角与折射角的关系", r"n_1\sin\theta_1 = n_2\sin\theta_2",
            self.vis_refraction
        )

        # 3. 全反射
        self.show_knowledge_point(
            "全反射", "光从光密到光疏介质完全反射", r"\sin C = \frac{1}{n}",
            self.vis_total_reflection
        )

        # 4. 双缝干涉
        self.show_knowledge_point(
            "双缝干涉", "两列相干光叠加", r"\Delta x = \frac{L\lambda}{d}",
            self.vis_interference
        )

        # 5. 光电效应
        self.show_knowledge_point(
            "光电效应", "光照射金属逸出电子", r"E_k = h\nu - W_0",
            self.vis_photoelectric
        )

        # 6. 光子能量
        self.show_knowledge_point(
            "光子能量", "光是一份一份的", r"E = h\nu = \frac{hc}{\lambda}",
            self.vis_photon
        )

        # 7. 波粒二象性
        self.show_knowledge_point(
            "波粒二象性", "微观粒子的双重性质", r"\lambda = \frac{h}{p}",
            self.vis_wave_particle
        )

        # 8. 质能方程
        self.show_knowledge_point(
            "质能方程", "质量与能量的关系", r"E = mc^2",
            self.vis_mass_energy
        )

    # ========================================================
    # 可视化动画函数
    # ========================================================

    def vis_velocity(self):
        """速度可视化：小球匀速运动"""
        # 坐标轴
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 5, 1],
                   x_length=6, y_length=3, tips=False,
                   axis_config={"color": TEXT_GRAY})
        axes.move_to(RIGHT * 4 + DOWN * 1)
        self.play(Create(axes), run_time=0.3)

        # 运动的小球
        ball = Dot(color=ACCENT_BLUE, radius=0.2)
        ball.move_to(axes.c2p(0, 2.5))

        # 速度箭头
        v_arrow = Arrow(ball.get_center(), ball.get_center() + RIGHT * 1.5,
                       color=ACCENT_GREEN, stroke_width=3, buff=0)
        v_label = MathTex(r"v", font_size=28, color=ACCENT_GREEN)
        v_label.next_to(v_arrow, UP)

        self.add(ball, v_arrow, v_label)

        # 动画：匀速运动
        self.play(
            ball.animate.move_to(axes.c2p(8, 2.5)),
            v_arrow.animate.shift(RIGHT * 8),
            v_label.animate.shift(RIGHT * 8),
            run_time=2, rate_func=linear
        )

    def vis_acceleration(self):
        """加速度可视化：小球加速运动"""
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 8, 2],
                   x_length=5, y_length=3.5, tips=False,
                   axis_config={"color": TEXT_GRAY})
        axes.move_to(RIGHT * 4.5 + DOWN * 1)
        self.play(Create(axes), run_time=0.3)

        # v-t 曲线（匀加速）
        curve = axes.plot(lambda t: 2*t, x_range=[0, 4], color=ACCENT_BLUE)
        self.play(Create(curve), run_time=0.8)

        # 动点
        dot = Dot(color=ACCENT_RED, radius=0.15)
        dot.move_to(axes.c2p(0, 0))
        self.add(dot)

        t = ValueTracker(0)
        def update_dot(d):
            x = t.get_value()
            if x <= 4:
                d.move_to(axes.c2p(x, 2*x))

        dot.add_updater(update_dot)
        self.play(t.animate.set_value(4), run_time=2, rate_func=linear)
        dot.remove_updater(update_dot)

        # 标注
        slope = Text("斜率 = a = 2 m/s²", font=CN_FONT, font_size=24, color=ACCENT_GOLD)
        slope.move_to(RIGHT * 4.5 + DOWN * 3.5)
        self.play(FadeIn(slope), run_time=0.3)

    def vis_uniform_acceleration(self):
        """匀变速直线运动：小球加速下滑"""
        # 斜面
        slope = Line(LEFT * 3 + UP * 2, RIGHT * 3 + DOWN * 2,
                    color=TEXT_GRAY, stroke_width=3)
        slope.move_to(RIGHT * 4 + DOWN * 0.5)
        self.play(Create(slope), run_time=0.3)

        # 小球
        ball = Dot(color=ACCENT_RED, radius=0.25)
        ball.move_to(LEFT * 2.5 + UP * 1.5 + RIGHT * 4)

        # 速度箭头
        v_arrow = Arrow(ball.get_center(), ball.get_center() + RIGHT * 0.8,
                       color=ACCENT_BLUE, stroke_width=3, buff=0)

        self.add(ball, v_arrow)

        # 加速下滑
        self.play(
            ball.animate.move_to(RIGHT * 2.5 + DOWN * 1.5 + RIGHT * 4),
            v_arrow.animate.shift(RIGHT * 5 + DOWN * 3).scale(2),
            run_time=2, rate_func=smooth
        )

    def vis_displacement(self):
        """位移公式可视化"""
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 12, 2],
                   x_length=5, y_length=4, tips=False,
                   axis_config={"color": TEXT_GRAY})
        axes.move_to(RIGHT * 4.5 + DOWN * 1)
        self.play(Create(axes), run_time=0.3)

        # x-t 曲线（抛物线）
        curve = axes.plot(lambda t: 0.5*2*t**2, x_range=[0, 3.5], color=ACCENT_BLUE)
        self.play(Create(curve), run_time=0.8)

        # 标注
        label = MathTex(r"x = v_0t + \frac{1}{2}at^2", font_size=28, color=ACCENT_GOLD)
        label.move_to(RIGHT * 4.5 + DOWN * 3.5)
        self.play(FadeIn(label), run_time=0.3)

    def vis_velocity_displacement(self):
        """速度位移公式可视化"""
        # 初状态（左侧）
        ball1 = Dot(LEFT * 3 + RIGHT * 4, color=ACCENT_BLUE, radius=0.2)
        v1 = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 1.5 + RIGHT * 4, color=ACCENT_BLUE, stroke_width=3, buff=0)
        v1_label = MathTex(r"v_0", font_size=24, color=ACCENT_BLUE)
        v1_label.next_to(v1, UP)

        # 末状态（右侧，速度更大）
        ball2 = Dot(RIGHT * 2 + RIGHT * 4, color=ACCENT_RED, radius=0.2)
        v2 = Arrow(RIGHT * 2 + RIGHT * 4, RIGHT * 4.5 + RIGHT * 4, color=ACCENT_RED, stroke_width=3, buff=0)
        v2_label = MathTex(r"v", font_size=24, color=ACCENT_RED)
        v2_label.next_to(v2, UP)

        self.play(FadeIn(ball1), Create(v1), FadeIn(v1_label), run_time=0.3)
        self.play(FadeIn(ball2), Create(v2), FadeIn(v2_label), run_time=0.3)

        # 位移箭头（从初位置到末位置）
        disp = Arrow(LEFT * 3 + RIGHT * 4 + DOWN * 1.5, RIGHT * 2 + RIGHT * 4 + DOWN * 1.5,
                    color=ACCENT_GOLD, stroke_width=3, buff=0)
        disp_label = MathTex(r"x", font_size=24, color=ACCENT_GOLD)
        disp_label.next_to(disp, DOWN)

        self.play(Create(disp), FadeIn(disp_label), run_time=0.3)
        self.wait(0.5)

    def vis_newton_second(self):
        """牛顿第二定律：力产生加速度"""
        # 物体
        box = Rectangle(width=1, height=0.8, fill_color=ACCENT_BLUE,
                       fill_opacity=0.8, stroke_width=0)
        box.move_to(LEFT * 3 + RIGHT * 4)

        # 力（向右）
        force = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 1.5 + RIGHT * 4,
                     color=ACCENT_RED, stroke_width=4, buff=0)
        f_label = MathTex(r"F", font_size=28, color=ACCENT_RED)
        f_label.next_to(force, UP)

        # 加速度箭头（同方向，表示加速度）
        acc = Arrow(LEFT * 3 + RIGHT * 4 + DOWN * 1.2, LEFT * 1.5 + RIGHT * 4 + DOWN * 1.2,
                   color=ACCENT_GREEN, stroke_width=3, buff=0)
        a_label = MathTex(r"a", font_size=28, color=ACCENT_GREEN)
        a_label.next_to(acc, DOWN)

        self.play(FadeIn(box), Create(force), FadeIn(f_label), run_time=0.3)
        self.play(Create(acc), FadeIn(a_label), run_time=0.3)

        # 物体在力作用下加速（用 ease_in_quad 表示加速）
        self.play(
            box.animate.shift(RIGHT * 5),
            force.animate.shift(RIGHT * 5),
            f_label.animate.shift(RIGHT * 5),
            acc.animate.shift(RIGHT * 5),
            a_label.animate.shift(RIGHT * 5),
            run_time=1.5, rate_func=rate_functions.ease_in_quad
        )

    def vis_gravity(self):
        """重力：自由落体"""
        # 地面
        ground = Line(LEFT * 3 + RIGHT * 4, RIGHT * 3 + RIGHT * 4,
                     color=TEXT_GRAY, stroke_width=3)
        ground.move_to(DOWN * 2)
        self.play(Create(ground), run_time=0.2)

        # 小球（从高处开始）
        ball = Dot(UP * 2.5 + RIGHT * 4, color=ACCENT_RED, radius=0.25)
        # 重力箭头（向下）
        g_arrow = Arrow(UP * 2.5 + RIGHT * 4, UP * 1 + RIGHT * 4,
                       color=ACCENT_BLUE, stroke_width=3, buff=0)
        g_label = MathTex(r"G = mg", font_size=24, color=ACCENT_BLUE)
        g_label.next_to(g_arrow, RIGHT)

        self.play(FadeIn(ball), Create(g_arrow), FadeIn(g_label), run_time=0.3)

        # 自由落体（加速下落）
        self.play(
            ball.animate.move_to(DOWN * 1.8 + RIGHT * 4),
            g_arrow.animate.shift(DOWN * 4.5),
            g_label.animate.shift(DOWN * 4.5),
            run_time=1.5, rate_func=rate_functions.ease_in_quad
        )

        # 落地效果
        flash = Flash(DOWN * 1.8 + RIGHT * 4, color=ACCENT_GOLD,
                     line_length=0.3, num_lines=8, flash_radius=0.5)
        self.play(flash, run_time=0.3)

    def vis_spring(self):
        """弹簧弹力"""
        # 墙壁（左侧）
        wall = Rectangle(width=0.3, height=1.5, fill_color=TEXT_GRAY,
                        fill_opacity=0.8, stroke_width=0)
        wall.move_to(LEFT * 4 + RIGHT * 4)
        self.play(FadeIn(wall), run_time=0.2)

        # 弹簧（锯齿线）
        spring_points = []
        for i in range(8):
            x = LEFT * 3.5 + RIGHT * 4 + RIGHT * i * 0.4
            if i % 2 == 0:
                y = UP * 0.3
            else:
                y = DOWN * 0.3
            spring_points.append(x + y)

        spring = VMobject(color=ACCENT_BLUE, stroke_width=2)
        spring.set_points_as_corners(spring_points)
        self.play(Create(spring), run_time=0.3)

        # 物块（连接弹簧右端）
        block = Rectangle(width=0.8, height=0.8, fill_color=ACCENT_RED,
                         fill_opacity=0.8, stroke_width=0)
        block.move_to(LEFT * 0.3 + RIGHT * 4)
        self.play(FadeIn(block), run_time=0.2)

        # 压缩弹簧（向左移动）
        self.play(block.animate.shift(LEFT * 2), run_time=0.8, rate_func=smooth)

        # 弹力箭头（向右，恢复方向）
        f_arrow = Arrow(block.get_right(), block.get_right() + RIGHT * 1.5,
                       color=ACCENT_GREEN, stroke_width=3, buff=0)
        f_label = MathTex(r"F = kx", font_size=24, color=ACCENT_GREEN)
        f_label.next_to(f_arrow, UP)
        self.play(Create(f_arrow), FadeIn(f_label), run_time=0.3)

        # 释放弹回（向右）
        self.play(block.animate.shift(RIGHT * 2), run_time=0.5, rate_func=rate_functions.ease_out)

    def vis_friction(self):
        """摩擦力"""
        # 地面
        ground = Line(LEFT * 4 + RIGHT * 4, RIGHT * 4 + RIGHT * 4,
                     color=TEXT_GRAY, stroke_width=3)
        ground.move_to(DOWN * 1)
        self.play(Create(ground), run_time=0.2)

        # 物块
        block = Rectangle(width=1.2, height=0.7, fill_color=ACCENT_BLUE,
                         fill_opacity=0.8, stroke_width=0)
        block.move_to(LEFT * 2 + RIGHT * 4)
        self.play(FadeIn(block), run_time=0.2)

        # 拉力（向右）
        pull = Arrow(LEFT * 2 + RIGHT * 4, RIGHT * 0.5 + RIGHT * 4,
                    color=ACCENT_GREEN, stroke_width=3, buff=0)
        pull_label = MathTex(r"F", font_size=24, color=ACCENT_GREEN)
        pull_label.next_to(pull, UP)
        self.play(Create(pull), FadeIn(pull_label), run_time=0.2)

        # 摩擦力（向左，与运动方向相反）
        friction = Arrow(LEFT * 2 + RIGHT * 4, LEFT * 3.5 + RIGHT * 4,
                        color=ACCENT_RED, stroke_width=3, buff=0)
        friction_label = MathTex(r"f", font_size=24, color=ACCENT_RED)
        friction_label.next_to(friction, UP)
        self.play(Create(friction), FadeIn(friction_label), run_time=0.2)

        # 缓慢移动（拉力克服摩擦力）
        self.play(
            block.animate.shift(RIGHT * 4),
            pull.animate.shift(RIGHT * 4),
            pull_label.animate.shift(RIGHT * 4),
            friction.animate.shift(RIGHT * 4),
            friction_label.animate.shift(RIGHT * 4),
            run_time=2, rate_func=linear
        )

    def vis_newton_third(self):
        """牛顿第三定律：作用力与反作用力"""
        # 两个物体
        box1 = Rectangle(width=0.8, height=0.8, fill_color=ACCENT_BLUE,
                        fill_opacity=0.8, stroke_width=0)
        box1.move_to(LEFT * 1 + RIGHT * 4)
        box1_label = Text("A", font=CN_FONT, font_size=24, color=TEXT_WHITE)
        box1_label.move_to(box1)

        box2 = Rectangle(width=0.8, height=0.8, fill_color=ACCENT_GREEN,
                        fill_opacity=0.8, stroke_width=0)
        box2.move_to(RIGHT * 1 + RIGHT * 4)
        box2_label = Text("B", font=CN_FONT, font_size=24, color=TEXT_WHITE)
        box2_label.move_to(box2)

        self.play(FadeIn(box1), FadeIn(box1_label), FadeIn(box2), FadeIn(box2_label), run_time=0.3)

        # 作用力
        f12 = Arrow(LEFT * 0.5 + RIGHT * 4, RIGHT * 0.5 + RIGHT * 4,
                   color=ACCENT_RED, stroke_width=3, buff=0.1)
        f12_label = MathTex(r"F_{12}", font_size=24, color=ACCENT_RED)
        f12_label.next_to(f12, UP)

        # 反作用力
        f21 = Arrow(RIGHT * 0.5 + RIGHT * 4, LEFT * 0.5 + RIGHT * 4,
                   color=ACCENT_GOLD, stroke_width=3, buff=0.1)
        f21_label = MathTex(r"F_{21}", font_size=24, color=ACCENT_GOLD)
        f21_label.next_to(f21, DOWN)

        self.play(Create(f12), FadeIn(f12_label), Create(f21), FadeIn(f21_label), run_time=0.4)

        # 同时向两边弹开
        self.play(
            box1.animate.shift(LEFT * 2),
            box1_label.animate.shift(LEFT * 2),
            box2.animate.shift(RIGHT * 2),
            box2_label.animate.shift(RIGHT * 2),
            run_time=0.8, rate_func=smooth
        )

    # ========================================================
    # 模块2 可视化
    # ========================================================

    def vis_projectile(self):
        """平抛运动"""
        # 坐标系
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 8, 2],
                   x_length=6, y_length=4, tips=False,
                   axis_config={"color": TEXT_GRAY})
        axes.move_to(RIGHT * 4.5 + DOWN * 0.5)
        self.play(Create(axes), run_time=0.3)

        # 抛物线轨迹
        trajectory = axes.plot(lambda x: 0.4*x**2/8, x_range=[0, 8], color=ACCENT_BLUE)
        self.play(Create(trajectory), run_time=1)

        # 小球沿轨迹运动
        ball = Dot(color=ACCENT_RED, radius=0.15)
        ball.move_to(axes.c2p(0, 0))
        self.add(ball)
        self.play(MoveAlongPath(ball, trajectory), run_time=1.5)

        # 速度分解
        v_x = Arrow(axes.c2p(4, 2), axes.c2p(6, 2), color=ACCENT_GREEN, stroke_width=2, buff=0)
        v_y = Arrow(axes.c2p(4, 2), axes.c2p(4, 4), color=ACCENT_GOLD, stroke_width=2, buff=0)
        self.play(Create(v_x), Create(v_y), run_time=0.3)

    def vis_circular(self):
        """圆周运动"""
        circle = Circle(radius=2, color=TEXT_GRAY, stroke_width=2)
        circle.move_to(RIGHT * 5)
        self.play(Create(circle), run_time=0.3)

        ball = Dot(color=ACCENT_RED, radius=0.2)
        ball.move_to(circle.get_right())

        # 速度箭头
        v_arrow = Arrow(ball.get_center(), ball.get_center() + UP,
                       color=ACCENT_GREEN, stroke_width=3, buff=0)

        self.add(ball, v_arrow)

        # 旋转
        angle = ValueTracker(0)
        def update_all(mob):
            a = angle.get_value()
            pos = circle.get_center() + 2 * np.array([np.cos(a), np.sin(a), 0])
            ball.move_to(pos)
            v_dir = np.array([-np.sin(a), np.cos(a), 0])
            v_arrow.put_start_and_end_on(pos, pos + 1 * v_dir)

        angle.add_updater(update_all)
        self.play(angle.animate.set_value(2 * PI), run_time=2, rate_func=linear)
        angle.remove_updater(update_all)

    def vis_centripetal_accel(self):
        """向心加速度"""
        circle = Circle(radius=2, color=TEXT_GRAY, stroke_width=2)
        circle.move_to(RIGHT * 5)
        self.play(Create(circle), run_time=0.3)

        ball = Dot(color=ACCENT_RED, radius=0.2)
        ball.move_to(circle.get_right())

        # 向心加速度箭头（指向圆心）
        a_arrow = Arrow(circle.get_right(), circle.get_center(),
                       color=ACCENT_BLUE, stroke_width=3, buff=0.2)

        self.add(ball, a_arrow)

        angle = ValueTracker(0)
        def update_all(mob):
            a = angle.get_value()
            pos = circle.get_center() + 2 * np.array([np.cos(a), np.sin(a), 0])
            ball.move_to(pos)
            a_arrow.put_start_and_end_on(pos, circle.get_center())

        angle.add_updater(update_all)
        self.play(angle.animate.set_value(2 * PI), run_time=2, rate_func=linear)
        angle.remove_updater(update_all)

    def vis_centripetal_force(self):
        """向心力"""
        # 圆周
        circle = Circle(radius=2, color=TEXT_GRAY, stroke_width=2)
        circle.move_to(RIGHT * 5)
        self.play(Create(circle), run_time=0.3)

        ball = Dot(color=ACCENT_RED, radius=0.25)
        ball.move_to(circle.get_right())

        # 向心力箭头
        f_arrow = Arrow(circle.get_right(), circle.get_center(),
                       color=ACCENT_RED, stroke_width=4, buff=0.2)

        self.add(ball, f_arrow)

        angle = ValueTracker(0)
        def update_all(mob):
            a = angle.get_value()
            pos = circle.get_center() + 2 * np.array([np.cos(a), np.sin(a), 0])
            ball.move_to(pos)
            f_arrow.put_start_and_end_on(pos, circle.get_center())

        angle.add_updater(update_all)
        self.play(angle.animate.set_value(2 * PI), run_time=2, rate_func=linear)
        angle.remove_updater(update_all)

    def vis_work(self):
        """功"""
        # 物块
        block = Rectangle(width=0.8, height=0.6, fill_color=ACCENT_BLUE,
                         fill_opacity=0.8, stroke_width=0)
        block.move_to(LEFT * 3 + RIGHT * 4)

        # 力（水平向右）
        force = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 1.5 + RIGHT * 4,
                     color=ACCENT_RED, stroke_width=3, buff=0)
        f_label = MathTex(r"F", font_size=20, color=ACCENT_RED)
        f_label.next_to(force, UP)

        # 位移（水平向右）
        disp = Arrow(LEFT * 3 + RIGHT * 4 + DOWN * 1.5, LEFT * 1.5 + RIGHT * 4 + DOWN * 1.5,
                    color=ACCENT_GOLD, stroke_width=2, buff=0)
        s_label = MathTex(r"s", font_size=20, color=ACCENT_GOLD)
        s_label.next_to(disp, DOWN)

        # 角度（力和位移同方向，θ=0）
        angle_arc = Arc(radius=0.6, start_angle=0, angle=PI/6,
                       color=ACCENT_PURPLE, stroke_width=2)
        angle_arc.move_to(LEFT * 3 + RIGHT * 4)

        self.play(FadeIn(block), Create(force), FadeIn(f_label), run_time=0.3)
        self.play(Create(disp), FadeIn(s_label), Create(angle_arc), run_time=0.3)

        # 动画：力做功（物块移动）
        self.play(
            block.animate.shift(RIGHT * 5),
            force.animate.shift(RIGHT * 5),
            f_label.animate.shift(RIGHT * 5),
            disp.animate.shift(RIGHT * 5),
            s_label.animate.shift(RIGHT * 5),
            angle_arc.animate.shift(RIGHT * 5),
            run_time=1.5, rate_func=linear
        )

    def vis_kinetic_energy(self):
        """动能"""
        # 三个不同速度的小球
        colors = [ACCENT_BLUE, ACCENT_PURPLE, ACCENT_RED]
        balls = VGroup()
        for i in range(3):
            ball = Dot(color=colors[i], radius=0.15 + i*0.05)
            ball.move_to(LEFT * 3 + UP * (i - 1) * 1.2 + RIGHT * 4)
            balls.add(ball)

        self.play(FadeIn(balls), run_time=0.3)

        # 速度箭头（越来越长，表示速度不同）
        arrows = VGroup()
        for i, ball in enumerate(balls):
            arrow = Arrow(ball.get_center(),
                         ball.get_center() + RIGHT * (0.8 + i * 0.6),
                         color=ACCENT_GREEN, stroke_width=2, buff=0)
            arrows.add(arrow)

        self.play(Create(arrows), run_time=0.3)

        # 动能标注（E = 1/2 mv²，速度越快动能越大）
        for i, (ball, arrow) in enumerate(zip(balls, arrows)):
            ke = MathTex(f"E_{i+1}", font_size=22, color=ACCENT_GOLD)
            ke.next_to(arrow, RIGHT)
            self.play(FadeIn(ke), run_time=0.2)

    def vis_work_energy(self):
        """动能定理"""
        # 物块从静止开始加速
        block = Rectangle(width=0.8, height=0.6, fill_color=ACCENT_BLUE,
                         fill_opacity=0.8, stroke_width=0)
        block.move_to(LEFT * 3 + RIGHT * 4)

        # 力
        force = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 1.5 + RIGHT * 4,
                     color=ACCENT_RED, stroke_width=3, buff=0)

        self.play(FadeIn(block), Create(force), run_time=0.3)

        # 加速运动
        self.play(
            block.animate.shift(RIGHT * 6),
            force.animate.shift(RIGHT * 6),
            run_time=2, rate_func=smooth
        )

        # 标注动能变化
        delta_ek = MathTex(r"W_{net} = \Delta E_k", font_size=28, color=ACCENT_GOLD)
        delta_ek.move_to(DOWN * 2 + RIGHT * 4)
        self.play(FadeIn(delta_ek), run_time=0.3)

    def vis_potential_energy(self):
        """重力势能"""
        # 高度标尺
        height_line = Line(DOWN * 2 + RIGHT * 4, UP * 2 + RIGHT * 4,
                          color=TEXT_GRAY, stroke_width=2)
        h_label = MathTex(r"h", font_size=28, color=TEXT_GRAY)
        h_label.next_to(height_line, LEFT)
        self.play(Create(height_line), FadeIn(h_label), run_time=0.2)

        # 小球从高处落下
        ball = Dot(UP * 2 + RIGHT * 4, color=ACCENT_RED, radius=0.2)
        self.play(FadeIn(ball), run_time=0.2)

        # 重力势能条
        pe_bar = Rectangle(width=0.5, height=3, fill_color=ACCENT_GREEN,
                          fill_opacity=0.6, stroke_width=0)
        pe_bar.move_to(RIGHT * 6 + UP * 0.5)
        pe_label = Text("E_p", font=CN_FONT, font_size=20, color=ACCENT_GREEN)
        pe_label.next_to(pe_bar, UP)
        self.play(FadeIn(pe_bar), FadeIn(pe_label), run_time=0.2)

        # 下落
        self.play(ball.animate.move_to(DOWN * 2 + RIGHT * 4), run_time=1, rate_func=smooth)

        # 势能减小
        new_pe_bar = Rectangle(width=0.5, height=0.3, fill_color=ACCENT_GREEN,
                              fill_opacity=0.6, stroke_width=0)
        new_pe_bar.move_to(RIGHT * 6 + DOWN * 1.85)
        self.play(Transform(pe_bar, new_pe_bar), run_time=0.5)

    def vis_energy_conservation(self):
        """机械能守恒 - 单摆"""
        # 悬挂点
        pivot = Dot(UP * 2 + RIGHT * 5, color=TEXT_GRAY, radius=0.1)

        # 摆
        length = 2.5
        theta_max = PI / 4

        bob = Dot(color=ACCENT_RED, radius=0.2)
        bob.move_to(pivot.get_center() + length * np.array([np.sin(theta_max), -np.cos(theta_max), 0]))

        rope = Line(pivot.get_center(), bob.get_center(), color=TEXT_WHITE, stroke_width=2)

        self.play(FadeIn(pivot), FadeIn(bob), Create(rope), run_time=0.3)

        # 动画
        theta = ValueTracker(theta_max)
        def update_bob(mob):
            t = theta.get_value()
            bob.move_to(pivot.get_center() + length * np.array([np.sin(t), -np.cos(t), 0]))
            rope.put_start_and_end_on(pivot.get_center(), bob.get_center())

        theta.add_updater(update_bob)
        self.play(theta.animate.set_value(-theta_max), run_time=1.5, rate_func=smooth)
        self.play(theta.animate.set_value(theta_max), run_time=1.5, rate_func=smooth)
        theta.remove_updater(update_bob)

    # ========================================================
    # 模块3 可视化
    # ========================================================

    def vis_momentum(self):
        """动量"""
        # 两个不同质量的小球
        ball1 = Dot(color=ACCENT_BLUE, radius=0.3)
        ball1.move_to(LEFT * 2 + RIGHT * 4)
        m1_label = MathTex(r"m_1", font_size=20, color=ACCENT_BLUE)
        m1_label.next_to(ball1, DOWN)

        ball2 = Dot(color=ACCENT_RED, radius=0.5)
        ball2.move_to(RIGHT * 1 + RIGHT * 4)
        m2_label = MathTex(r"m_2", font_size=20, color=ACCENT_RED)
        m2_label.next_to(ball2, DOWN)

        self.play(FadeIn(ball1), FadeIn(m1_label), FadeIn(ball2), FadeIn(m2_label), run_time=0.3)

        # 速度箭头（动量 p=mv）
        v1 = Arrow(LEFT * 2 + RIGHT * 4, LEFT * 0.5 + RIGHT * 4, color=ACCENT_GREEN, stroke_width=2, buff=0)
        p1 = MathTex(r"p_1", font_size=20, color=ACCENT_GREEN)
        p1.next_to(v1, UP)

        v2 = Arrow(RIGHT * 1 + RIGHT * 4, RIGHT * 2.5 + RIGHT * 4, color=ACCENT_GOLD, stroke_width=2, buff=0)
        p2 = MathTex(r"p_2", font_size=20, color=ACCENT_GOLD)
        p2.next_to(v2, UP)

        self.play(Create(v1), FadeIn(p1), Create(v2), FadeIn(p2), run_time=0.3)

        # 运动
        self.play(
            ball1.animate.shift(RIGHT * 3),
            ball2.animate.shift(RIGHT * 3),
            run_time=1.5, rate_func=linear
        )

    def vis_impulse(self):
        """冲量"""
        # 物块
        block = Rectangle(width=0.8, height=0.6, fill_color=ACCENT_BLUE,
                         fill_opacity=0.8, stroke_width=0)
        block.move_to(RIGHT * 4)

        # 力
        force = Arrow(RIGHT * 4, RIGHT * 5.5, color=ACCENT_RED, stroke_width=3, buff=0)
        f_label = MathTex(r"F", font_size=24, color=ACCENT_RED)
        f_label.next_to(force, UP)

        # 时间
        t_bar = Rectangle(width=3, height=0.2, fill_color=ACCENT_GOLD,
                         fill_opacity=0.5, stroke_width=0)
        t_bar.move_to(DOWN * 1.5 + RIGHT * 4)
        t_label = MathTex(r"\Delta t", font_size=24, color=ACCENT_GOLD)
        t_label.next_to(t_bar, DOWN)

        self.play(FadeIn(block), Create(force), FadeIn(f_label), run_time=0.3)
        self.play(FadeIn(t_bar), FadeIn(t_label), run_time=0.2)

        # 力作用一段时间
        self.play(force.animate.scale(1.5), run_time=0.5, rate_func=there_and_back)

    def vis_momentum_theorem(self):
        """动量定理"""
        # 物块
        block = Rectangle(width=0.8, height=0.6, fill_color=ACCENT_BLUE,
                         fill_opacity=0.8, stroke_width=0)
        block.move_to(LEFT * 2 + RIGHT * 4)

        # 初速度
        v0 = Arrow(LEFT * 2 + RIGHT * 4, LEFT * 1 + RIGHT * 4, color=ACCENT_GREEN, stroke_width=2, buff=0)
        v0_label = MathTex(r"v_0", font_size=20, color=ACCENT_GREEN)
        v0_label.next_to(v0, UP)

        self.play(FadeIn(block), Create(v0), FadeIn(v0_label), run_time=0.3)

        # 冲量（力×时间）
        impulse = Arrow(LEFT * 2 + RIGHT * 4 + DOWN * 1, LEFT * 0.5 + RIGHT * 4 + DOWN * 1,
                       color=ACCENT_RED, stroke_width=4, buff=0)
        I_label = MathTex(r"I = Ft", font_size=24, color=ACCENT_RED)
        I_label.next_to(impulse, DOWN)

        self.play(Create(impulse), FadeIn(I_label), run_time=0.3)

        # 末速度（更大）
        v1 = Arrow(RIGHT * 2 + RIGHT * 4, RIGHT * 4 + RIGHT * 4, color=ACCENT_BLUE, stroke_width=2, buff=0)
        v1_label = MathTex(r"v'", font_size=20, color=ACCENT_BLUE)
        v1_label.next_to(v1, UP)

        self.play(Create(v1), FadeIn(v1_label), run_time=0.3)

    def vis_momentum_conservation(self):
        """动量守恒"""
        # 两个球
        ball1 = Dot(color=ACCENT_BLUE, radius=0.3)
        ball1.move_to(LEFT * 4 + RIGHT * 4)

        ball2 = Dot(color=ACCENT_RED, radius=0.4)
        ball2.move_to(RIGHT * 4)

        # 初速度（球1向右运动，球2静止）
        v1 = Arrow(LEFT * 4 + RIGHT * 4, LEFT * 2.5 + RIGHT * 4, color=ACCENT_GREEN, stroke_width=2, buff=0)
        v1_label = MathTex(r"v_1", font_size=20, color=ACCENT_GREEN)
        v1_label.next_to(v1, UP)

        self.play(FadeIn(ball1), FadeIn(ball2), Create(v1), FadeIn(v1_label), run_time=0.3)

        # 碰撞
        self.play(ball1.animate.move_to(RIGHT * 4), run_time=0.8)

        # 碰撞效果
        flash = Flash(RIGHT * 4, color=ACCENT_GOLD, line_length=0.3, num_lines=8, flash_radius=0.8)
        self.play(flash, run_time=0.3)

        # 碰后（两个球都向右运动）
        v1_after = Arrow(RIGHT * 4, RIGHT * 5.5, color=ACCENT_BLUE, stroke_width=2, buff=0)
        v1_after_label = MathTex(r"v_1'", font_size=20, color=ACCENT_BLUE)
        v1_after_label.next_to(v1_after, UP)

        v2_after = Arrow(RIGHT * 4, RIGHT * 7, color=ACCENT_PURPLE, stroke_width=3, buff=0)
        v2_after_label = MathTex(r"v_2'", font_size=20, color=ACCENT_PURPLE)
        v2_after_label.next_to(v2_after, UP)

        self.play(
            Create(v1_after), FadeIn(v1_after_label),
            Create(v2_after), FadeIn(v2_after_label),
            run_time=0.3
        )

        # 标注
        eq = MathTex(r"m_1v_1 = m_1v_1' + m_2v_2'", font_size=24, color=ACCENT_GOLD)
        eq.move_to(DOWN * 2 + RIGHT * 4)
        self.play(FadeIn(eq), run_time=0.3)

    def vis_elastic_collision(self):
        """完全弹性碰撞"""
        # 两个等质量球
        ball1 = Dot(color=ACCENT_BLUE, radius=0.3)
        ball1.move_to(LEFT * 3 + RIGHT * 4)

        ball2 = Dot(color=ACCENT_RED, radius=0.3)
        ball2.move_to(RIGHT * 4)

        # 初速度（球1向右，球2静止）
        v1 = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 1.5 + RIGHT * 4, color=ACCENT_GREEN, stroke_width=2, buff=0)
        v1_label = MathTex(r"v_1", font_size=20, color=ACCENT_GREEN)
        v1_label.next_to(v1, UP)

        self.play(FadeIn(ball1), FadeIn(ball2), Create(v1), FadeIn(v1_label), run_time=0.3)

        # 碰撞
        self.play(ball1.animate.move_to(RIGHT * 4), run_time=0.6)
        flash = Flash(RIGHT * 4, color=ACCENT_GOLD, line_length=0.3, num_lines=8, flash_radius=0.5)
        self.play(flash, run_time=0.2)

        # 碰后：球1停下，球2以原速度运动（等质量弹性碰撞）
        self.play(FadeOut(v1), FadeOut(v1_label), run_time=0.1)

        # 球2向右运动
        v2_after = Arrow(RIGHT * 4, RIGHT * 6.5, color=ACCENT_PURPLE, stroke_width=2, buff=0)
        v2_after_label = MathTex(r"v_2'", font_size=20, color=ACCENT_PURPLE)
        v2_after_label.next_to(v2_after, UP)

        self.play(
            Create(v2_after), FadeIn(v2_after_label),
            ball2.animate.move_to(RIGHT * 2.5 + RIGHT * 4),
            run_time=0.8
        )

    def vis_inelastic_collision(self):
        """完全非弹性碰撞"""
        ball1 = Dot(color=ACCENT_BLUE, radius=0.3)
        ball1.move_to(LEFT * 3 + RIGHT * 4)

        ball2 = Dot(color=ACCENT_RED, radius=0.3)
        ball2.move_to(RIGHT * 4)

        # 初速度
        v1 = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 1.5 + RIGHT * 4, color=ACCENT_GREEN, stroke_width=2, buff=0)
        v1_label = MathTex(r"v_1", font_size=20, color=ACCENT_GREEN)
        v1_label.next_to(v1, UP)

        self.play(FadeIn(ball1), FadeIn(ball2), Create(v1), FadeIn(v1_label), run_time=0.3)

        # 碰撞
        self.play(ball1.animate.move_to(RIGHT * 4), run_time=0.6)
        flash = Flash(RIGHT * 4, color=ACCENT_GOLD, line_length=0.3, num_lines=8, flash_radius=0.5)
        self.play(flash, run_time=0.2)

        # 粘在一起（更大的球）
        combined = Dot(color=ACCENT_PURPLE, radius=0.45)
        combined.move_to(RIGHT * 4)
        self.play(FadeOut(ball1), FadeOut(ball2), FadeIn(combined), run_time=0.2)

        # 一起运动（速度变慢，因为质量变大）
        v_after = Arrow(RIGHT * 4, RIGHT * 5.5, color=ACCENT_PURPLE, stroke_width=2, buff=0)
        v_after_label = MathTex(r"v'", font_size=20, color=ACCENT_PURPLE)
        v_after_label.next_to(v_after, UP)

        self.play(
            Create(v_after), FadeIn(v_after_label),
            combined.animate.move_to(RIGHT * 1.5 + RIGHT * 4),
            run_time=1
        )

    # ========================================================
    # 模块4 可视化
    # ========================================================

    def vis_coulomb(self):
        """库仑定律"""
        # 两个正电荷
        q1 = Circle(radius=0.35, fill_color=ACCENT_RED, fill_opacity=1, stroke_width=0)
        q1.move_to(LEFT * 3 + RIGHT * 4)
        q1_label = MathTex(r"+q_1", font_size=22, color=TEXT_WHITE)
        q1_label.move_to(q1)

        q2 = Circle(radius=0.35, fill_color=ACCENT_RED, fill_opacity=1, stroke_width=0)
        q2.move_to(RIGHT * 1 + RIGHT * 4)
        q2_label = MathTex(r"+q_2", font_size=22, color=TEXT_WHITE)
        q2_label.move_to(q2)

        self.play(FadeIn(q1), FadeIn(q1_label), FadeIn(q2), FadeIn(q2_label), run_time=0.3)

        # 库仑力（同种电荷相互排斥）
        f1 = Arrow(LEFT * 3 + RIGHT * 4, LEFT * 4.5 + RIGHT * 4, color=ACCENT_BLUE, stroke_width=3, buff=0)
        f1_label = MathTex(r"F_{21}", font_size=18, color=ACCENT_BLUE)
        f1_label.next_to(f1, UP)

        f2 = Arrow(RIGHT * 1 + RIGHT * 4, RIGHT * 2.5 + RIGHT * 4, color=ACCENT_BLUE, stroke_width=3, buff=0)
        f2_label = MathTex(r"F_{12}", font_size=18, color=ACCENT_BLUE)
        f2_label.next_to(f2, UP)

        self.play(Create(f1), FadeIn(f1_label), Create(f2), FadeIn(f2_label), run_time=0.3)

        # 距离标注
        dist = Arrow(LEFT * 3 + RIGHT * 4 + DOWN * 1.5, RIGHT * 1 + RIGHT * 4 + DOWN * 1.5,
                    color=ACCENT_GOLD, stroke_width=2, buff=0)
        r_label = MathTex(r"r", font_size=24, color=ACCENT_GOLD)
        r_label.next_to(dist, DOWN)

        self.play(Create(dist), FadeIn(r_label), run_time=0.2)

        # 距离增大，力减小
        self.play(
            q2.animate.shift(RIGHT * 2), q2_label.animate.shift(RIGHT * 2),
            run_time=1
        )
        # 力变小（箭头变短）
        new_f2 = Arrow(RIGHT * 1 + RIGHT * 4, RIGHT * 2 + RIGHT * 4, color=ACCENT_BLUE, stroke_width=2, buff=0)
        self.play(Transform(f2, new_f2), run_time=0.5)

    def vis_electric_field(self):
        """电场强度"""
        # 正电荷
        pos_q = Circle(radius=0.25, fill_color=ACCENT_RED, fill_opacity=1, stroke_width=0)
        pos_q.move_to(RIGHT * 5)

        self.play(FadeIn(pos_q), run_time=0.2)

        # 电场线
        for i in range(8):
            angle = i * PI / 4
            line = Arrow(pos_q.get_center(),
                        pos_q.get_center() + 2 * np.array([np.cos(angle), np.sin(angle), 0]),
                        color=ACCENT_GOLD, stroke_width=2, buff=0.3)
            self.play(Create(line), run_time=0.15)

        # 测试电荷
        test_q = Dot(LEFT * 2 + RIGHT * 5, color=ACCENT_BLUE, radius=0.15)
        test_label = MathTex(r"q", font_size=18, color=ACCENT_BLUE)
        test_label.next_to(test_q, DOWN, buff=0.1)
        self.play(FadeIn(test_q), FadeIn(test_label), run_time=0.2)

        # 受力
        force = Arrow(LEFT * 2 + RIGHT * 5, LEFT * 3.5 + RIGHT * 5, color=ACCENT_GREEN, stroke_width=2, buff=0)
        self.play(Create(force), run_time=0.3)

    def vis_potential(self):
        """电势"""
        # 电荷
        charge = Circle(radius=0.3, fill_color=ACCENT_RED, fill_opacity=1, stroke_width=0)
        charge.move_to(RIGHT * 5)
        self.play(FadeIn(charge), run_time=0.2)

        # 等势面（同心圆）
        for i in range(4):
            r = 0.8 + i * 0.6
            circle = Circle(radius=r, color=ACCENT_BLUE, stroke_width=1, stroke_opacity=0.5)
            circle.move_to(RIGHT * 5)
            self.play(Create(circle), run_time=0.2)

        # 标注
        label = MathTex(r"\varphi = \frac{kQ}{r}", font_size=24, color=ACCENT_GOLD)
        label.move_to(DOWN * 2 + RIGHT * 5)
        self.play(FadeIn(label), run_time=0.2)

    def vis_electric_potential_energy(self):
        """电势能"""
        # 电荷在电场中移动
        charge = Dot(LEFT * 2 + RIGHT * 5, color=ACCENT_BLUE, radius=0.2)
        self.play(FadeIn(charge), run_time=0.2)

        # 高电势 → 低电势
        high = Text("高电势", font=CN_FONT, font_size=20, color=ACCENT_RED)
        high.move_to(LEFT * 2 + RIGHT * 5 + UP * 1.5)
        low = Text("低电势", font=CN_FONT, font_size=20, color=ACCENT_BLUE)
        low.move_to(RIGHT * 2 + RIGHT * 5 + UP * 1.5)

        self.play(FadeIn(high), FadeIn(low), run_time=0.2)

        # 电荷移动
        self.play(charge.animate.move_to(RIGHT * 2 + RIGHT * 5), run_time=1.5, rate_func=linear)

        # 电势能变化
        arrow_down = Arrow(RIGHT * 5 + DOWN * 0.5, RIGHT * 5 + DOWN * 2, color=ACCENT_GREEN, stroke_width=2, buff=0)
        ep_label = MathTex(r"E_p \downarrow", font_size=24, color=ACCENT_GREEN)
        ep_label.next_to(arrow_down, RIGHT)
        self.play(Create(arrow_down), FadeIn(ep_label), run_time=0.3)

    def vis_capacitor(self):
        """电容器"""
        # 平行板
        plate1 = Line(UP * 1.5 + LEFT * 0.3 + RIGHT * 5, DOWN * 1.5 + LEFT * 0.3 + RIGHT * 5,
                     color=ACCENT_RED, stroke_width=4)
        plate2 = Line(UP * 1.5 + RIGHT * 0.3 + RIGHT * 5, DOWN * 1.5 + RIGHT * 0.3 + RIGHT * 5,
                     color=ACCENT_BLUE, stroke_width=4)

        plus_label = MathTex(r"+", font_size=28, color=ACCENT_RED)
        plus_label.move_to(LEFT * 0.3 + RIGHT * 5 + UP * 2)
        minus_label = MathTex(r"-", font_size=28, color=ACCENT_BLUE)
        minus_label.move_to(RIGHT * 0.3 + RIGHT * 5 + UP * 2)

        self.play(Create(plate1), Create(plate2), FadeIn(plus_label), FadeIn(minus_label), run_time=0.3)

        # 电场线
        for i in range(3):
            y = (i - 1) * 0.5
            line = Arrow(LEFT * 0.1 + RIGHT * 5 + UP * y, RIGHT * 0.1 + RIGHT * 5 + UP * y,
                        color=ACCENT_GOLD, stroke_width=1, buff=0.1)
            self.play(Create(line), run_time=0.15)

        # 距离标注
        d = MathTex(r"d", font_size=24, color=TEXT_GRAY)
        d.move_to(RIGHT * 5)
        self.play(FadeIn(d), run_time=0.2)

    # ========================================================
    # 模块5 可视化
    # ========================================================

    def vis_current(self):
        """电流"""
        # 导线
        wire = Line(LEFT * 3 + RIGHT * 5, RIGHT * 3 + RIGHT * 5,
                   color=TEXT_WHITE, stroke_width=3)
        self.play(Create(wire), run_time=0.3)

        # 电荷移动
        charges = VGroup()
        for i in range(5):
            q = Dot(color=ACCENT_BLUE, radius=0.08)
            q.move_to(LEFT * 2.5 + RIGHT * i * 0.8 + RIGHT * 5)
            charges.add(q)

        self.play(FadeIn(charges), run_time=0.2)

        # 电流方向箭头
        current = Arrow(LEFT * 2 + RIGHT * 5, RIGHT * 2 + RIGHT * 5,
                       color=ACCENT_RED, stroke_width=3, buff=0.5)
        i_label = MathTex(r"I", font_size=28, color=ACCENT_RED)
        i_label.next_to(current, UP)
        self.play(Create(current), FadeIn(i_label), run_time=0.3)

        # 电荷流动动画
        self.play(charges.animate.shift(RIGHT * 5), run_time=2, rate_func=linear)

    def vis_ohm(self):
        """欧姆定律"""
        # 电路
        battery = VGroup()
        pos_t = Line(UP * 0.4, DOWN * 0.4, color=ACCENT_RED, stroke_width=4)
        neg_t = Line(UP * 0.25, DOWN * 0.25, color=ACCENT_BLUE, stroke_width=4)
        pos_t.shift(LEFT * 0.1)
        neg_t.shift(RIGHT * 0.1)
        battery.add(pos_t, neg_t)
        battery.move_to(LEFT * 2 + RIGHT * 5)

        resistor = Rectangle(width=1, height=0.4, color=ACCENT_GOLD, fill_opacity=0.3, stroke_width=2)
        resistor.move_to(RIGHT * 1 + RIGHT * 5)

        wire_top = Line(battery.get_top(), resistor.get_top(), color=TEXT_WHITE, stroke_width=2)
        wire_bottom = Line(battery.get_bottom(), resistor.get_bottom(), color=TEXT_WHITE, stroke_width=2)

        self.play(Create(battery), Create(resistor), Create(wire_top), Create(wire_bottom), run_time=0.4)

        # 电流
        current = Arrow(battery.get_top() + UP * 0.3, resistor.get_top() + UP * 0.3,
                       color=ACCENT_RED, stroke_width=3, buff=0)
        self.play(Create(current), run_time=0.3)

        # 电压标注
        u_label = MathTex(r"U", font_size=24, color=ACCENT_BLUE)
        u_label.next_to(battery, LEFT)
        r_label = MathTex(r"R", font_size=24, color=ACCENT_GOLD)
        r_label.next_to(resistor, DOWN)

        self.play(FadeIn(u_label), FadeIn(r_label), run_time=0.2)

    def vis_power(self):
        """电功率"""
        # 灯泡
        bulb = Circle(radius=0.4, color=ACCENT_GOLD, stroke_width=2)
        bulb.move_to(RIGHT * 5)
        filament = Cross(bulb, stroke_color=ACCENT_GOLD, stroke_width=1)
        self.play(Create(bulb), Create(filament), run_time=0.3)

        # 发光效果
        glow = Circle(radius=0.6, color=ACCENT_GOLD, fill_opacity=0.2, stroke_width=0)
        glow.move_to(RIGHT * 5)
        self.play(FadeIn(glow), run_time=0.3)

        # 功率标注
        p_label = MathTex(r"P = UI", font_size=28, color=ACCENT_GOLD)
        p_label.move_to(DOWN * 2 + RIGHT * 5)
        self.play(FadeIn(p_label), run_time=0.3)

        # 闪烁
        self.play(glow.animate.scale(1.3).set_opacity(0.4), run_time=0.5, rate_func=there_and_back)

    def vis_joule(self):
        """焦耳定律 - 电阻发热"""
        # 电阻
        resistor = Rectangle(width=1.5, height=0.5, color=ACCENT_RED,
                            fill_opacity=0.5, stroke_width=2)
        resistor.move_to(RIGHT * 5)
        self.play(Create(resistor), run_time=0.3)

        # 热量波纹
        for i in range(3):
            wave = Circle(radius=0.5 + i * 0.3, color=ACCENT_RED,
                         stroke_width=1, stroke_opacity=0.5 - i * 0.15)
            wave.move_to(RIGHT * 5)
            self.play(Create(wave), run_time=0.2)

        # 温度升高
        temp = MathTex(r"Q = I^2Rt", font_size=28, color=ACCENT_GOLD)
        temp.move_to(DOWN * 2 + RIGHT * 5)
        self.play(FadeIn(temp), run_time=0.3)

    def vis_closed_circuit(self):
        """闭合电路"""
        # 电池
        battery = VGroup()
        pos_t = Line(UP * 0.4, DOWN * 0.4, color=ACCENT_RED, stroke_width=4)
        neg_t = Line(UP * 0.25, DOWN * 0.25, color=ACCENT_BLUE, stroke_width=4)
        battery.add(pos_t, neg_t)
        battery.move_to(LEFT * 2 + RIGHT * 5)

        # 电阻
        resistor = Rectangle(width=0.8, height=0.4, color=ACCENT_GOLD,
                            fill_opacity=0.3, stroke_width=2)
        resistor.move_to(RIGHT * 2 + RIGHT * 5)

        # 导线
        wires = VGroup()
        wires.add(Line(battery.get_top(), RIGHT * 2 + RIGHT * 5 + UP * 0.2, color=TEXT_WHITE, stroke_width=2))
        wires.add(Line(resistor.get_top(), RIGHT * 2 + RIGHT * 5 + UP * 0.2, color=TEXT_WHITE, stroke_width=2))
        wires.add(Line(battery.get_bottom(), RIGHT * 2 + RIGHT * 5 + DOWN * 0.2, color=TEXT_WHITE, stroke_width=2))
        wires.add(Line(resistor.get_bottom(), RIGHT * 2 + RIGHT * 5 + DOWN * 0.2, color=TEXT_WHITE, stroke_width=2))

        self.play(Create(battery), Create(resistor), Create(wires), run_time=0.4)

        # 内阻标注
        r_label = MathTex(r"r", font_size=20, color=ACCENT_PURPLE)
        r_label.next_to(battery, DOWN, buff=0.1)
        R_label = MathTex(r"R", font_size=20, color=ACCENT_GOLD)
        R_label.next_to(resistor, DOWN, buff=0.1)

        self.play(FadeIn(r_label), FadeIn(R_label), run_time=0.2)

    # ========================================================
    # 模块6 可视化
    # ========================================================

    def vis_magnetic_field_strength(self):
        """磁感应强度"""
        # 通电导线
        wire = Line(UP * 2 + RIGHT * 5, DOWN * 2 + RIGHT * 5,
                   color=TEXT_WHITE, stroke_width=3)
        self.play(Create(wire), run_time=0.3)

        # 电流方向
        current = Arrow(UP * 2 + RIGHT * 5, UP * 1 + RIGHT * 5,
                       color=ACCENT_RED, stroke_width=3, buff=0)
        self.play(Create(current), run_time=0.2)

        # 磁感线（同心圆）
        for i in range(3):
            r = 0.5 + i * 0.4
            circle = Circle(radius=r, color=ACCENT_BLUE, stroke_width=1)
            circle.move_to(RIGHT * 5)
            self.play(Create(circle), run_time=0.2)

    def vis_magnetic_flux(self):
        """磁通量"""
        # 线圈
        coil = Square(side_length=2, color=ACCENT_GOLD, stroke_width=2)
        coil.move_to(RIGHT * 5)
        self.play(Create(coil), run_time=0.3)

        # 磁感线穿过
        for i in range(5):
            x = LEFT * 0.6 + RIGHT * i * 0.3 + RIGHT * 5
            line = Arrow(UP * 1.5 + x, DOWN * 1.5 + x,
                        color=ACCENT_BLUE, stroke_width=2, buff=0)
            self.play(Create(line), run_time=0.15)

        # 角度
        theta = MathTex(r"\theta", font_size=24, color=ACCENT_PURPLE)
        theta.move_to(RIGHT * 5 + DOWN * 2)
        self.play(FadeIn(theta), run_time=0.2)

    def vis_ampere_force(self):
        """安培力"""
        # 磁场（垂直纸面向里）
        field = Square(side_length=3, fill_color=ACCENT_BLUE, fill_opacity=0.1,
                      stroke_color=ACCENT_BLUE, stroke_width=1)
        field.move_to(RIGHT * 5)
        self.play(Create(field), run_time=0.2)

        # 磁场符号
        for i in range(3):
            for j in range(3):
                x = (i - 1) * 0.8 + RIGHT * 5
                y = (j - 1) * 0.8
                cross = Text("×", font_size=20, color=ACCENT_BLUE)
                cross.move_to(x + y)
                self.add(cross)

        # 通电导线
        wire = Line(UP * 1 + RIGHT * 5, DOWN * 1 + RIGHT * 5,
                   color=TEXT_WHITE, stroke_width=3)
        self.play(Create(wire), run_time=0.2)

        # 安培力箭头
        force = Arrow(RIGHT * 5, RIGHT * 6.5, color=ACCENT_RED, stroke_width=3, buff=0)
        f_label = MathTex(r"F = BIL", font_size=24, color=ACCENT_RED)
        f_label.next_to(force, UP)

        self.play(Create(force), FadeIn(f_label), run_time=0.3)

    def vis_lorentz_force(self):
        """洛伦兹力"""
        # 磁场区域（垂直纸面向里 ×）
        field_area = Square(side_length=3.5, fill_color=ACCENT_BLUE, fill_opacity=0.08,
                           stroke_color=ACCENT_BLUE, stroke_width=1)
        field_area.move_to(RIGHT * 5)
        self.play(Create(field_area), run_time=0.2)

        # 磁场符号
        for i in range(4):
            for j in range(3):
                x = (i - 1.5) * 0.7 + RIGHT * 5
                y = (j - 1) * 0.7
                cross = Text("×", font_size=18, color=ACCENT_BLUE)
                cross.move_to(x + y)
                self.add(cross)

        # 运动正电荷（向右运动）
        charge = Dot(LEFT * 1 + RIGHT * 5, color=ACCENT_RED, radius=0.18)
        q_label = MathTex(r"+q", font_size=18, color=ACCENT_RED)
        q_label.next_to(charge, DOWN, buff=0.15)

        # 速度箭头（向右）
        v_arrow = Arrow(LEFT * 1 + RIGHT * 5, RIGHT * 0.5 + RIGHT * 5,
                       color=ACCENT_GREEN, stroke_width=3, buff=0)
        v_label = MathTex(r"v", font_size=20, color=ACCENT_GREEN)
        v_label.next_to(v_arrow, UP)

        self.play(FadeIn(charge), FadeIn(q_label), Create(v_arrow), FadeIn(v_label), run_time=0.3)

        # 洛伦兹力（向上，根据左手定则：正电荷向右运动，磁场向里，力向上）
        f_arrow = Arrow(LEFT * 1 + RIGHT * 5, LEFT * 1 + UP * 1.5 + RIGHT * 5,
                       color=ACCENT_RED, stroke_width=3, buff=0)
        f_label = MathTex(r"f", font_size=20, color=ACCENT_RED)
        f_label.next_to(f_arrow, RIGHT)

        self.play(Create(f_arrow), FadeIn(f_label), run_time=0.3)

        # 运动轨迹（向上偏转的圆弧）
        arc = Arc(radius=1.5, start_angle=-PI/2, angle=PI/3,
                 color=ACCENT_GOLD, stroke_width=2)
        arc.move_to(LEFT * 1 + RIGHT * 5 + UP * 1.5)
        self.play(Create(arc), run_time=0.5)

    def vis_charged_particle(self):
        """带电粒子圆周运动"""
        # 磁场区域
        field_area = Square(side_length=4, fill_color=ACCENT_BLUE, fill_opacity=0.05,
                           stroke_color=ACCENT_BLUE, stroke_width=1)
        field_area.move_to(RIGHT * 5)
        self.play(Create(field_area), run_time=0.2)

        # 圆周轨迹
        circle = Circle(radius=1.8, color=TEXT_GRAY, stroke_width=2)
        circle.move_to(RIGHT * 5)
        self.play(Create(circle), run_time=0.3)

        # 圆心
        center = Dot(RIGHT * 5, color=TEXT_GRAY, radius=0.08)
        self.add(center)

        # 粒子（从右侧开始）
        particle = Dot(RIGHT * 6.8, color=ACCENT_RED, radius=0.18)

        # 速度箭头（切线方向，向上）
        v_arrow = Arrow(RIGHT * 6.8, RIGHT * 6.8 + UP * 0.8,
                       color=ACCENT_GREEN, stroke_width=2, buff=0)
        v_label = MathTex(r"v", font_size=18, color=ACCENT_GREEN)
        v_label.next_to(v_arrow, RIGHT)

        # 洛伦兹力箭头（指向圆心）
        f_arrow = Arrow(RIGHT * 6.8, RIGHT * 5, color=ACCENT_BLUE, stroke_width=2, buff=0.2)
        f_label = MathTex(r"f", font_size=18, color=ACCENT_BLUE)
        f_label.next_to(f_arrow, DOWN)

        self.add(particle, v_arrow, v_label, f_arrow, f_label)

        # 旋转动画
        angle = ValueTracker(0)
        def update_all(mob):
            a = angle.get_value()
            pos = RIGHT * 5 + 1.8 * np.array([np.cos(a), np.sin(a), 0])
            particle.move_to(pos)
            # 速度方向（切线方向）
            v_dir = np.array([-np.sin(a), np.cos(a), 0])
            v_arrow.put_start_and_end_on(pos, pos + 0.8 * v_dir)
            v_label.next_to(v_arrow.get_end(), RIGHT)
            # 洛伦兹力方向（指向圆心）
            f_arrow.put_start_and_end_on(pos, RIGHT * 5)
            f_label.next_to(f_arrow.get_end(), DOWN)

        angle.add_updater(update_all)
        self.play(angle.animate.set_value(2 * PI), run_time=3, rate_func=linear)
        angle.remove_updater(update_all)

    def vis_faraday(self):
        """法拉第电磁感应"""
        # 线圈
        coil = Square(side_length=1.8, color=ACCENT_GOLD, stroke_width=2)
        coil.move_to(RIGHT * 5)
        self.play(Create(coil), run_time=0.3)

        # 磁铁（N极朝右）
        magnet = VGroup(
            Rectangle(width=0.5, height=1.2, fill_color=ACCENT_RED, fill_opacity=0.8, stroke_width=0),
            Rectangle(width=0.5, height=1.2, fill_color=ACCENT_BLUE, fill_opacity=0.8, stroke_width=0)
        )
        magnet[0].move_to(LEFT * 3 + RIGHT * 5 + UP * 0.6)
        magnet[1].move_to(LEFT * 3 + RIGHT * 5 + DOWN * 0.6)

        n_label = Text("N", font=CN_FONT, font_size=18, color=TEXT_WHITE)
        n_label.move_to(magnet[0])
        s_label = Text("S", font=CN_FONT, font_size=18, color=TEXT_WHITE)
        s_label.move_to(magnet[1])

        self.play(FadeIn(magnet), FadeIn(n_label), FadeIn(s_label), run_time=0.3)

        # 磁铁靠近线圈
        self.play(
            magnet.animate.shift(RIGHT * 1.5),
            n_label.animate.shift(RIGHT * 1.5),
            s_label.animate.shift(RIGHT * 1.5),
            run_time=1
        )

        # 感应电流（在线圈中流动）
        current_circle = Circle(radius=0.7, color=ACCENT_GREEN, stroke_width=3)
        current_circle.move_to(RIGHT * 5)
        # 电流方向箭头
        current_arrow = Arc(radius=0.7, start_angle=PI/4, angle=PI/2,
                           color=ACCENT_GREEN, stroke_width=3)
        current_arrow.move_to(RIGHT * 5)

        self.play(Create(current_circle), Create(current_arrow), run_time=0.4)

        # 标注
        label = MathTex(r"E = -\frac{\Delta \Phi}{\Delta t}", font_size=22, color=ACCENT_PURPLE)
        label.move_to(DOWN * 2.5 + RIGHT * 5)
        self.play(FadeIn(label), run_time=0.3)

    # ========================================================
    # 模块7 可视化
    # ========================================================

    def vis_reflection(self):
        """光的反射"""
        # 镜面
        mirror = Line(LEFT * 3 + RIGHT * 5, RIGHT * 3 + RIGHT * 5,
                     color=TEXT_WHITE, stroke_width=3)
        self.play(Create(mirror), run_time=0.2)

        # 法线
        normal = DashedLine(UP * 2 + RIGHT * 5, DOWN * 2 + RIGHT * 5,
                           color=TEXT_GRAY, stroke_width=1)
        self.play(Create(normal), run_time=0.2)

        # 入射光
        incident = Arrow(LEFT * 2 + UP * 2 + RIGHT * 5, RIGHT * 5,
                        color=ACCENT_BLUE, stroke_width=3, buff=0)
        i_label = Text("入射光", font=CN_FONT, font_size=18, color=ACCENT_BLUE)
        i_label.next_to(incident.get_start(), LEFT)

        self.play(Create(incident), FadeIn(i_label), run_time=0.3)

        # 反射光
        reflected = Arrow(RIGHT * 5, RIGHT * 2 + UP * 2 + RIGHT * 5,
                         color=ACCENT_GREEN, stroke_width=3, buff=0)
        r_label = Text("反射光", font=CN_FONT, font_size=18, color=ACCENT_GREEN)
        r_label.next_to(reflected.get_end(), RIGHT)

        self.play(Create(reflected), FadeIn(r_label), run_time=0.3)

        # 角度
        theta_i = MathTex(r"\theta_i", font_size=20, color=ACCENT_BLUE)
        theta_i.move_to(LEFT * 0.5 + UP * 0.8 + RIGHT * 5)
        theta_r = MathTex(r"\theta_r", font_size=20, color=ACCENT_GREEN)
        theta_r.move_to(RIGHT * 0.5 + UP * 0.8 + RIGHT * 5)

        self.play(FadeIn(theta_i), FadeIn(theta_r), run_time=0.2)

    def vis_refraction(self):
        """光的折射"""
        # 界面（水平线）
        interface = Line(LEFT * 4 + RIGHT * 5, RIGHT * 4 + RIGHT * 5,
                        color=TEXT_WHITE, stroke_width=2)
        self.play(Create(interface), run_time=0.2)

        # 法线（垂直虚线）
        normal = DashedLine(UP * 2.5 + RIGHT * 5, DOWN * 2.5 + RIGHT * 5,
                           color=TEXT_GRAY, stroke_width=1)
        self.play(Create(normal), run_time=0.2)

        # 介质标注
        n1 = Text("n₁（光疏）", font=CN_FONT, font_size=18, color=TEXT_GRAY)
        n1.move_to(UP * 1.8 + LEFT * 2 + RIGHT * 5)
        n2 = Text("n₂（光密）", font=CN_FONT, font_size=18, color=TEXT_GRAY)
        n2.move_to(DOWN * 1.8 + LEFT * 2 + RIGHT * 5)
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.2)

        # 入射光（从左上到原点）
        incident = Arrow(LEFT * 2.5 + UP * 2 + RIGHT * 5, RIGHT * 5,
                        color=ACCENT_BLUE, stroke_width=3, buff=0)
        i_label = MathTex(r"\theta_1", font_size=20, color=ACCENT_BLUE)
        i_label.move_to(LEFT * 0.8 + UP * 0.8 + RIGHT * 5)
        self.play(Create(incident), FadeIn(i_label), run_time=0.3)

        # 折射光（向法线偏折，从原点到右下）
        refracted = Arrow(RIGHT * 5, RIGHT * 1.5 + DOWN * 1.8 + RIGHT * 5,
                         color=ACCENT_GOLD, stroke_width=3, buff=0)
        r_label = MathTex(r"\theta_2", font_size=20, color=ACCENT_GOLD)
        r_label.move_to(RIGHT * 0.5 + DOWN * 0.8 + RIGHT * 5)
        self.play(Create(refracted), FadeIn(r_label), run_time=0.3)

    def vis_total_reflection(self):
        """全反射"""
        # 界面
        interface = Line(LEFT * 4 + RIGHT * 5, RIGHT * 4 + RIGHT * 5,
                        color=TEXT_WHITE, stroke_width=2)
        self.play(Create(interface), run_time=0.2)

        # 法线
        normal = DashedLine(UP * 2.5 + RIGHT * 5, DOWN * 2.5 + RIGHT * 5,
                           color=TEXT_GRAY, stroke_width=1)
        self.play(Create(normal), run_time=0.2)

        # 介质标注
        n1 = Text("光密介质", font=CN_FONT, font_size=18, color=TEXT_GRAY)
        n1.move_to(DOWN * 1.5 + LEFT * 2 + RIGHT * 5)
        n2 = Text("光疏介质", font=CN_FONT, font_size=18, color=TEXT_GRAY)
        n2.move_to(UP * 1.5 + LEFT * 2 + RIGHT * 5)
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.2)

        # 入射光（从光密到光疏，角度逐渐增大）
        angle = ValueTracker(PI/6)
        incident = always_redraw(lambda: Arrow(
            RIGHT * 5 + DOWN * 2 * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0]),
            RIGHT * 5,
            color=ACCENT_BLUE, stroke_width=3, buff=0
        ))

        self.add(incident)
        self.play(angle.animate.set_value(PI/3), run_time=2)

        # 全反射发生（反射光）
        reflected = Arrow(RIGHT * 5, RIGHT * 5 + UP * 2 * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0]),
                         color=ACCENT_RED, stroke_width=3, buff=0)
        self.play(Create(reflected), run_time=0.3)

        # 临界角标注
        c_label = MathTex(r"\sin C = \frac{n_2}{n_1}", font_size=24, color=ACCENT_GOLD)
        c_label.move_to(DOWN * 3.5 + RIGHT * 5)
        self.play(FadeIn(c_label), run_time=0.3)

    def vis_interference(self):
        """双缝干涉"""
        # 光源
        source = Dot(LEFT * 3 + RIGHT * 5, color=ACCENT_GOLD, radius=0.15)
        self.play(FadeIn(source), run_time=0.2)

        # 双缝挡板
        barrier = Rectangle(width=0.15, height=3.5, fill_color=TEXT_GRAY,
                           fill_opacity=0.6, stroke_width=1)
        barrier.move_to(LEFT * 1 + RIGHT * 5)
        self.play(FadeIn(barrier), run_time=0.2)

        # 屏幕
        screen = Line(UP * 2.5 + RIGHT * 3 + RIGHT * 5, DOWN * 2.5 + RIGHT * 3 + RIGHT * 5,
                     color=TEXT_WHITE, stroke_width=1)
        self.play(Create(screen), run_time=0.2)

        # 干涉条纹（明暗相间）
        for i in range(9):
            y = (i - 4) * 0.5
            if i % 2 == 0:  # 明条纹
                stripe = Rectangle(width=0.15, height=0.35, fill_color=ACCENT_GOLD,
                                 fill_opacity=0.9, stroke_width=0)
            else:  # 暗条纹
                stripe = Rectangle(width=0.15, height=0.35, fill_color=TEXT_GRAY,
                                 fill_opacity=0.3, stroke_width=0)
            stripe.move_to(RIGHT * 3 + RIGHT * 5 + UP * y)
            self.play(FadeIn(stripe), run_time=0.08)

        # 公式
        formula = MathTex(r"\Delta x = \frac{L\lambda}{d}", font_size=24, color=ACCENT_PURPLE)
        formula.move_to(DOWN * 3.5 + RIGHT * 5)
        self.play(FadeIn(formula), run_time=0.3)

    def vis_photoelectric(self):
        """光电效应"""
        # 金属板
        metal = Rectangle(width=1.2, height=2.5, fill_color=TEXT_GRAY,
                         fill_opacity=0.6, stroke_width=2)
        metal.move_to(LEFT * 1 + RIGHT * 5)
        metal_label = Text("金属", font=CN_FONT, font_size=16, color=TEXT_GRAY)
        metal_label.next_to(metal, DOWN, buff=0.2)
        self.play(FadeIn(metal), FadeIn(metal_label), run_time=0.2)

        # 光子入射（从左侧来）
        for i in range(3):
            photon = Dot(LEFT * 3.5 + UP * (i - 1) * 0.6 + RIGHT * 5, color=ACCENT_GOLD, radius=0.12)
            photon_label = MathTex(r"h\nu", font_size=14, color=ACCENT_GOLD)
            photon_label.next_to(photon, UP, buff=0.1)
            self.play(FadeIn(photon), FadeIn(photon_label), run_time=0.15)
            self.play(photon.animate.move_to(LEFT * 1 + RIGHT * 5), FadeOut(photon_label), run_time=0.2)
            self.play(FadeOut(photon), run_time=0.05)

        # 闪烁效果
        flash = Flash(LEFT * 1 + RIGHT * 5, color=ACCENT_GOLD, line_length=0.2, num_lines=8, flash_radius=0.5)
        self.play(flash, run_time=0.3)

        # 电子逸出（从金属板向右飞出）
        electrons = VGroup()
        for i in range(4):
            e = Dot(LEFT * 0.4 + UP * (i - 1.5) * 0.5 + RIGHT * 5, color=ACCENT_BLUE, radius=0.1)
            e_label = MathTex(r"e^-", font_size=12, color=ACCENT_BLUE)
            e_label.next_to(e, UP, buff=0.05)
            electrons.add(VGroup(e, e_label))

        self.play(FadeIn(electrons), run_time=0.2)
        self.play(electrons.animate.shift(RIGHT * 3.5), run_time=1.2)

    def vis_photon(self):
        """光子能量"""
        # 波动表示
        wave_axes = Axes(x_range=[0, 10, 1], y_range=[-1, 1, 0.5],
                        x_length=5, y_length=1.5, tips=False,
                        axis_config={"color": TEXT_GRAY})
        wave_axes.move_to(RIGHT * 5 + UP * 1)
        self.play(Create(wave_axes), run_time=0.2)

        # 正弦波
        wave = wave_axes.plot(lambda x: 0.8 * np.sin(2 * PI * x / 3),
                             x_range=[0, 9], color=ACCENT_BLUE)
        self.play(Create(wave), run_time=0.8)

        # 波长标注
        lambda_arrow = Arrow(wave_axes.c2p(0, -1.2), wave_axes.c2p(3, -1.2),
                            color=ACCENT_GOLD, stroke_width=2, buff=0)
        lambda_label = MathTex(r"\lambda", font_size=24, color=ACCENT_GOLD)
        lambda_label.next_to(lambda_arrow, DOWN)

        self.play(Create(lambda_arrow), FadeIn(lambda_label), run_time=0.3)

    def vis_wave_particle(self):
        """波粒二象性"""
        # 左边：波动性
        wave_title = Text("波动性", font=CN_FONT, font_size=20, color=ACCENT_BLUE)
        wave_title.move_to(LEFT * 2 + RIGHT * 5 + UP * 2)
        self.play(FadeIn(wave_title), run_time=0.2)

        wave = VGroup()
        for x in np.arange(-1.5, 1.5, 0.1):
            dot = Dot(color=ACCENT_BLUE, radius=0.03)
            y = 0.3 * np.sin(4 * PI * x)
            dot.move_to(LEFT * 2 + RIGHT * 5 + x * RIGHT + y * UP)
            wave.add(dot)
        self.play(FadeIn(wave), run_time=0.5)

        # 右边：粒子性
        particle_title = Text("粒子性", font=CN_FONT, font_size=20, color=ACCENT_RED)
        particle_title.move_to(RIGHT * 2 + RIGHT * 5 + UP * 2)
        self.play(FadeIn(particle_title), run_time=0.2)

        particles = VGroup()
        for i in range(5):
            p = Dot(RIGHT * 1.5 + RIGHT * 5 + UP * (i - 2) * 0.4, color=ACCENT_RED, radius=0.1)
            particles.add(p)
        self.play(FadeIn(particles), run_time=0.3)

    def vis_mass_energy(self):
        """质能方程"""
        # 太阳/能量爆发
        sun = Circle(radius=0.8, fill_color=ACCENT_GOLD, fill_opacity=0.8, stroke_width=0)
        sun.move_to(RIGHT * 5)
        self.play(FadeIn(sun), run_time=0.3)

        # 光芒
        rays = VGroup()
        for i in range(8):
            angle = i * PI / 4
            ray = Arrow(sun.get_center(),
                       sun.get_center() + 1.5 * np.array([np.cos(angle), np.sin(angle), 0]),
                       color=ACCENT_GOLD, stroke_width=2, buff=0.3)
            rays.add(ray)

        self.play(Create(rays), run_time=0.5)

        # 能量释放
        energy_burst = Circle(radius=1.5, color=ACCENT_GOLD, fill_opacity=0.3, stroke_width=0)
        energy_burst.move_to(RIGHT * 5)
        self.play(FadeIn(energy_burst), run_time=0.3, rate_func=there_and_back)

        # 公式
        formula = MathTex(r"E = mc^2", font_size=36, color=ACCENT_RED)
        formula.move_to(DOWN * 2.5 + RIGHT * 5)
        self.play(Write(formula), run_time=0.5)

    # ========================================================
    # 结尾
    # ========================================================

    def ending(self):
        """结尾"""
        bg = self.get_bg()
        self.add(bg)

        # 中心
        center = Circle(radius=1, fill_color=ACCENT_RED, fill_opacity=1, stroke_width=0)
        center_text = Text("高中物理", font=CN_FONT, font_size=28, color=TEXT_WHITE, weight=BOLD)
        center_text.move_to(center)
        self.play(Create(center), FadeIn(center_text), run_time=0.4)

        # 分支
        modules = ["力学", "能量", "动量", "电场", "电路", "磁场", "光学"]
        angles = np.linspace(0, 2 * PI, len(modules), endpoint=False)

        for module, angle in zip(modules, angles):
            pos = 3.5 * np.array([np.cos(angle), np.sin(angle), 0])
            line = Line(center.get_center(), center.get_center() + pos, color=ACCENT_PURPLE, stroke_width=2)
            node = Circle(radius=0.4, fill_color=ACCENT_BLUE, fill_opacity=1, stroke_width=0)
            node.move_to(center.get_center() + pos)
            text = Text(module, font=CN_FONT, font_size=16, color=TEXT_WHITE)
            text.move_to(center.get_center() + pos)

            self.play(Create(line), FadeIn(node), FadeIn(text), run_time=0.2)

        # 行动号召
        cta = Text("收藏备用 · 转发给同学", font=CN_FONT, font_size=32, color=ACCENT_GOLD)
        cta.move_to(DOWN * 4)
        self.play(FadeIn(cta, shift=UP), run_time=0.4)
        self.play(cta.animate.scale(1.1), rate_func=there_and_back, run_time=0.6)

        self.wait(1)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1)


# ============================================================
# 渲染命令
# ============================================================
# python -m manim render -ql 一口气看完高中物理全部知识点.py HighSchoolPhysics
# python -m manim render -pqh 一口气看完高中物理全部知识点.py HighSchoolPhysics
