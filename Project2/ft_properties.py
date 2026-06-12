"""
傅里叶变换性质 — 3B1B 风格教学动画
Fourier Transform Properties — 3B1B-Style Visualization
========================================================
基于"缠绕机+质心" (Winding Machine + Centroid) 隐喻
使用 xelatex 引擎原生支持中文字符

核心隐喻:
  z(t) = f(t)·e^{-j·2π·ω·t}  →  复平面上的缠绕曲线
  centroid = mean(z(t))      →  质心 ≈ F(ω) (缩放后的傅里叶变换)
  ω 扫描时质心轨迹           →  频谱 |F(ω)|

双面板布局:
  左: 缠绕机 (时域缠绕)       右: 频谱图 (频域)
"""

from manim import *
import numpy as np

# ═══════════════════════════════════════════
#  xelatex 中文模板 — 让 MathTex 原生支持中文
# ═══════════════════════════════════════════
CT = TexTemplate(
    tex_compiler="xelatex",
    output_format=".xdv",
    preamble=(
        r"\usepackage{amsmath}\usepackage{amssymb}"
        r"\usepackage{fontspec}\setmainfont{Microsoft YaHei}"
    ),
)

# ═══════════════════════════════════════════
#  颜色常量
# ═══════════════════════════════════════════
BG_COLOR = "#1a1a2e"
WOUND_COLOR = "#4fc3f7"         # 缠绕曲线 — 青蓝
CENTROID_COLOR = "#ffab40"      # 质心 — 橙色
SPECTRUM_COLOR = "#00e676"      # 频谱 — 翠绿
SIGNAL_A_COLOR = "#e53935"      # 信号A — 红
SIGNAL_B_COLOR = "#1565c0"      # 信号B — 深蓝
HIGHLIGHT_COLOR = "#ffab40"     # 通用高亮
REFERENCE_COLOR = "#4a4a6a"     # 参考圆/线
UNWIND_COLOR = "#ffd740"        # 解旋时刻高亮
TITLE_COLOR = WHITE

# 面板位置
LEFT_CENTER = LEFT * 3.5
RIGHT_CENTER = RIGHT * 3.5
PANEL_SIZE = 5.0

# ═══════════════════════════════════════════
#  辅助: 中文 MathTex 快捷构造
# ═══════════════════════════════════════════
def CMath(*args, **kwargs):
    """MathTex with Chinese xelatex support"""
    kwargs.setdefault("tex_template", CT)
    return MathTex(*args, **kwargs)


def CTex(*args, **kwargs):
    """Tex with Chinese xelatex support"""
    kwargs.setdefault("tex_template", CT)
    return Tex(*args, **kwargs)


# ═══════════════════════════════════════════
#  信号函数定义
# ═══════════════════════════════════════════

def signal_main(t):
    """主演示信号: cos(2π·2t) + 0.7cos(2π·5t), t∈[0,1]"""
    return np.cos(2 * np.pi * 2 * t) + 0.7 * np.cos(2 * np.pi * 5 * t)


def signal_A(t):
    """线性演示 A: cos(2π·3t)"""
    return np.cos(2 * np.pi * 3 * t)


def signal_B(t):
    """线性演示 B: 0.5cos(2π·1.5t)"""
    return 0.5 * np.cos(2 * np.pi * 1.5 * t)


def signal_gaussian(t, center=0.5, width=0.15):
    """时移演示: 高斯脉冲 exp(-((t-center)/width)²)"""
    return np.exp(-((t - center) / width) ** 2)


def signal_modulated(t):
    """频移演示: cos(2π·2t) · cos(2π·6t) — 幅度调制"""
    return np.cos(2 * np.pi * 2 * t) * np.cos(2 * np.pi * 6 * t)


def signal_scaled(t, a):
    """尺度演示: f(at), 将主信号时间压缩/扩展"""
    return signal_main(np.clip(a * t, 0, 1))


def signal_rect(t, center=0.35, width=0.2):
    """矩形脉冲"""
    return np.where((t >= center - width / 2) & (t <= center + width / 2), 1.0, 0.0)


def signal_convolved(t):
    """两个矩形脉冲的(近似)卷积结果 — 三角波"""
    c = 0.35
    w_val = 0.2
    dist = np.abs(t - 2 * c)
    tri = np.maximum(0, (2 * w_val - dist) / (2 * w_val))
    tri = np.where(t < 0, 0, tri)
    tri = np.where(t > 1, 0, tri)
    return tri * 0.3


# ═══════════════════════════════════════════
#  FT 查找表 (预计算，加速实时渲染)
# ═══════════════════════════════════════════

class FTLookup:
    """为给定信号预计算 F(ω) 查找表"""

    def __init__(self, signal_func, t_range=(0, 1), n_t=400,
                 n_omega=500, omega_max=8, signal_args=None):
        self.omegas = np.linspace(0, omega_max, n_omega)
        self.t = np.linspace(t_range[0], t_range[1], n_t)
        if signal_args is not None:
            f_vals = signal_func(self.t, *signal_args)
        else:
            f_vals = signal_func(self.t)
        self.re_vals = np.zeros(n_omega)
        self.im_vals = np.zeros(n_omega)
        self.magnitudes = np.zeros(n_omega)
        for i, w in enumerate(self.omegas):
            self.re_vals[i] = np.mean(f_vals * np.cos(2 * np.pi * w * self.t))
            self.im_vals[i] = -np.mean(f_vals * np.sin(2 * np.pi * w * self.t))
            self.magnitudes[i] = np.sqrt(self.re_vals[i] ** 2 + self.im_vals[i] ** 2)

    def get_ft(self, omega):
        re = float(np.interp(omega, self.omegas, self.re_vals))
        im = float(np.interp(omega, self.omegas, self.im_vals))
        return re + 1j * im

    def get_magnitude(self, omega):
        return float(np.interp(omega, self.omegas, self.magnitudes))

    def get_magnitude_curve(self, omega_max):
        if omega_max <= 0:
            return [], []
        idx = min(int(omega_max / self.omegas[-1] * (len(self.omegas) - 1)),
                  len(self.omegas) - 1)
        idx = max(1, idx)
        return self.omegas[:idx + 1], self.magnitudes[:idx + 1]


