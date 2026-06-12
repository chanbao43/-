from manim import *

CT = TexTemplate(
    tex_compiler="xelatex",
    output_format=".xdv",
    preamble=r"\usepackage{amsmath}\usepackage{amssymb}\usepackage{fontspec}\setmainfont{Microsoft YaHei}",
)

class TestChineseMath(Scene):
    def construct(self):
        self.camera.background_color = "#1a1a2e"
        m = MathTex(
            r"F(\omega)=\int f(t)e^{-j\omega t}dt\quad\text{傅里叶变换}",
            tex_template=CT, font_size=48, color=WHITE
        )
        self.add(m)
        self.wait(1)

if __name__ == "__main__":
    from manim import config
    config.quality = "low_quality"
    scene = TestChineseMath()
    scene.render()
