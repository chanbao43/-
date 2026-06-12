"""
s域到z域映射 — 教学演示动画
S-Domain to Z-Domain Mapping Visualization
==============================================
基于 3Blue1Brown 同款 Manim Community 动画库
参考：《信号与系统》§6.4 s域与z域的关系

映射公式: z = e^{sT},  s = σ + jω,  z = ρ·e^{jθ}
关键结论:
  ρ = e^{σT}  →  σ < 0 ⇔ ρ < 1 (左半平面→单位圆内)
  θ = ωT      →  ω 线性映射为角度
"""

from manim import *

# ═══════════════════════════════════════════
#  视觉常量配置
# ═══════════════════════════════════════════
BG_COLOR = "#1a1a2e"
S_COLOR = "#4fc3f7"       # s平面主色 (浅蓝)
Z_COLOR = "#00e676"       # z平面主色 (翠绿)
LEFT_COLOR = "#1565c0"    # 左半平面/单位圆内 (深蓝)
RIGHT_COLOR = "#e53935"   # 右半平面/单位圆外 (红色)
BOUNDARY_COLOR = YELLOW   # jω轴/单位圆 (金色)
HIGHLIGHT_COLOR = "#ffab40"  # 高亮强调色 (橙色)
FORMULA_COLOR = WHITE

PLANE_SIZE = 4.5          # 每个平面的边长
S_X_RANGE = (-4.5, 4.5, 1)
S_Y_RANGE = (-4.5, 4.5, 1)
Z_X_RANGE = (-2.2, 2.2, 0.5)
Z_Y_RANGE = (-2.2, 2.2, 0.5)

T_VALUE = 1.0             # 采样周期 T (演示用，取1简化)