def compute_centroid(signal_func, omega, t_samples=None):
    """计算缠绕曲线在频率 ω 处的质心 (复数)"""
    if t_samples is None:
        t_samples = np.linspace(0, 1, 400)
    f_vals = signal_func(t_samples)
    re_c = np.mean(f_vals * np.cos(2 * np.pi * omega * t_samples))
    im_c = -np.mean(f_vals * np.sin(2 * np.pi * omega * t_samples))
    return re_c + 1j * im_c


# ═══════════════════════════════════════════
#  主场景: 傅里叶变换性质
# ═══════════════════════════════════════════

class FourierTransformProperties(Scene):
    """
    傅里叶变换性质 — 8幕教学动画 (~5.5分钟)

    幕结构:
      0: 引入       — 标题、FT 公式、缠绕概念预告
      1: 缠绕机     — 双面板、缠绕曲线+质心、ω扫描、解旋时刻
      2: 线性性质   — 分信号缠绕、向量和、质心叠加
      3: 时移特性   — 高斯脉冲平移、缠绕旋转、幅度谱不变
      4: 频移特性   — 调制信号、频谱峰平移
      5: 尺度变换   — 时间压缩→频谱扩展、时间扩展→频谱压缩
      6: 卷积定理   — 矩形脉冲卷积、频谱相乘
      7: 总结       — 6条性质网格 + 致谢
    """

    def construct(self):
        self.camera.background_color = BG_COLOR
        self._t_fine = np.linspace(0, 1, 400)

        # ── 逐幕播放 ──
        self.act0_intro()
        self.act1_winding_machine()
        self.act2_linearity()
        self.act3_time_shift()
        self.act4_frequency_shift()
        self.act5_scaling()
        self.act6_convolution()
        self.act7_outro()

    # ═══════════════════════════════════════════
    #  辅助方法
    # ═══════════════════════════════════════════

    def _create_winding_axes(self):
        """创建左侧缠绕机坐标轴"""
        axes = Axes(
            x_range=[-1.8, 1.8, 0.5],
            y_range=[-1.8, 1.8, 0.5],
            x_length=PANEL_SIZE,
            y_length=PANEL_SIZE,
            axis_config={"color": GRAY, "stroke_width": 1.2},
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": False},
        )
        axes.move_to(LEFT_CENTER)
        ref_circle = Circle(
            radius=axes.get_x_unit_size() * 1.0,
            color=REFERENCE_COLOR,
            stroke_width=1,
            stroke_opacity=0.5,
        )
        ref_circle.move_to(axes.get_origin())
        return axes, ref_circle

    def _create_spectrum_axes(self, omega_max=8, mag_max=0.7):
        """创建右侧频谱坐标轴"""
        axes = Axes(
            x_range=[0, omega_max, 1],
            y_range=[0, mag_max, 0.1],
            x_length=PANEL_SIZE,
            y_length=PANEL_SIZE,
            axis_config={"color": GRAY, "stroke_width": 1.2},
            x_axis_config={
                "include_numbers": True,
                "font_size": 18,
                "color": GRAY,
            },
            y_axis_config={
                "include_numbers": True,
                "font_size": 16,
                "color": GRAY,
            },
        )
        axes.move_to(RIGHT_CENTER)
        return axes

    def _get_wound_curve(self, signal_func, omega, winding_axes):
        """创建单帧缠绕曲线"""
        def curve_func(signal_t):
            f_val = signal_func(signal_t)
            re_z = f_val * np.cos(2 * np.pi * omega * signal_t)
            im_z = -f_val * np.sin(2 * np.pi * omega * signal_t)
            return winding_axes.c2p(re_z, im_z)
        return ParametricFunction(
            curve_func,
            t_range=[0, 1, 0.002],
            color=WOUND_COLOR,
            stroke_width=2.0,
            stroke_opacity=0.85,
        )

    def _get_centroid_dot(self, signal_func, omega, winding_axes):
        """创建质心点 + 从原点到质心的连线"""
        c = compute_centroid(signal_func, omega, self._t_fine)
        point = winding_axes.c2p(c.real, c.imag)
        dot = Dot(point, color=CENTROID_COLOR, radius=0.1)
        dot.set_z_index(10)
        origin = winding_axes.get_origin()
        line = Line(
            origin, point,
            color=CENTROID_COLOR,
            stroke_width=2,
            stroke_opacity=0.6,
        )
        line.set_z_index(5)
        return VGroup(dot, line)

    def _get_spectrum_trace(self, ft_lookup, omega_max, spectrum_axes):
        """根据预计算 FT 查找表创建频谱追踪曲线"""
        omegas, mags = ft_lookup.get_magnitude_curve(omega_max)
        if len(omegas) < 2:
            return VMobject()
        points = [spectrum_axes.c2p(w, m) for w, m in zip(omegas, mags)]
        curve = VMobject()
        curve.set_points_as_corners(points)
        curve.set_color(SPECTRUM_COLOR)
        curve.set_stroke(width=3.0)
        curve.set_stroke(opacity=0.9)
        return curve

    def _create_resonance_marker(self, omega_res, spectrum_axes, ft_lookup):
        """在频谱轴上创建共振频率标记"""
        mag = ft_lookup.get_magnitude(omega_res)
        point = spectrum_axes.c2p(omega_res, mag)
        dot = Dot(point, color=UNWIND_COLOR, radius=0.08)
        dot.set_z_index(15)
        v_line = DashedLine(
            spectrum_axes.c2p(omega_res, 0),
            point,
            color=UNWIND_COLOR,
            stroke_width=1.5,
            dash_length=0.08,
            stroke_opacity=0.7,
        )
        return VGroup(dot, v_line)

    def _setup_dual_panels(self, winding_axes, spectrum_axes, ref_circle):
        """统一的左右面板入场动画 (返回标签组供后续清理)"""
        left_label = Text("缠绕机", font_size=28, color=WOUND_COLOR)
        left_label.next_to(winding_axes, UP, buff=0.3)
        left_sub = Text("Winding Machine", font_size=18, color=GRAY)
        left_sub.next_to(left_label, DOWN, buff=0.08)

        right_label = Text("频谱", font_size=28, color=SPECTRUM_COLOR)
        right_label.next_to(spectrum_axes, UP, buff=0.3)
        right_sub = Text("Spectrum", font_size=18, color=GRAY)
        right_sub.next_to(right_label, DOWN, buff=0.08)

        re_label = MathTex(r"\mathrm{Re}", font_size=26, color=GRAY)
        re_label.next_to(winding_axes, DOWN, buff=0.3)
        im_label = MathTex(r"\mathrm{Im}", font_size=26, color=GRAY)
        im_label.next_to(winding_axes, LEFT, buff=0.3)

        omega_label = CMath(r"\omega", font_size=28, color=GRAY)
        omega_label.next_to(spectrum_axes, DOWN, buff=0.3)
        mag_label = CMath(r"|F(\omega)|", font_size=24, color=GRAY)
        mag_label.next_to(spectrum_axes, LEFT, buff=0.3)

        self.play(
            Create(winding_axes), Create(spectrum_axes),
            run_time=2.0,
        )
        self.play(
            Write(left_label), Write(left_sub),
            Write(right_label), Write(right_sub),
            FadeIn(ref_circle),
            run_time=1.0,
        )
        self.play(
            Write(re_label), Write(im_label),
            Write(omega_label), Write(mag_label),
            run_time=0.8,
        )

        return VGroup(
            left_label, left_sub, right_label, right_sub,
            re_label, im_label, omega_label, mag_label,
        )

    # ═══════════════════════════════════════════
    #  第0幕: 引入
    # ═══════════════════════════════════════════

    def act0_intro(self):
        """标题 + FT 公式 + 缠绕机概念预告"""

        title = Text("傅里叶变换的性质", font_size=52, color=TITLE_COLOR)
        subtitle = Text(
            "基于 3Blue1Brown「缠绕机」隐喻", font_size=26, color=GRAY
        )
        subtitle.next_to(title, DOWN, buff=0.25)
        group = VGroup(title, subtitle).move_to(ORIGIN)

        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle, shift=DOWN * 0.2), run_time=0.8)
        self.wait(1.0)

        # FT 核心公式
        self.play(group.animate.to_edge(UP, buff=0.5), run_time=0.8)

        ft_formula = CMath(
            r"F(\omega) = \int_{-\infty}^{\infty} f(t)\, e^{-j\omega t}\, dt",
            font_size=50, color=HIGHLIGHT_COLOR,
        )
        ft_formula.next_to(group, DOWN, buff=1.0)

        # 缠绕概念: 用中文 MathTex
        winding_hint = CMath(
            r"f(t)\, e^{-j\omega t}",
            r"\;\longrightarrow\;",
            r"\text{复平面上的缠绕曲线 + 质心}",
            font_size=34,
            color=WOUND_COLOR,
        )
        winding_hint.next_to(ft_formula, DOWN, buff=0.75)

        self.play(Write(ft_formula), run_time=1.5)
        self.wait(0.8)
        self.play(Write(winding_hint), run_time=1.2)
        self.wait(1.5)

        # 全部收走
        self.play(
            FadeOut(VGroup(group, ft_formula, winding_hint), shift=UP * 0.4),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第1幕: 缠绕机
    # ═══════════════════════════════════════════

    def act1_winding_machine(self):
        """双面板搭建 + 缠绕曲线 + 质心 + ω扫描追踪频谱 + 解旋时刻"""

        # --- 搭建双面板 ---
        winding_axes, ref_circle = self._create_winding_axes()
        spectrum_axes = self._create_spectrum_axes()
        panel_labels = self._setup_dual_panels(winding_axes, spectrum_axes, ref_circle)
        self.wait(0.5)

        # --- 演示信号公式 ---
        signal_desc = CMath(
            r"f(t) = \cos(2\pi\!\cdot\!2t) + 0.7\cos(2\pi\!\cdot\!5t)",
            font_size=30, color=WHITE,
        )
        signal_desc.to_edge(DOWN, buff=0.4)
        self.play(Write(signal_desc), run_time=1.2)
        self.wait(1.0)

        # --- 预计算 + ValueTracker ---
        ft_main = FTLookup(signal_main, omega_max=8)
        omega_tracker = ValueTracker(1.0)

        wound_curve = always_redraw(
            lambda: self._get_wound_curve(
                signal_main, omega_tracker.get_value(), winding_axes
            )
        )
        centroid_group = always_redraw(
            lambda: self._get_centroid_dot(
                signal_main, omega_tracker.get_value(), winding_axes
            )
        )
        spectrum_trace = always_redraw(
            lambda: self._get_spectrum_trace(
                ft_main, omega_tracker.get_value(), spectrum_axes
            )
        )
        freq_label = always_redraw(
            lambda: CMath(
                rf"\omega = {omega_tracker.get_value():.1f}",
                font_size=26, color=WOUND_COLOR,
            ).next_to(winding_axes, DOWN, buff=0.6).shift(UP * 0.1)
        )

        self.add(wound_curve, centroid_group, spectrum_trace, freq_label)
        self.wait(1.5)

        # --- 解释画面 ---
        explain1 = Text(
            "青蓝色曲线: f(t)·e^{-jωt} 在复平面上的轨迹 (缠绕曲线)",
            font_size=22, color=WOUND_COLOR,
        )
        explain1.to_edge(DOWN, buff=0.4)
        explain2 = Text(
            "橙色点 ← 质心 (缠绕曲线的几何中心) ≈ F(ω)",
            font_size=22, color=CENTROID_COLOR,
        )
        explain2.next_to(explain1, DOWN, buff=0.12)

        self.play(FadeOut(signal_desc), Write(explain1), run_time=0.8)
        self.play(Write(explain2), run_time=0.8)
        self.wait(2.0)

        # --- 频率扫描 ---
        self.play(FadeOut(explain1), FadeOut(explain2), run_time=0.5)

        sweep_label = Text(
            "现在扫描 ω，观察右侧频谱曲线如何绘制出来…",
            font_size=24, color=SPECTRUM_COLOR,
        )
        sweep_label.to_edge(DOWN, buff=0.4)
        self.play(Write(sweep_label), run_time=0.8)
        self.wait(0.5)

        # 核心: ω 从 0 扫描到 8 (slow sweep)
        self.play(
            omega_tracker.animate.set_value(8),
            run_time=9.0,
            rate_func=rate_functions.linear,
        )
        self.wait(1.0)

        # --- 解旋时刻 ---
        self.play(FadeOut(sweep_label), run_time=0.4)

        res2 = self._create_resonance_marker(2, spectrum_axes, ft_main)
        res5 = self._create_resonance_marker(5, spectrum_axes, ft_main)

        # ω=2 处解旋
        omega_tracker.set_value(2.0)
        self.wait(0.3)
        self.play(
            Flash(centroid_group[0], color=UNWIND_COLOR,
                  line_length=0.3, flash_radius=0.3),
            FadeIn(res2),
            run_time=1.2,
        )
        unwind2 = Text(
            "解旋! ω=2 — 缠绕图案突然打开，质心大幅偏移",
            font_size=24, color=UNWIND_COLOR,
        )
        unwind2.to_edge(DOWN, buff=0.4)
        self.play(Write(unwind2), run_time=0.8)
        self.wait(1.5)

        # ω=5 处解旋
        omega_tracker.set_value(5.0)
        self.play(
            Flash(centroid_group[0], color=UNWIND_COLOR,
                  line_length=0.3, flash_radius=0.3),
            FadeIn(res5),
            FadeOut(unwind2),
            run_time=1.2,
        )
        unwind5 = Text(
            "解旋! ω=5 — 第二个分量也被「解开」",
            font_size=24, color=UNWIND_COLOR,
        )
        unwind5.to_edge(DOWN, buff=0.4)
        self.play(Write(unwind5), run_time=0.8)
        self.wait(1.5)

        # 回到全景
        omega_tracker.set_value(8.0)
        self.play(FadeOut(unwind5), run_time=0.5)
        self.wait(1.0)

        # --- 清理 ---
        self.play(
            FadeOut(VGroup(
                wound_curve, centroid_group, spectrum_trace,
                freq_label, res2, res5,
                panel_labels, winding_axes, spectrum_axes, ref_circle,
            )),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第2幕: 线性性质
    # ═══════════════════════════════════════════

    def act2_linearity(self):
        """两个分信号分别缠绕 → 叠加的缠绕 = 向量和 → 质心也叠加"""

        title = Text("性质一: 线性性质", font_size=40, color=TITLE_COLOR)
        title.to_edge(UP, buff=0.3)
        formula = CMath(
            r"a_1 f_1(t) + a_2 f_2(t)",
            r"\;\xrightarrow{\mathcal{F}}\;",
            r"a_1 F_1(\omega) + a_2 F_2(\omega)",
            font_size=36, color=HIGHLIGHT_COLOR,
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), Write(formula), run_time=1.5)
        self.wait(0.8)

        # 搭建面板
        winding_axes, ref_circle = self._create_winding_axes()
        spectrum_axes = self._create_spectrum_axes(omega_max=5, mag_max=0.7)
        panel_labels = self._setup_dual_panels(winding_axes, spectrum_axes, ref_circle)

        ft_A = FTLookup(signal_A, omega_max=5)
        ft_B = FTLookup(signal_B, omega_max=5)
        omega_tracker = ValueTracker(0)

        # --- 信号A (红色) ---
        wound_A = always_redraw(
            lambda: self._get_wound_curve(signal_A, omega_tracker.get_value(), winding_axes)
        )
        wound_A.set_color(SIGNAL_A_COLOR)
        cent_A = always_redraw(
            lambda: self._get_centroid_dot(signal_A, omega_tracker.get_value(), winding_axes)
        )
        cent_A[0].set_color(SIGNAL_A_COLOR)
        cent_A[1].set_color(SIGNAL_A_COLOR)
        spectrum_A = always_redraw(
            lambda: self._get_spectrum_trace(ft_A, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_A.set_color(SIGNAL_A_COLOR)

        # --- 信号B (蓝色) ---
        wound_B = always_redraw(
            lambda: self._get_wound_curve(signal_B, omega_tracker.get_value(), winding_axes)
        )
        wound_B.set_color(SIGNAL_B_COLOR)
        cent_B = always_redraw(
            lambda: self._get_centroid_dot(signal_B, omega_tracker.get_value(), winding_axes)
        )
        cent_B[0].set_color(SIGNAL_B_COLOR)
        cent_B[1].set_color(SIGNAL_B_COLOR)
        spectrum_B = always_redraw(
            lambda: self._get_spectrum_trace(ft_B, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_B.set_color(SIGNAL_B_COLOR)

        self.add(wound_A, cent_A, wound_B, cent_B, spectrum_A, spectrum_B)

        sig_a = CMath(r"f_A(t)=\cos(2\pi\!\cdot\!3t)", font_size=24, color=SIGNAL_A_COLOR)
        sig_a.to_edge(DOWN, buff=0.4)
        sig_b = CMath(r"f_B(t)=0.5\cos(2\pi\!\cdot\!1.5t)", font_size=24, color=SIGNAL_B_COLOR)
        sig_b.next_to(sig_a, DOWN, buff=0.12)
        self.play(Write(sig_a), Write(sig_b), run_time=1.0)
        self.wait(0.5)

        # 扫描
        self.play(
            omega_tracker.animate.set_value(4.5),
            run_time=5.0,
            rate_func=rate_functions.linear,
        )
        self.wait(1.0)

        # --- 切换到叠加信号 ---
        self.play(
            FadeOut(wound_A), FadeOut(cent_A),
            FadeOut(wound_B), FadeOut(cent_B),
            FadeOut(spectrum_A), FadeOut(spectrum_B),
            FadeOut(sig_a), FadeOut(sig_b),
            run_time=0.6,
        )

        def signal_sum(t):
            return signal_A(t) + signal_B(t)

        ft_sum = FTLookup(signal_sum, omega_max=5)
        omega_tracker.set_value(0)

        wound_sum = always_redraw(
            lambda: self._get_wound_curve(signal_sum, omega_tracker.get_value(), winding_axes)
        )
        wound_sum.set_color(HIGHLIGHT_COLOR)
        cent_sum = always_redraw(
            lambda: self._get_centroid_dot(signal_sum, omega_tracker.get_value(), winding_axes)
        )
        cent_sum[0].set_color(HIGHLIGHT_COLOR)
        cent_sum[1].set_color(HIGHLIGHT_COLOR)
        spectrum_sum = always_redraw(
            lambda: self._get_spectrum_trace(ft_sum, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_sum.set_color(HIGHLIGHT_COLOR)
        self.add(wound_sum, cent_sum, spectrum_sum)

        sum_label = CMath(
            r"f_A+f_B \;\xrightarrow{\mathcal{F}}\; F_A+F_B",
            font_size=30, color=HIGHLIGHT_COLOR,
        )
        sum_label.to_edge(DOWN, buff=0.4)
        self.play(Write(sum_label), run_time=0.8)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(4.5),
            run_time=5.0,
            rate_func=rate_functions.linear,
        )
        self.wait(1.5)

        # 清理
        self.play(
            FadeOut(VGroup(
                wound_sum, cent_sum, spectrum_sum, sum_label,
                title, formula, panel_labels,
                winding_axes, spectrum_axes, ref_circle,
            )),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第3幕: 时移特性
    # ═══════════════════════════════════════════

    def act3_time_shift(self):
        """高斯脉冲平移 → 缠绕图案旋转 (幅度谱不变, 相位旋转)"""

        title = Text("性质二: 时移特性", font_size=40, color=TITLE_COLOR)
        title.to_edge(UP, buff=0.3)
        formula = CMath(
            r"f(t - t_0) \;\xrightarrow{\mathcal{F}}\; e^{-j\omega t_0}F(\omega)",
            font_size=36, color=HIGHLIGHT_COLOR,
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), Write(formula), run_time=1.5)
        self.wait(0.5)

        winding_axes, ref_circle = self._create_winding_axes()
        spectrum_axes = self._create_spectrum_axes(omega_max=6, mag_max=0.5)
        panel_labels = self._setup_dual_panels(winding_axes, spectrum_axes, ref_circle)

        def gauss1(t):
            return signal_gaussian(t, center=0.4, width=0.15)

        def gauss2(t):
            return signal_gaussian(t, center=0.7, width=0.15)

        ft_g1 = FTLookup(gauss1, omega_max=6)
        ft_g2 = FTLookup(gauss2, omega_max=6)
        omega_tracker = ValueTracker(1.5)

        # 原位置 (蓝色)
        wound_g1 = always_redraw(
            lambda: self._get_wound_curve(gauss1, omega_tracker.get_value(), winding_axes)
        )
        wound_g1.set_color(SIGNAL_B_COLOR)
        cent_g1 = always_redraw(
            lambda: self._get_centroid_dot(gauss1, omega_tracker.get_value(), winding_axes)
        )
        cent_g1[0].set_color(SIGNAL_B_COLOR); cent_g1[1].set_color(SIGNAL_B_COLOR)

        # 平移后 (橙色)
        wound_g2 = always_redraw(
            lambda: self._get_wound_curve(gauss2, omega_tracker.get_value(), winding_axes)
        )
        wound_g2.set_color(CENTROID_COLOR)
        cent_g2 = always_redraw(
            lambda: self._get_centroid_dot(gauss2, omega_tracker.get_value(), winding_axes)
        )
        cent_g2[0].set_color(CENTROID_COLOR); cent_g2[1].set_color(CENTROID_COLOR)

        # 频谱: 两者幅度相同
        spectrum_show = always_redraw(
            lambda: self._get_spectrum_trace(ft_g1, omega_tracker.get_value(), spectrum_axes)
        )

        self.add(wound_g1, cent_g1, wound_g2, cent_g2, spectrum_show)

        key_point = Text(
            "时移不改变幅度谱 |F(ω)|，只旋转相位",
            font_size=24, color=HIGHLIGHT_COLOR,
        )
        key_point.to_edge(DOWN, buff=0.4)
        to4 = CMath(r"t_0\!=\!0.4\ \text{(蓝)}", font_size=22, color=SIGNAL_B_COLOR)
        to4.next_to(key_point, DOWN, buff=0.12)
        to7 = CMath(r"t_0\!=\!0.7\ \text{(橙)}", font_size=22, color=CENTROID_COLOR)
        to7.next_to(to4, DOWN, buff=0.12)

        self.play(Write(key_point), Write(to4), Write(to7), run_time=1.2)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(5.5),
            run_time=5.0,
            rate_func=rate_functions.linear,
        )
        self.wait(1.5)

        self.play(
            FadeOut(VGroup(
                wound_g1, cent_g1, wound_g2, cent_g2, spectrum_show,
                key_point, to4, to7, title, formula, panel_labels,
                winding_axes, spectrum_axes, ref_circle,
            )),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第4幕: 频移特性
    # ═══════════════════════════════════════════

    def act4_frequency_shift(self):
        """调制信号 cos·cos → 频谱峰从 ω₀ 平移到 ω₀±ω_c"""

        title = Text("性质三: 频移特性 (调制)", font_size=40, color=TITLE_COLOR)
        title.to_edge(UP, buff=0.3)
        formula = CMath(
            r"f(t)\, e^{j\omega_c t} \;\xrightarrow{\mathcal{F}}\; F(\omega - \omega_c)",
            font_size=36, color=HIGHLIGHT_COLOR,
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), Write(formula), run_time=1.5)
        self.wait(0.5)

        winding_axes, ref_circle = self._create_winding_axes()
        spectrum_axes = self._create_spectrum_axes(omega_max=10, mag_max=0.4)
        panel_labels = self._setup_dual_panels(winding_axes, spectrum_axes, ref_circle)

        def original(t):
            return np.cos(2 * np.pi * 2 * t)

        ft_orig = FTLookup(original, omega_max=10)
        ft_mod = FTLookup(signal_modulated, omega_max=10)
        omega_tracker = ValueTracker(0)

        # 原始频谱 (蓝色)
        spectrum_orig = always_redraw(
            lambda: self._get_spectrum_trace(ft_orig, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_orig.set_color(SIGNAL_B_COLOR).set_stroke(width=2.0)

        # 调制后频谱 (橙色)
        spectrum_mod = always_redraw(
            lambda: self._get_spectrum_trace(ft_mod, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_mod.set_color(CENTROID_COLOR).set_stroke(width=3.0)

        # 缠绕曲线
        wound_mod = always_redraw(
            lambda: self._get_wound_curve(signal_modulated, omega_tracker.get_value(), winding_axes)
        )
        cent_mod = always_redraw(
            lambda: self._get_centroid_dot(signal_modulated, omega_tracker.get_value(), winding_axes)
        )

        self.add(spectrum_orig, spectrum_mod, wound_mod, cent_mod)

        desc = Text(
            "cos(2π·2t)·cos(2π·6t) = 幅度调制 → 频谱平移 ±ωc",
            font_size=22, color=WHITE,
        )
        desc.to_edge(DOWN, buff=0.4)
        self.play(Write(desc), run_time=0.8)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(9.5),
            run_time=5.0,
            rate_func=rate_functions.linear,
        )

        mod_note = Text(
            "峰值: ω=2 → ω=4 和 ω=8 (搬移到载波两侧)",
            font_size=22, color=CENTROID_COLOR,
        )
        mod_note.to_edge(DOWN, buff=0.4)
        self.play(FadeOut(desc), Write(mod_note), run_time=0.8)
        self.wait(2.0)

        self.play(
            FadeOut(VGroup(
                spectrum_orig, spectrum_mod, wound_mod, cent_mod,
                mod_note, title, formula, panel_labels,
                winding_axes, spectrum_axes, ref_circle,
            )),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第5幕: 尺度变换
    # ═══════════════════════════════════════════

    def act5_scaling(self):
        """时间压缩(a>1)→频谱扩展，时间扩展(a<1)→频谱压缩"""

        title = Text("性质四: 尺度变换", font_size=40, color=TITLE_COLOR)
        title.to_edge(UP, buff=0.3)
        formula = CMath(
            r"f(at) \;\xrightarrow{\mathcal{F}}\;"
            r"\frac{1}{|a|}F\!\left(\frac{\omega}{a}\right)",
            font_size=36, color=HIGHLIGHT_COLOR,
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), Write(formula), run_time=1.5)
        self.wait(0.5)

        winding_axes, ref_circle = self._create_winding_axes()
        spectrum_axes = self._create_spectrum_axes(omega_max=12, mag_max=0.8)
        panel_labels = self._setup_dual_panels(winding_axes, spectrum_axes, ref_circle)

        omega_tracker = ValueTracker(0)

        # ── a=1: 原始 ──
        ft_a1 = FTLookup(signal_main, omega_max=12)
        spectrum_orig = always_redraw(
            lambda: self._get_spectrum_trace(ft_a1, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_orig.set_color(SIGNAL_B_COLOR).set_stroke(width=2.5)
        wound_curve = always_redraw(
            lambda: self._get_wound_curve(signal_main, omega_tracker.get_value(), winding_axes)
        )
        cent_dot = always_redraw(
            lambda: self._get_centroid_dot(signal_main, omega_tracker.get_value(), winding_axes)
        )
        self.add(spectrum_orig, wound_curve, cent_dot)

        orig_label = CMath(r"a=1\ \text{(原始信号)}", font_size=24, color=SIGNAL_B_COLOR)
        orig_label.to_edge(DOWN, buff=0.4)
        self.play(Write(orig_label), run_time=0.6)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(12),
            run_time=4.5,
            rate_func=rate_functions.linear,
        )
        self.wait(1.0)

        # ── a=2: 时间压缩 → 频谱扩展 ──
        self.play(
            FadeOut(wound_curve), FadeOut(cent_dot),
            FadeOut(spectrum_orig), FadeOut(orig_label),
            run_time=0.5,
        )

        def sig_a2(t):
            return signal_scaled(t, 2.0)

        ft_a2 = FTLookup(sig_a2, omega_max=12)
        omega_tracker.set_value(0)

        spectrum_a2 = always_redraw(
            lambda: self._get_spectrum_trace(ft_a2, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_a2.set_color(SIGNAL_A_COLOR).set_stroke(width=2.5)
        wound_a2 = always_redraw(
            lambda: self._get_wound_curve(sig_a2, omega_tracker.get_value(), winding_axes)
        )
        wound_a2.set_color(SIGNAL_A_COLOR)
        cent_a2 = always_redraw(
            lambda: self._get_centroid_dot(sig_a2, omega_tracker.get_value(), winding_axes)
        )
        cent_a2[0].set_color(SIGNAL_A_COLOR); cent_a2[1].set_color(SIGNAL_A_COLOR)
        self.add(spectrum_a2, wound_a2, cent_a2)

        comp_label = CMath(
            r"a=2\ \text{(时间压缩 → 频谱扩展两倍)}",
            font_size=24, color=SIGNAL_A_COLOR,
        )
        comp_label.to_edge(DOWN, buff=0.4)
        self.play(Write(comp_label), run_time=0.6)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(12),
            run_time=4.5,
            rate_func=rate_functions.linear,
        )
        self.wait(1.0)

        # ── a=0.5: 时间扩展 → 频谱压缩 ──
        self.play(
            FadeOut(wound_a2), FadeOut(cent_a2),
            FadeOut(spectrum_a2), FadeOut(comp_label),
            run_time=0.5,
        )

        def sig_a05(t):
            return signal_scaled(t, 0.5)

        ft_a05 = FTLookup(sig_a05, omega_max=12)
        omega_tracker.set_value(0)

        spectrum_a05 = always_redraw(
            lambda: self._get_spectrum_trace(ft_a05, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_a05.set_color(SPECTRUM_COLOR).set_stroke(width=2.5)
        wound_a05 = always_redraw(
            lambda: self._get_wound_curve(sig_a05, omega_tracker.get_value(), winding_axes)
        )
        wound_a05.set_color(SPECTRUM_COLOR)
        cent_a05 = always_redraw(
            lambda: self._get_centroid_dot(sig_a05, omega_tracker.get_value(), winding_axes)
        )
        cent_a05[0].set_color(SPECTRUM_COLOR); cent_a05[1].set_color(SPECTRUM_COLOR)
        self.add(spectrum_a05, wound_a05, cent_a05)

        exp_label = CMath(
            r"a=0.5\ \text{(时间扩展 → 频谱压缩一半)}",
            font_size=24, color=SPECTRUM_COLOR,
        )
        exp_label.to_edge(DOWN, buff=0.4)
        self.play(Write(exp_label), run_time=0.6)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(12),
            run_time=4.5,
            rate_func=rate_functions.linear,
        )
        self.wait(1.5)

        self.play(
            FadeOut(VGroup(
                wound_a05, cent_a05, spectrum_a05, exp_label,
                title, formula, panel_labels,
                winding_axes, spectrum_axes, ref_circle,
            )),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第6幕: 卷积定理
    # ═══════════════════════════════════════════

    def act6_convolution(self):
        """矩形脉冲卷积 → 三角波 ↔ 频谱相乘 → sinc²"""

        title = Text("性质五: 卷积定理", font_size=40, color=TITLE_COLOR)
        title.to_edge(UP, buff=0.3)
        formula = CMath(
            r"f_1(t) * f_2(t) \;\xrightarrow{\mathcal{F}}\; F_1(\omega)\,F_2(\omega)",
            font_size=34, color=HIGHLIGHT_COLOR,
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), Write(formula), run_time=1.5)
        self.wait(0.5)

        winding_axes, ref_circle = self._create_winding_axes()
        spectrum_axes = self._create_spectrum_axes(omega_max=5, mag_max=0.3)
        panel_labels = self._setup_dual_panels(winding_axes, spectrum_axes, ref_circle)

        def rect1(t):
            return signal_rect(t, center=0.2, width=0.15)

        def rect2(t):
            return signal_rect(t, center=0.35, width=0.2)

        ft_r1 = FTLookup(rect1, omega_max=5)
        ft_r2 = FTLookup(rect2, omega_max=5)
        ft_conv = FTLookup(signal_convolved, omega_max=5)
        omega_tracker = ValueTracker(0)

        # 两个矩形的缠绕
        wound_r1 = always_redraw(
            lambda: self._get_wound_curve(rect1, omega_tracker.get_value(), winding_axes)
        )
        wound_r1.set_color(SIGNAL_A_COLOR)
        wound_r2 = always_redraw(
            lambda: self._get_wound_curve(rect2, omega_tracker.get_value(), winding_axes)
        )
        wound_r2.set_color(SIGNAL_B_COLOR)

        # 卷积结果的缠绕
        wound_conv = always_redraw(
            lambda: self._get_wound_curve(signal_convolved, omega_tracker.get_value(), winding_axes)
        )
        wound_conv.set_color(HIGHLIGHT_COLOR)
        cent_conv = always_redraw(
            lambda: self._get_centroid_dot(signal_convolved, omega_tracker.get_value(), winding_axes)
        )
        cent_conv[0].set_color(HIGHLIGHT_COLOR); cent_conv[1].set_color(HIGHLIGHT_COLOR)

        # 频谱
        spectrum_r1 = always_redraw(
            lambda: self._get_spectrum_trace(ft_r1, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_r1.set_color(SIGNAL_A_COLOR).set_stroke(width=1.8)
        spectrum_r2 = always_redraw(
            lambda: self._get_spectrum_trace(ft_r2, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_r2.set_color(SIGNAL_B_COLOR).set_stroke(width=1.8)
        spectrum_conv = always_redraw(
            lambda: self._get_spectrum_trace(ft_conv, omega_tracker.get_value(), spectrum_axes)
        )
        spectrum_conv.set_color(HIGHLIGHT_COLOR).set_stroke(width=3.0)

        self.add(wound_r1, wound_r2, wound_conv, cent_conv)
        self.add(spectrum_r1, spectrum_r2, spectrum_conv)

        conv_desc = Text(
            "矩形脉冲卷积 = 三角波 (缠绕机中) ↔ 频谱相乘 = sinc² (右侧)",
            font_size=22, color=WHITE,
        )
        conv_desc.to_edge(DOWN, buff=0.4)
        self.play(Write(conv_desc), run_time=0.8)
        self.wait(0.5)

        self.play(
            omega_tracker.animate.set_value(4.5),
            run_time=5.0,
            rate_func=rate_functions.linear,
        )
        self.wait(1.0)

        duality = CMath(
            r"\text{时域卷积} = \text{频域乘积}",
            font_size=30, color=UNWIND_COLOR,
        )
        duality.to_edge(DOWN, buff=0.4)
        self.play(FadeOut(conv_desc), Write(duality), run_time=0.8)
        self.wait(2.0)

        self.play(
            FadeOut(VGroup(
                wound_r1, wound_r2, wound_conv, cent_conv,
                spectrum_r1, spectrum_r2, spectrum_conv, duality,
                title, formula, panel_labels,
                winding_axes, spectrum_axes, ref_circle,
            )),
            run_time=1.0,
        )

    # ═══════════════════════════════════════════
    #  第7幕: 总结
    # ═══════════════════════════════════════════

    def act7_outro(self):
        """6条性质紧凑网格 + 致谢"""

        title = Text("傅里叶变换性质总结", font_size=44, color=TITLE_COLOR)
        title.to_edge(UP, buff=0.4)
        self.play(Write(title), run_time=1.0)
        self.wait(0.5)

        properties = [
            (r"\text{线性}", r"a_1f_1+a_2f_2 \leftrightarrow a_1F_1+a_2F_2"),
            (r"\text{时移}", r"f(t-t_0) \leftrightarrow e^{-j\omega t_0}F(\omega)"),
            (r"\text{频移}", r"f(t)e^{j\omega_c t} \leftrightarrow F(\omega-\omega_c)"),
            (r"\text{尺度变换}", r"f(at) \leftrightarrow \frac{1}{|a|}F(\frac{\omega}{a})"),
            (r"\text{卷积定理}", r"f_1*f_2 \leftrightarrow F_1 F_2"),
            (r"\text{对偶性}", r"F(t) \leftrightarrow 2\pi f(-\omega)"),
        ]

        grid = VGroup()
        for name, eq in properties:
            item = VGroup(
                CMath(name, font_size=28, color=HIGHLIGHT_COLOR),
                CMath(eq, font_size=22, color=WHITE),
            )
            item.arrange(DOWN, buff=0.12)
            grid.add(item)

        grid.arrange_in_grid(rows=3, cols=2, buff=0.7)
        grid.move_to(ORIGIN).shift(DOWN * 0.2)

        self.play(
            LaggedStart(*[FadeIn(item, shift=UP * 0.3) for item in grid],
                       lag_ratio=0.2),
            run_time=3.0,
        )
        self.wait(2.5)

        self.play(FadeOut(grid), FadeOut(title), run_time=1.0)

        thanks = Text("谢谢观看 喵~", font_size=48, color=WHITE)
        sub_thanks = Text(
            "傅里叶变换 — 缠绕机的魔法",
            font_size=28, color=GRAY,
        )
        sub_thanks.next_to(thanks, DOWN, buff=0.3)
        self.play(Write(thanks), run_time=1.0)
        self.play(Write(sub_thanks), run_time=0.8)
        self.wait(2.5)
        self.play(FadeOut(thanks), FadeOut(sub_thanks), run_time=1.0)


# ═══════════════════════════════════════════
#  快速测试入口
# ═══════════════════════════════════════════

if __name__ == "__main__":
    from manim import config
    config.pixel_height = 720
    config.pixel_width = 1280
    config.frame_rate = 30