class SDomainToZDomain(Scene):
    """
    主教学动画：s域 → z域 的完整映射演示
    分5幕循序渐进，总时长约 4~5 分钟
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 第1幕：两个世界的桥梁 ──
        self.act1_bridge_formula()

        # ── 第2幕：坐标系对比 ──
        self.act2_coordinate_systems()

        # ── 第3幕：点的映射之旅 ──
        self.act3_point_mapping()

        # ── 第4幕：区域映射 ──
        self.act4_region_mapping()

        # ── 第5幕：周期性与多值性 ──
        self.act5_periodicity()

        # ── 谢幕 ──
        self.act_outro()

    # ═══════════════════════════════════════════
    #  第1幕：两个世界的桥梁 (~40s)
    # ═══════════════════════════════════════════
    def act1_bridge_formula(self):
        """引入核心公式 z = e^{sT}，建立两个域的联系"""

        # 标题
        title = Text("s域 → z域 映射", font_size=52, color=WHITE, font="sans-serif")
        subtitle = Text(
            "从连续时间到离散时间的桥梁", font_size=28, color=GRAY
        )
        subtitle.next_to(title, DOWN, buff=0.25)
        group = VGroup(title, subtitle)
        group.move_to(ORIGIN)

        self.play(Write(title), run_time=1.0)
        self.play(FadeIn(subtitle, shift=DOWN * 0.3), run_time=0.8)
        self.wait(0.6)

        # 上移标题，给公式腾空间
        self.play(group.animate.to_edge(UP, buff=0.5), run_time=0.8)

        # 核心桥接公式
        bridge = MathTex(
            r"z = e^{sT}",
            font_size=80,
            color=HIGHLIGHT_COLOR,
        )
        bridge.next_to(group, DOWN, buff=0.8)

        # 两侧说明
        s_label = MathTex(r"s", font_size=64, color=S_COLOR)
        z_label = MathTex(r"z", font_size=64, color=Z_COLOR)

        s_label.next_to(bridge, LEFT, buff=1.5)
        z_label.next_to(bridge, RIGHT, buff=1.5)

        s_desc = Text("连续时间域", font_size=22, color=S_COLOR)
        z_desc = Text("离散时间域", font_size=22, color=Z_COLOR)
        s_desc.next_to(s_label, DOWN, buff=0.2)
        z_desc.next_to(z_label, DOWN, buff=0.2)

        # 动画呈现
        self.play(
            Write(s_label),
            Write(z_label),
            run_time=0.6,
        )
        self.play(
            FadeIn(s_desc, shift=UP * 0.2),
            FadeIn(z_desc, shift=UP * 0.2),
            run_time=0.5,
        )
        self.play(Write(bridge), run_time=1.2)
        self.wait(0.8)

        # 全部收走
        all_elements = VGroup(title, subtitle, bridge, s_label, z_label, s_desc, z_desc)
        self.play(FadeOut(all_elements, shift=UP * 0.5), run_time=1.0)

    # ═══════════════════════════════════════════
    #  第2幕：坐标系对比 (~50s)
    # ═══════════════════════════════════════════
    def act2_coordinate_systems(self):
        """并排展示 s平面(直角坐标) 与 z平面(极坐标)"""

        # 创建两个复数平面
        s_plane = ComplexPlane(
            x_range=S_X_RANGE,
            y_range=S_Y_RANGE,
            x_length=PLANE_SIZE,
            y_length=PLANE_SIZE,
            background_line_style={
                "stroke_color": S_COLOR,
                "stroke_width": 0.6,
                "stroke_opacity": 0.25,
            },
            axis_config={"color": S_COLOR, "stroke_width": 1.5},
        )
        z_plane = ComplexPlane(
            x_range=Z_X_RANGE,
            y_range=Z_Y_RANGE,
            x_length=PLANE_SIZE,
            y_length=PLANE_SIZE,
            background_line_style={
                "stroke_color": Z_COLOR,
                "stroke_width": 0.6,
                "stroke_opacity": 0.25,
            },
            axis_config={"color": Z_COLOR, "stroke_width": 1.5},
        )

        # 并排定位
        s_plane.move_to(LEFT * (PLANE_SIZE / 2 + 0.8))
        z_plane.move_to(RIGHT * (PLANE_SIZE / 2 + 0.8))

        # 标签
        s_plane_label = MathTex(r"s\text{-plane}", font_size=36, color=S_COLOR)
        s_plane_label.next_to(s_plane, UP, buff=0.3)
        z_plane_label = MathTex(r"z\text{-plane}", font_size=36, color=Z_COLOR)
        z_plane_label.next_to(z_plane, UP, buff=0.3)

        # s平面坐标标注
        s_sigma_label = MathTex(r"\sigma", font_size=30, color=S_COLOR)
        s_omega_label = MathTex(r"j\omega", font_size=30, color=S_COLOR)
        s_sigma_label.next_to(s_plane, DOWN, buff=0.3).shift(RIGHT * 2.0)
        s_omega_label.next_to(s_plane, LEFT, buff=0.3).shift(UP * 2.0)

        # z平面单位圆
        unit_circle = Circle(
            radius=z_plane.get_x_unit_size(),
            color=BOUNDARY_COLOR,
            stroke_width=2.5,
        )
        unit_circle.move_to(z_plane.get_origin())
        unit_label = MathTex(r"|z|=1", font_size=26, color=BOUNDARY_COLOR)
        unit_label.next_to(unit_circle, RIGHT, buff=0.15).shift(UP * 0.3)

        # z平面坐标标注
        z_re_label = MathTex(r"\mathrm{Re}", font_size=30, color=Z_COLOR)
        z_im_label = MathTex(r"\mathrm{Im}", font_size=30, color=Z_COLOR)
        z_re_label.next_to(z_plane, DOWN, buff=0.3).shift(RIGHT * 1.0)
        z_im_label.next_to(z_plane, LEFT, buff=0.3).shift(UP * 1.0)

        # 动画
        self.play(
            Create(s_plane),
            Create(z_plane),
            run_time=2.0,
        )
        self.play(
            Write(s_plane_label),
            Write(z_plane_label),
        )

        # z平面加单位圆（强调极坐标特性）
        self.play(
            Create(unit_circle),
            Write(unit_label),
            run_time=1.0,
        )

        # 坐标标签
        self.play(
            Write(s_sigma_label),
            Write(s_omega_label),
            Write(z_re_label),
            Write(z_im_label),
            run_time=1.0,
        )
        self.wait(0.5)

        # 显示坐标形式公式
        s_form = MathTex(
            r"s = \sigma + j\omega",
            font_size=42,
            color=S_COLOR,
        )
        z_form = MathTex(
            r"z = \rho\, e^{j\theta}",
            font_size=42,
            color=Z_COLOR,
        )
        s_form.next_to(s_plane, DOWN, buff=0.8)
        z_form.next_to(z_plane, DOWN, buff=0.8)

        self.play(Write(s_form), Write(z_form), run_time=1.2)
        self.wait(1.0)

        # 保存平面引用供后续使用
        self.s_plane = s_plane
        self.z_plane = z_plane
        self.unit_circle = unit_circle
        self.s_form = s_form
        self.z_form = z_form
        self.s_plane_label = s_plane_label
        self.z_plane_label = z_plane_label

        # 清理标签
        self.play(
            FadeOut(s_sigma_label),
            FadeOut(s_omega_label),
            FadeOut(z_re_label),
            FadeOut(z_im_label),
            FadeOut(unit_label),
            run_time=0.6,
        )

    # ═══════════════════════════════════════════
    #  第3幕：点的映射之旅 (~70s)
    # ═══════════════════════════════════════════
    def act3_point_mapping(self):
        """选取多个代表性点，实时演示从 s平面 到 z平面 的映射"""

        # 显示映射公式
        map_formula = MathTex(
            r"z = e^{sT}",
            r"\quad\Rightarrow\quad",
            r"\rho = e^{\sigma T}",
            r",\;\;",
            r"\theta = \omega T",
            font_size=40,
        )
        map_formula.set_color_by_tex(r"z = e^{sT}", HIGHLIGHT_COLOR)
        map_formula.set_color_by_tex(r"\rho", Z_COLOR)
        map_formula.set_color_by_tex(r"\sigma", S_COLOR)
        map_formula.set_color_by_tex(r"\theta", Z_COLOR)
        map_formula.set_color_by_tex(r"\omega", S_COLOR)
        map_formula.to_edge(DOWN, buff=0.4)

        self.play(Write(map_formula), run_time=1.5)
        self.wait(0.3)

        # 选取代表性采样点（用 T=1 简化）
        # (σ, ω) 对 → z = e^σ · e^{jω}
        test_points = [
            (0.0, 0.0, "原点→z=1"),         # 原点 → z=1
            (-1.0, 0.0, "左半实轴→实轴内部"),  # σ<0, ω=0 → z=e^{-1}≈0.37
            (0.5, 0.0, "右半实轴→实轴外部"),   # σ>0, ω=0 → z=e^{0.5}≈1.65
            (0.0, 1.5, "jω轴→单位圆上"),      # σ=0, ω=1.5 → z=e^{j·1.5}
            (-0.8, 2.0, "左半平面→圆内"),     # 一般点
            (0.6, 0.8, "右半平面→圆外"),       # 一般点
        ]

        for sigma, omega, desc in test_points:
            # s平面上的点
            s_point = self.s_plane.coords_to_point(sigma, omega)
            s_dot = Dot(s_point, color=HIGHLIGHT_COLOR, radius=0.12)
            s_dot.set_z_index(5)

            # z平面上的映射点
            rho = np.exp(sigma * T_VALUE)
            theta = omega * T_VALUE
            z_re = rho * np.cos(theta)
            z_im = rho * np.sin(theta)
            z_point = self.z_plane.coords_to_point(z_re, z_im)
            z_dot = Dot(z_point, color=HIGHLIGHT_COLOR, radius=0.12)
            z_dot.set_z_index(5)

            # 坐标标签
            s_coord = MathTex(
                rf"s=({sigma:.1f},{omega:.1f})",
                font_size=20,
                color=S_COLOR,
            )
            s_coord.next_to(s_dot, UP + RIGHT, buff=0.1)

            z_coord = MathTex(
                rf"z=({z_re:.2f},{z_im:.2f})",
                font_size=20,
                color=Z_COLOR,
            )
            z_coord.next_to(z_dot, UP + RIGHT, buff=0.1)

            # 动画：点出现 + 标签
            self.play(
                GrowFromCenter(s_dot),
                GrowFromCenter(z_dot),
                Write(s_coord),
                Write(z_coord),
                run_time=1.0,
            )
            self.wait(0.5)

            # 渐隐，为下一个点腾空间
            self.play(
                FadeOut(s_dot),
                FadeOut(z_dot),
                FadeOut(s_coord),
                FadeOut(z_coord),
                run_time=0.5,
            )

        self.wait(0.3)
        self.play(FadeOut(map_formula), run_time=0.5)

    # ═══════════════════════════════════════════
    #  第4幕：区域映射 (~80s)
    # ═══════════════════════════════════════════
    def act4_region_mapping(self):
        """彩色区域展示：左半平面→单位圆内，右半平面→单位圆外，jω轴→单位圆"""

        # 推导公式
        derive_title = Text("区域映射关系", font_size=36, color=WHITE)
        derive_title.to_edge(UP, buff=0.4)
        self.play(Write(derive_title), run_time=0.6)

        # 关键推导
        derive_eq = MathTex(
            r"\rho = e^{\sigma T}",
            r"\quad\Rightarrow\quad",
            r"\begin{cases}",
            r"\sigma < 0 \;\Rightarrow\; \rho < 1 & \text{inside unit circle} \\",
            r"\sigma = 0 \;\Rightarrow\; \rho = 1 & \text{on unit circle} \\",
            r"\sigma > 0 \;\Rightarrow\; \rho > 1 & \text{outside unit circle}",
            r"\end{cases}",
            font_size=36,
        )
        derive_eq.next_to(derive_title, DOWN, buff=0.9)
        derive_eq.set_color_by_tex(r"\sigma < 0", LEFT_COLOR)
        derive_eq.set_color_by_tex(r"\sigma = 0", BOUNDARY_COLOR)
        derive_eq.set_color_by_tex(r"\sigma > 0", RIGHT_COLOR)
        derive_eq.set_color_by_tex(r"\rho < 1", LEFT_COLOR)
        derive_eq.set_color_by_tex(r"\rho = 1", BOUNDARY_COLOR)
        derive_eq.set_color_by_tex(r"\rho > 1", RIGHT_COLOR)

        self.play(Write(derive_eq), run_time=2.5)
        self.wait(1.0)

        # 淡出推导，展示图像
        self.play(FadeOut(derive_eq), run_time=0.5)
        self.play(derive_title.animate.to_edge(UP, buff=0.15), run_time=0.5)

        # ── s平面着色 ──
        # 左半平面遮罩 (σ < 0)
        left_rect_s = Rectangle(
            width=self.s_plane.get_x_unit_size() * 4.5,
            height=self.s_plane.get_y_unit_size() * 9.0,
            color=LEFT_COLOR,
            fill_opacity=0.25,
            stroke_width=0,
        )
        left_rect_s.move_to(
            self.s_plane.coords_to_point(-2.25, 0)
        )

        # 右半平面遮罩 (σ > 0)
        right_rect_s = Rectangle(
            width=self.s_plane.get_x_unit_size() * 4.5,
            height=self.s_plane.get_y_unit_size() * 9.0,
            color=RIGHT_COLOR,
            fill_opacity=0.25,
            stroke_width=0,
        )
        right_rect_s.move_to(
            self.s_plane.coords_to_point(2.25, 0)
        )

        # jω轴高亮线
        jw_axis_line = Line(
            self.s_plane.coords_to_point(0, -4.5),
            self.s_plane.coords_to_point(0, 4.5),
            color=BOUNDARY_COLOR,
            stroke_width=4,
        )

        # s平面标签
        s_left_label = MathTex(r"\sigma<0", font_size=28, color=LEFT_COLOR)
        s_left_label.move_to(self.s_plane.coords_to_point(-2.0, 3.5))
        s_right_label = MathTex(r"\sigma>0", font_size=28, color=RIGHT_COLOR)
        s_right_label.move_to(self.s_plane.coords_to_point(2.0, 3.5))
        s_jw_label = MathTex(r"\sigma=0\;(j\omega\text{ axis})", font_size=24, color=BOUNDARY_COLOR)
        s_jw_label.move_to(self.s_plane.coords_to_point(0.8, -3.8))

        # ── z平面着色 ──
        # 单位圆内部填充
        inner_disk = Circle(
            radius=self.z_plane.get_x_unit_size(),
            color=LEFT_COLOR,
            fill_opacity=0.25,
            stroke_width=0,
        )
        inner_disk.move_to(self.z_plane.get_origin())

        # 单位圆外部（用大矩形减去圆的效果 - 用大正方形+圆内白色覆盖）
        outer_bg = Square(
            side_length=PLANE_SIZE + 1,
            color=RIGHT_COLOR,
            fill_opacity=0.15,
            stroke_width=0,
        )
        outer_bg.move_to(self.z_plane.get_origin())

        # z平面标签
        z_inner_label = MathTex(r"|z|<1", font_size=28, color=LEFT_COLOR)
        z_inner_label.move_to(self.z_plane.coords_to_point(0, 0))
        z_outer_label = MathTex(r"|z|>1", font_size=28, color=RIGHT_COLOR)
        z_outer_label.move_to(self.z_plane.coords_to_point(1.5, 1.5))
        z_boundary_label = MathTex(r"|z|=1", font_size=24, color=BOUNDARY_COLOR)
        z_boundary_label.next_to(self.unit_circle, RIGHT, buff=0.12).shift(UP * 0.25)

        # 动画序列
        # 1) s平面着色
        self.play(
            FadeIn(left_rect_s),
            FadeIn(right_rect_s),
            run_time=1.0,
        )
        self.play(Write(s_left_label), Write(s_right_label), run_time=0.6)

        # 2) jω轴高亮
        self.play(Create(jw_axis_line), Write(s_jw_label), run_time=1.0)

        # 3) z平面着色
        self.play(
            FadeIn(outer_bg),
            FadeIn(inner_disk),
            run_time=1.0,
        )
        self.play(
            Write(z_inner_label),
            Write(z_outer_label),
            run_time=0.6,
        )
        self.play(
            self.unit_circle.animate.set_stroke(color=BOUNDARY_COLOR, width=3.5),
            Write(z_boundary_label),
            run_time=1.0,
        )
        self.wait(0.5)

        # 4) 连线强调对应关系
        arrow_left = Arrow(
            self.s_plane.coords_to_point(-2.5, 2.0),
            self.z_plane.coords_to_point(-1.5, 0.5),
            color=LEFT_COLOR,
            stroke_width=2,
            buff=0.3,
        )
        arrow_right = Arrow(
            self.s_plane.coords_to_point(2.5, 2.0),
            self.z_plane.coords_to_point(1.5, 1.2),
            color=RIGHT_COLOR,
            stroke_width=2,
            buff=0.3,
        )
        arrow_jw = Arrow(
            self.s_plane.coords_to_point(2.0, -0.5),
            self.z_plane.coords_to_point(1.8, -0.6),
            color=BOUNDARY_COLOR,
            stroke_width=2,
            buff=0.3,
        )

        self.play(
            GrowArrow(arrow_left),
            GrowArrow(arrow_right),
            GrowArrow(arrow_jw),
            run_time=1.2,
        )
        self.wait(1.0)

        # 清理，保留平面
        self.play(
            FadeOut(derive_title),
            FadeOut(left_rect_s),
            FadeOut(right_rect_s),
            FadeOut(s_left_label),
            FadeOut(s_right_label),
            FadeOut(jw_axis_line),
            FadeOut(s_jw_label),
            FadeOut(outer_bg),
            FadeOut(inner_disk),
            FadeOut(z_inner_label),
            FadeOut(z_outer_label),
            FadeOut(z_boundary_label),
            FadeOut(arrow_left),
            FadeOut(arrow_right),
            FadeOut(arrow_jw),
            run_time=0.8,
        )

    # ═══════════════════════════════════════════
    #  第5幕：周期性与多值性 (~60s)
    # ═══════════════════════════════════════════
    def act5_periodicity(self):
        """展示 z→s 的一对多映射：s平面的水平条带 → 同一个z"""

        title = Text("多值映射：周期性与混叠", font_size=36, color=WHITE)
        title.to_edge(UP, buff=0.3)

        # 公式
        period_formula = MathTex(
            r"s = \frac{1}{T}\ln z",
            r"= \frac{1}{T}\ln\rho",
            r"+ j\frac{\theta + 2m\pi}{T}",
            r",\quad m \in \mathbb{Z}",
            font_size=38,
        )
        period_formula.next_to(title, DOWN, buff=0.6)
        period_formula.set_color_by_tex(r"2m\pi", HIGHLIGHT_COLOR)
        period_formula.set_color_by_tex(r"\mathbb{Z}", HIGHLIGHT_COLOR)

        self.play(Write(title), run_time=0.6)
        self.play(Write(period_formula), run_time=2.0)
        self.wait(0.8)

        # 上半部分淡出，给画面腾空间
        self.play(
            FadeOut(title),
            period_formula.animate.to_edge(UP, buff=0.3).scale(0.7),
            run_time=1.0,
        )

        # 在 s平面上画多个水平条带 (每个高度 2π/T = 2π, 因为 T=1)
        strip_height = 2 * PI * self.s_plane.get_y_unit_size()
        strip_width = 9 * self.s_plane.get_x_unit_size()

        strip_colors = [
            (PURPLE_C, 0.18),
            (TEAL_C, 0.18),
            (ORANGE, 0.18),
            (PINK, 0.18),
            (BLUE_C, 0.18),
        ]

        strips = []
        strip_labels = []
        # 主条带: ω ∈ [-π, π]  (m=0)
        # 上一条: ω ∈ [π, 3π]  (m=1)
        # 下一条: ω ∈ [-3π, -π] (m=-1)

        for i, (color, opacity) in enumerate(strip_colors):
            y_center = (i - 2) * strip_height
            strip = Rectangle(
                width=strip_width,
                height=strip_height,
                color=color,
                fill_opacity=opacity,
                stroke_width=1.5,
            )
            strip.move_to(self.s_plane.coords_to_point(0, (i - 2) * 2 * PI))
            strips.append(strip)

            if i == 2:  # 主条带 m=0
                label = MathTex(r"m=0\;\;", r"\omega\in[-\tfrac{\pi}{T},\tfrac{\pi}{T}]", font_size=22, color=color)
            elif i == 1:
                label = MathTex(r"m=-1", font_size=22, color=color)
            elif i == 3:
                label = MathTex(r"m=+1", font_size=22, color=color)
            else:
                label = MathTex(rf"m={{{i-2:+d}}}", font_size=22, color=color)
            label.move_to(self.s_plane.coords_to_point(-2.8, (i - 2) * 2 * PI))
            strip_labels.append(label)

        # 选取一个 z平面点（例如 z = 0.5 + j0.3）
        z_demo_re, z_demo_im = 0.5, 0.3
        z_demo_point = self.z_plane.coords_to_point(z_demo_re, z_demo_im)
        z_demo_dot = Dot(z_demo_point, color=HIGHLIGHT_COLOR, radius=0.12)
        z_demo_dot.set_z_index(5)

        # 对应的 s平面点 (m=0, 主值)
        rho_demo = np.sqrt(z_demo_re ** 2 + z_demo_im ** 2)
        theta_demo = np.arctan2(z_demo_im, z_demo_re)

        # 在 s平面展示多个对应点
        self.play(FadeIn(z_demo_dot), run_time=0.5)

        s_dots = []
        s_labels_list = []
        for m in range(-2, 3):
            sigma = np.log(rho_demo) / T_VALUE
            omega = (theta_demo + 2 * m * PI) / T_VALUE
            s_pt = self.s_plane.coords_to_point(sigma, omega)
            s_dot = Dot(s_pt, color=HIGHLIGHT_COLOR, radius=0.1)
            s_dot.set_z_index(5)
            s_dots.append(s_dot)
            s_lbl = MathTex(rf"m={m:+d}", font_size=18, color=WHITE)
            s_lbl.next_to(s_dot, RIGHT, buff=0.1)
            s_labels_list.append(s_lbl)

        # 画出条带
        for strip, lbl in zip(strips, strip_labels):
            self.play(
                FadeIn(strip),
                Write(lbl),
                run_time=0.5,
            )

        # 展示：同一个 z → s平面多个点
        for s_dot, s_lbl in zip(s_dots, s_labels_list):
            self.play(
                GrowFromCenter(s_dot),
                Write(s_lbl),
                run_time=0.4,
            )

        # 连线强调
        dashed_lines = []
        for s_dot in s_dots:
            line = DashedLine(
                s_dot.get_center(),
                z_demo_dot.get_center(),
                color=GRAY,
                stroke_width=1,
                dash_length=0.15,
            )
            dashed_lines.append(line)

        self.play(*[Create(l) for l in dashed_lines], run_time=1.5)
        self.wait(1.0)

        # 清理
        cleanup = (
            [period_formula, title, z_demo_dot]
            + s_dots + s_labels_list + dashed_lines + strips + strip_labels
        )
        self.play(FadeOut(VGroup(*cleanup)), run_time=1.0)

    # ═══════════════════════════════════════════
    #  谢幕
    # ═══════════════════════════════════════════
    def act_outro(self):
        """总结映射关系 + 结束画面"""

        # 总结表格（用公式组展示）
        summary = VGroup(
            MathTex(r"z = e^{sT}", font_size=56, color=HIGHLIGHT_COLOR),
            MathTex(
                r"\rho = e^{\sigma T},\qquad \theta = \omega T",
                font_size=40,
                color=WHITE,
            ),
            MathTex(
                r"\sigma < 0 \;\longleftrightarrow\; |z| < 1\quad\text{(stable region)}",
                font_size=36,
                color=LEFT_COLOR,
            ),
            MathTex(
                r"\sigma = 0 \;\longleftrightarrow\; |z| = 1\quad\text{(boundary)}",
                font_size=36,
                color=BOUNDARY_COLOR,
            ),
            MathTex(
                r"\sigma > 0 \;\longleftrightarrow\; |z| > 1\quad\text{(unstable region)}",
                font_size=36,
                color=RIGHT_COLOR,
            ),
        )
        summary.arrange(DOWN, buff=0.45)
        summary.move_to(ORIGIN)

        self.play(
            FadeOut(self.s_form),
            FadeOut(self.z_form),
            FadeOut(self.s_plane_label),
            FadeOut(self.z_plane_label),
            run_time=0.5,
        )

        # 缩小两个平面
        self.play(
            self.s_plane.animate.scale(0.55).to_edge(LEFT, buff=0.8).shift(DOWN * 0.5),
            self.z_plane.animate.scale(0.55).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.5),
            self.unit_circle.animate.scale(0.55),
            run_time=1.2,
        )

        # 逐条展示总结
        for line in summary:
            self.play(Write(line), run_time=0.8)
            self.wait(0.3)

        self.wait(1.5)

        # 结束收场
        thanks = Text("谢谢观看 喵~", font_size=48, color=WHITE)
        thanks.move_to(DOWN * 3.0)

        self.play(
            FadeOut(summary),
            FadeOut(self.s_plane),
            FadeOut(self.z_plane),
            FadeOut(self.unit_circle),
            FadeOut(self.s_form),
            FadeOut(self.z_form),
            FadeOut(self.s_plane_label),
            FadeOut(self.z_plane_label),
            run_time=1.0,
        )
        self.play(Write(thanks), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(thanks), run_time=0.8)


# ═══════════════════════════════════════════
#  核心可视化：坐标系连续变形
#  s平面直角网格 → z平面极坐标网格
# ═══════════════════════════════════════════

class CoordinateTransform(Scene):
    """
    核心可视化：展示 s平面矩形网格 → z平面圆形网格 的连续变形过程

    映射关系 z = e^(sT), T=1:
      - 竖直线 σ=const  →  同心圆 半径 r=e^σ
      - 水平线 ω=const  →  辐角射线 角度 θ=ω
      - jω轴 (σ=0)     →  单位圆 r=1
    """

    def construct(self):
        self.camera.background_color = BG_COLOR

        # === 阶段0: 标题 ===
        title = Text("s域 → z域：坐标变换", font_size=44, color=WHITE)
        title.to_edge(UP, buff=0.3)
        formula = MathTex(r"z = e^{sT}", font_size=48, color=HIGHLIGHT_COLOR)
        formula.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), Write(formula), run_time=1.5)
        self.wait(0.5)

        # === 阶段1: 创建两个平面（并排） ===
        self.setup_planes()

        # 清除标题，给画面腾空间
        self.play(FadeOut(title), FadeOut(formula), run_time=0.5)

        # === 阶段2: 竖直线 → 同心圆 ===
        self.vertical_lines_to_circles()

        # === 阶段3: 水平线 → 辐角射线 ===
        self.horizontal_lines_to_rays()

        # === 阶段4: 完整网格流动 ===
        self.full_grid_flow()

        # === 阶段5: 多值性展示 ===
        self.show_multi_valued()

        # === 收尾 ===
        self.play(
            FadeOut(self.s_plane),
            FadeOut(self.z_plane),
            FadeOut(self.s_plane_label),
            FadeOut(self.z_plane_label),
            run_time=1.0,
        )
        thanks = Text("谢谢观看 喵~", font_size=48, color=WHITE)
        self.play(Write(thanks), run_time=0.8)
        self.wait(1.5)
        self.play(FadeOut(thanks), run_time=0.5)

    # ── 创建两个并排平面 ──
    def setup_planes(self):
        """创建 s平面(左) 和 z平面(右)，并排显示"""

        self.s_plane = ComplexPlane(
            x_range=(-3.5, 2.5, 1),
            y_range=(-4.5, 4.5, 1),
            x_length=5.0,
            y_length=5.0,
            background_line_style={
                "stroke_color": S_COLOR,
                "stroke_width": 0.5,
                "stroke_opacity": 0.2,
            },
            axis_config={"color": S_COLOR, "stroke_width": 1.5},
        )
        self.z_plane = ComplexPlane(
            x_range=(-2.5, 2.5, 0.5),
            y_range=(-2.5, 2.5, 0.5),
            x_length=5.0,
            y_length=5.0,
            background_line_style={
                "stroke_color": Z_COLOR,
                "stroke_width": 0.5,
                "stroke_opacity": 0.2,
            },
            axis_config={"color": Z_COLOR, "stroke_width": 1.5},
        )

        # 并排定位
        self.s_plane.move_to(LEFT * 3.3)
        self.z_plane.move_to(RIGHT * 3.3)

        # 单位圆
        self.unit_circle = Circle(
            radius=self.z_plane.get_x_unit_size(),
            color=BOUNDARY_COLOR,
            stroke_width=2.5,
        )
        self.unit_circle.move_to(self.z_plane.get_origin())

        # 标签
        self.s_plane_label = MathTex(r"s\text{-plane}", font_size=32, color=S_COLOR)
        self.s_plane_label.next_to(self.s_plane, UP, buff=0.2)
        self.z_plane_label = MathTex(r"z\text{-plane}", font_size=32, color=Z_COLOR)
        self.z_plane_label.next_to(self.z_plane, UP, buff=0.2)

        # 坐标轴公式
        s_form = MathTex(r"s = \sigma + j\omega", font_size=30, color=S_COLOR)
        s_form.next_to(self.s_plane, DOWN, buff=0.4)
        z_form = MathTex(r"z = \rho\, e^{j\theta}", font_size=30, color=Z_COLOR)
        z_form.next_to(self.z_plane, DOWN, buff=0.4)

        # 动画
        self.play(
            Create(self.s_plane),
            Create(self.z_plane),
            run_time=2.0,
        )
        self.play(
            Write(self.s_plane_label),
            Write(self.z_plane_label),
            run_time=0.5,
        )
        self.play(Create(self.unit_circle), run_time=0.8)
        self.play(Write(s_form), Write(z_form), run_time=0.8)
        self.wait(0.5)

        # 清理坐标公式（后面不需要了）
        self.play(FadeOut(s_form), FadeOut(z_form), run_time=0.4)

    # ── 竖直线 → 同心圆映射 ──
    def vertical_lines_to_circles(self):
        """展示 s平面竖直线 (σ=const) 映射为 z平面同心圆 (r=e^σ)"""

        section_label = Text("竖直线 → 同心圆", font_size=30, color=HIGHLIGHT_COLOR)
        section_label.to_edge(UP, buff=0.3)
        self.play(Write(section_label), run_time=0.5)

        # 选取关键σ值：负→圆内，零→单位圆，正→圆外
        sigma_values = [-1.5, -0.7, 0.0, 0.5, 1.2]

        for sigma in sigma_values:
            # s平面上的竖直线段
            s_line = Line(
                self.s_plane.coords_to_point(sigma, -4.0),
                self.s_plane.coords_to_point(sigma, 4.0),
                color=HIGHLIGHT_COLOR,
                stroke_width=3,
                stroke_opacity=0.8,
            )

            # z平面上的对应圆
            radius_val = np.exp(sigma)
            z_circle = Circle(
                radius=radius_val * self.z_plane.get_x_unit_size(),
                color=HIGHLIGHT_COLOR,
                stroke_width=3,
                stroke_opacity=0.8,
            )
            z_circle.move_to(self.z_plane.get_origin())

            # 标签
            s_tag = MathTex(rf"\sigma={sigma:.1f}", font_size=22, color=S_COLOR)
            s_tag.next_to(s_line, RIGHT, buff=0.1)
            z_tag = MathTex(rf"r=e^{{{sigma:.1f}}}={radius_val:.2f}", font_size=22, color=Z_COLOR)
            z_tag.next_to(z_circle, RIGHT, buff=0.15).shift(UP * 0.3)

            # 动画：线和圆同时出现
            self.play(
                Create(s_line),
                Write(s_tag),
                Create(z_circle),
                Write(z_tag),
                run_time=1.2,
            )
            self.wait(0.4)

            # 为下一次迭代清理
            self.play(
                FadeOut(s_line),
                FadeOut(s_tag),
                FadeOut(z_circle),
                FadeOut(z_tag),
                run_time=0.4,
            )

        self.play(FadeOut(section_label), run_time=0.3)

    # ── 水平线 → 辐角射线映射 ──
    def horizontal_lines_to_rays(self):
        """展示 s平面水平线 (ω=const) 映射为 z平面辐角射线 (θ=ω)"""

        section_label = Text("水平线 → 辐角射线", font_size=30, color=HIGHLIGHT_COLOR)
        section_label.to_edge(UP, buff=0.3)
        self.play(Write(section_label), run_time=0.5)

        # 选取关键ω值
        omega_angles = [0, 0.8, 1.6, 2.4, -1.2]
        for omega in omega_angles:
            # s平面上的水平线
            s_line = Line(
                self.s_plane.coords_to_point(-3.2, omega),
                self.s_plane.coords_to_point(2.2, omega),
                color=HIGHLIGHT_COLOR,
                stroke_width=3,
                stroke_opacity=0.8,
            )

            # z平面上的射线（从原点出发到 r_max=e^(σ_max)）
            r_max = np.exp(2.0) * self.z_plane.get_x_unit_size()
            z_ray_end = self.z_plane.coords_to_point(
                np.exp(2.0) * np.cos(omega),
                np.exp(2.0) * np.sin(omega),
            )
            z_ray = Line(
                self.z_plane.get_origin(),
                z_ray_end,
                color=HIGHLIGHT_COLOR,
                stroke_width=3,
                stroke_opacity=0.8,
            )

            # 标签
            s_tag = MathTex(rf"\omega={omega:.1f}", font_size=22, color=S_COLOR)
            s_tag.next_to(s_line, UP, buff=0.1)
            z_tag = MathTex(rf"\theta={omega:.1f}", font_size=22, color=Z_COLOR)
            z_tag.next_to(z_ray, RIGHT + UP * 0.3, buff=0.15)

            self.play(
                Create(s_line),
                Write(s_tag),
                Create(z_ray),
                Write(z_tag),
                run_time=1.0,
            )
            self.wait(0.3)

            self.play(
                FadeOut(s_line),
                FadeOut(s_tag),
                FadeOut(z_ray),
                FadeOut(z_tag),
                run_time=0.3,
            )

        self.play(FadeOut(section_label), run_time=0.3)

    # ── 完整网格流动：所有点同时从s平面飞到z平面 ──
    def full_grid_flow(self):
        """大规模网格点同时流动，展示整个映射的全局效果"""

        section_label = Text("完整网格变形", font_size=30, color=HIGHLIGHT_COLOR)
        section_label.to_edge(UP, buff=0.3)
        self.play(Write(section_label), run_time=0.5)

        # 生成网格点 (σ, ω)
        sigma_grid = np.linspace(-2.5, 1.5, 14)
        omega_grid = np.linspace(-3.8, 3.8, 18)

        s_dots = VGroup()
        z_dots = VGroup()

        for sigma in sigma_grid:
            for omega in omega_grid:
                # s平面点
                s_pt = self.s_plane.coords_to_point(sigma, omega)
                color = self._sigma_color(sigma)
                s_dot = Dot(s_pt, radius=0.04, color=color)
                s_dots.add(s_dot)

                # z平面点 (目标位置)
                rho = np.exp(sigma)
                z_re = rho * np.cos(omega)
                z_im = rho * np.sin(omega)
                z_pt = self.z_plane.coords_to_point(z_re, z_im)
                z_dot = Dot(z_pt, radius=0.04, color=color)
                z_dots.add(z_dot)

        # 先在s平面显示所有点
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in s_dots], lag_ratio=0.005),
            run_time=1.5,
        )
        self.wait(0.5)

        # 核心动画：所有点同时飞到z平面！
        self.play(
            LaggedStart(
                *[
                    Transform(s_dots[i], z_dots[i], replace_mobject_with_target_in_scene=True)
                    for i in range(len(s_dots))
                ],
                lag_ratio=0.003,
            ),
            run_time=3.0,
            rate_func=smooth,
        )
        self.wait(0.8)

        # 高亮单位圆
        self.play(
            self.unit_circle.animate.set_stroke(width=4.5, opacity=1.0),
            run_time=0.8,
        )
        unit_tag = MathTex(r"|z|=1\;\leftrightarrow\;\sigma=0", font_size=28, color=BOUNDARY_COLOR)
        unit_tag.next_to(self.unit_circle, DOWN, buff=0.3)
        self.play(Write(unit_tag), run_time=0.6)
        self.wait(1.0)

        # 清理网格点和标签
        self.play(
            FadeOut(s_dots),
            FadeOut(unit_tag),
            FadeOut(section_label),
            run_time=0.8,
        )

    # ── 多值性：同一个 z 对应 s平面无穷多个点 ──
    def show_multi_valued(self):
        """展示 z→s 的一对多映射"""

        section_label = Text("多值映射", font_size=30, color=HIGHLIGHT_COLOR)
        section_label.to_edge(UP, buff=0.3)
        formula = MathTex(
            r"\omega = \frac{\theta + 2m\pi}{T},\; m\in\mathbb{Z}",
            font_size=30,
            color=WHITE,
        )
        formula.next_to(section_label, DOWN, buff=0.3)

        self.play(Write(section_label), Write(formula), run_time=1.0)

        # 在z平面选一个点
        z_pick_re, z_pick_im = 0.4, 0.35
        z_pick_point = self.z_plane.coords_to_point(z_pick_re, z_pick_im)
        z_pick_dot = Dot(z_pick_point, color=PURE_RED, radius=0.12)
        z_pick_dot.set_z_index(10)

        # 在s平面算出所有对应点
        rho = np.sqrt(z_pick_re**2 + z_pick_im**2)
        theta = np.arctan2(z_pick_im, z_pick_re)
        sigma_base = np.log(rho)

        # 画 s平面上的水平条带 (周期 2π)
        strip_h = 2 * PI * self.s_plane.get_y_unit_size()
        strip_w = 6.0 * self.s_plane.get_x_unit_size()

        strips = []
        for m in range(-2, 3):
            strip = Rectangle(
                width=strip_w,
                height=strip_h,
                color=GRAY,
                fill_opacity=0.08,
                stroke_width=1,
            )
            strip.move_to(self.s_plane.coords_to_point(-0.15, m * 2 * PI))
            strips.append(strip)

        # 各条带中的映射点
        s_multi_dots = []
        s_multi_labels = []
        for m in range(-2, 3):
            omega_m = theta + 2 * m * PI
            # 检查是否在可视范围内
            if abs(omega_m) > 4.5:
                continue
            s_pt = self.s_plane.coords_to_point(sigma_base, omega_m)
            s_dot = Dot(s_pt, color=PURE_RED, radius=0.1)
            s_dot.set_z_index(10)
            lbl = MathTex(rf"m={m:+d}", font_size=18, color=WHITE)
            lbl.next_to(s_dot, RIGHT, buff=0.1)
            s_multi_dots.append(s_dot)
            s_multi_labels.append(lbl)

        # 动画：z平面点出现 + s平面多个对应点出现
        self.play(GrowFromCenter(z_pick_dot), run_time=0.5)

        for strip in strips:
            self.play(FadeIn(strip), run_time=0.3)

        for s_dot, s_lbl in zip(s_multi_dots, s_multi_labels):
            self.play(GrowFromCenter(s_dot), Write(s_lbl), run_time=0.4)

        # 连线
        dashed_lines = []
        for s_dot in s_multi_dots:
            dl = DashedLine(
                s_dot.get_center(),
                z_pick_dot.get_center(),
                color=GRAY,
                stroke_width=1.2,
                dash_length=0.12,
            )
            dashed_lines.append(dl)

        self.play(*[Create(dl) for dl in dashed_lines], run_time=1.5)
        self.wait(1.5)

        # 清理
        all_clean = (
            [section_label, formula, z_pick_dot]
            + strips + s_multi_dots + s_multi_labels + dashed_lines
        )
        self.play(FadeOut(VGroup(*all_clean)), run_time=1.0)

    # ── 辅助：根据σ值着色 ──
    @staticmethod
    def _sigma_color(sigma: float):
        """σ<0→蓝色，σ≈0→金色，σ>0→红色"""
        left_c = ManimColor(LEFT_COLOR)
        right_c = ManimColor(RIGHT_COLOR)
        boundary_c = ManimColor(BOUNDARY_COLOR)

        if sigma < -0.3:
            t = (sigma + 2.5) / 2.2  # 归一化到 [0, 1]，sigma ∈ [-2.5, -0.3]
            t = max(0, min(1, t))
            return interpolate_color(left_c, BLUE_A, t)
        elif sigma > 0.3:
            t = (sigma - 0.3) / 1.2  # 归一化到 [0, 1]，sigma ∈ [0.3, 1.5]
            t = max(0, min(1, t))
            return interpolate_color(right_c, RED_A, t)
        else:
            return boundary_c


# ═══════════════════════════════════════════
#  核心可视化 v2：单平面网格连续扭曲变形
#  整个坐标系从矩形网格原位变形为极坐标网格
# ═══════════════════════════════════════════

class GridDeformation(Scene):
    """
    原地连续变形：s平面矩形网格 → z平面圆形网格
    使用 always_redraw + ValueTracker 实现每帧重绘

    核心：
      - 竖直线 σ=const → 同心圆 r=e^σ
      - 水平线 ω=const → 辐角射线 θ=ω
      - σ=0 (jω轴) → 单位圆
    """

    # 网格参数
    SIGMA_MIN, SIGMA_MAX = -2.0, 1.0
    OMEGA_MIN, OMEGA_MAX = -PI, PI

    def construct(self):
        self.camera.background_color = BG_COLOR

        # ── 标题 ──
        title = Text("s域 → z域：坐标网格连续变形", font_size=38, color=WHITE)
        title.to_edge(UP, buff=0.25)
        formula = MathTex(r"z = e^{sT}\quad (T=1)", font_size=34, color=HIGHLIGHT_COLOR)
        formula.next_to(title, DOWN, buff=0.12)

        self.play(Write(title), Write(formula), run_time=1.2)
        self.wait(0.4)

        # ── 创建固定坐标轴 ──
        axes = Axes(
            x_range=[-3.5, 3.5, 1],
            y_range=[-3.5, 3.5, 1],
            x_length=6.8,
            y_length=6.8,
            axis_config={"color": WHITE, "stroke_width": 1.8},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        axes.move_to(ORIGIN)

        # 刻度线（手动加，更清晰）
        x_ticks = VGroup()
        y_ticks = VGroup()
        for v in range(-3, 4):
            if v != 0:
                tick_x = Line(
                    axes.c2p(v, -0.1), axes.c2p(v, 0.1),
                    color=GRAY, stroke_width=1,
                )
                tick_y = Line(
                    axes.c2p(-0.1, v), axes.c2p(0.1, v),
                    color=GRAY, stroke_width=1,
                )
                x_ticks.add(tick_x)
                y_ticks.add(tick_y)

        # 坐标轴标签
        x_label_s = MathTex(r"\sigma", font_size=40, color=S_COLOR)
        x_label_s.next_to(axes.c2p(3.5, 0), RIGHT, buff=0.1)
        y_label_s = MathTex(r"j\omega", font_size=40, color=S_COLOR)
        y_label_s.next_to(axes.c2p(0, 3.5), UP, buff=0.1)

        x_label_z = MathTex(r"\mathrm{Re}(z)", font_size=34, color=Z_COLOR)
        x_label_z.next_to(axes.c2p(3.5, 0), RIGHT, buff=0.1)
        y_label_z = MathTex(r"\mathrm{Im}(z)", font_size=34, color=Z_COLOR)
        y_label_z.next_to(axes.c2p(0, 3.5), UP, buff=0.1)

        # 单位圆 (初始不可见)
        unit_circle = Circle(radius=1, color=BOUNDARY_COLOR, stroke_width=3, stroke_opacity=0)
        unit_circle.move_to(axes.c2p(0, 0))
        unit_label = MathTex(r"|z|=1", font_size=28, color=BOUNDARY_COLOR)
        unit_label.next_to(unit_circle, UR, buff=0.1)
        unit_label.set_opacity(0)

        # ── 绘制初始画面 ──
        self.play(
            Create(axes),
            FadeIn(x_ticks), FadeIn(y_ticks),
            Write(x_label_s), Write(y_label_s),
            run_time=1.5,
        )
        self.add(unit_circle, unit_label)

        # 将标题上移
        self.play(
            title.animate.scale(0.75).to_edge(UP, buff=0.08),
            formula.animate.scale(0.75).next_to(title, DOWN, buff=0.05),
            run_time=0.8,
        )

        # ── 创建变形网格线 ──
        tracker = ValueTracker(0)

        sigma_values = np.linspace(self.SIGMA_MIN, self.SIGMA_MAX, 13)
        omega_values = np.linspace(self.OMEGA_MIN, self.OMEGA_MAX, 15)

        # 竖直线 (σ=const → circles)
        vertical_curves = VGroup()
        for sigma in sigma_values:
            vc = always_redraw(
                lambda s=sigma: self._deforming_vline(s, tracker, axes)
            )
            vertical_curves.add(vc)
            self.add(vc)

        # 水平线 (ω=const → rays)
        horizontal_curves = VGroup()
        for omega in omega_values:
            hc = always_redraw(
                lambda w=omega: self._deforming_hline(w, tracker, axes)
            )
            horizontal_curves.add(hc)
            self.add(hc)

        # σ=0 高亮线（变为单位圆）
        jw_highlight = always_redraw(
            lambda: self._deforming_vline(0.0, tracker, axes, highlight=True)
        )
        self.add(jw_highlight)

        self.wait(0.3)

        # ═══════════════════════════════════
        #  核心动画：网格连续变形 5秒
        # ═══════════════════════════════════
        self.play(
            tracker.animate.set_value(1),
            run_time=5.0,
            rate_func=rate_functions.ease_in_out_sine,
        )

        # 轴上标签变换
        self.play(
            ReplacementTransform(x_label_s, x_label_z),
            ReplacementTransform(y_label_s, y_label_z),
            run_time=0.8,
        )

        # 单位圆浮现
        self.play(
            unit_circle.animate.set_stroke(opacity=1.0),
            unit_label.animate.set_opacity(1.0),
            run_time=1.0,
        )
        self.wait(1.0)

        # ── 强调关键对应 ──
        highlight_text = MathTex(
            r"\sigma<0 \leftrightarrow |z|<1 \quad\text{(stable)}",
            font_size=32, color=LEFT_COLOR,
        )
        highlight_text2 = MathTex(
            r"\sigma>0 \leftrightarrow |z|>1 \quad\text{(unstable)}",
            font_size=32, color=RIGHT_COLOR,
        )
        highlight_group = VGroup(highlight_text, highlight_text2)
        highlight_group.arrange(DOWN, buff=0.3)
        highlight_group.to_edge(DOWN, buff=0.5)

        self.play(Write(highlight_text), run_time=0.8)
        self.play(Write(highlight_text2), run_time=0.8)
        self.wait(1.5)

        # ── 映射关系图例（左右半平面着色） ──
        # 左半平面遮罩 → 圆内蓝色
        left_rect = Rectangle(
            width=axes.c2p(self.SIGMA_MIN, 0)[0] - axes.c2p(0, 0)[0],
            height=axes.c2p(0, 3.5)[1] - axes.c2p(0, -3.5)[1],
            color=LEFT_COLOR, fill_opacity=0.12, stroke_width=0,
        )
        left_rect.move_to(axes.c2p(self.SIGMA_MIN / 2, 0))

        # 右半平面遮罩 → 圆外红色
        right_rect = Rectangle(
            width=axes.c2p(self.SIGMA_MAX, 0)[0] - axes.c2p(0, 0)[0],
            height=axes.c2p(0, 3.5)[1] - axes.c2p(0, -3.5)[1],
            color=RIGHT_COLOR, fill_opacity=0.12, stroke_width=0,
        )
        right_rect.move_to(axes.c2p(self.SIGMA_MAX / 2, 0))

        self.play(
            FadeIn(left_rect), FadeIn(right_rect),
            FadeOut(highlight_group),
            run_time=1.0,
        )
        self.wait(2.0)

        # ── 收尾 ──
        self.play(
            FadeOut(title), FadeOut(formula),
            FadeOut(left_rect), FadeOut(right_rect),
            FadeOut(x_label_z), FadeOut(y_label_z),
            FadeOut(unit_label),
            x_ticks.animate.set_opacity(0),
            y_ticks.animate.set_opacity(0),
            run_time=1.0,
        )
        thanks = Text("谢谢观看 喵~", font_size=48, color=WHITE)
        self.play(Write(thanks), run_time=0.8)
        self.wait(1.5)
        self.play(FadeOut(thanks), FadeOut(axes), FadeOut(unit_circle), run_time=0.8)

    # ═══════════════════════════════════════
    #  变形曲线生成器
    # ═══════════════════════════════════════

    def _deforming_vline(self, sigma, tracker, axes, highlight=False):
        """竖直线 σ=const → 同心圆 r=e^σ"""
        color = BOUNDARY_COLOR if highlight else self._sigma_line_color(sigma)
        width = 3.5 if highlight else 1.6

        def curve_func(w):
            t = tracker.get_value()
            # s平面坐标 → z平面坐标 的线性插值
            math_x = (1 - t) * sigma + t * np.exp(sigma) * np.cos(w)
            math_y = (1 - t) * w + t * np.exp(sigma) * np.sin(w)
            return axes.c2p(math_x, math_y)

        return ParametricFunction(
            curve_func,
            t_range=[self.OMEGA_MIN, self.OMEGA_MAX],
            color=color,
            stroke_width=width,
            stroke_opacity=0.75 if not highlight else 0.9,
        )

    def _deforming_hline(
        self, omega, tracker, axes
    ):
        """水平线 ω=const → 辐角射线 θ=ω"""
        color = self._omega_line_color(omega)
        width = 2.0 if abs(omega) < 0.05 else 1.3

        def curve_func(sigma_param):
            t = tracker.get_value()
            math_x = (1 - t) * sigma_param + t * np.exp(sigma_param) * np.cos(omega)
            math_y = (1 - t) * omega + t * np.exp(sigma_param) * np.sin(omega)
            return axes.c2p(math_x, math_y)

        return ParametricFunction(
            curve_func,
            t_range=[self.SIGMA_MIN, self.SIGMA_MAX],
            color=color,
            stroke_width=width,
            stroke_opacity=0.65 if abs(omega) >= 0.05 else 0.85,
        )

    # ── 颜色辅助 ──
    @staticmethod
    def _sigma_line_color(sigma):
        """竖直线颜色：负→蓝，零→金，正→红"""
        if sigma < -0.15:
            t = max(0, min(1, (sigma + 2) / 2))
            return interpolate_color(BLUE_D, ManimColor("#4fc3f7"), t)
        elif sigma > 0.15:
            t = max(0, min(1, sigma))
            return interpolate_color(RED_D, ManimColor("#ff8a80"), t)
        else:
            return BOUNDARY_COLOR

    @staticmethod
    def _omega_line_color(omega):
        """水平线颜色：随角度变化"""
        hue = (omega + PI) / (2 * PI)
        return interpolate_color(
            ManimColor("#4fc3f7"), ManimColor("#00e676"), hue
        )
