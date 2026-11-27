"""
Scene 5: Geometric Interpretation & Matrix Powers
Shows orthogonal eigenbasis, decoupling of coordinates, matrix powers A^k,
and real-world applications in PageRank, vibration modes, and PCA.
Duration matched to audio: ~66.5s
"""

from manim import *
import numpy as np

class Scene5Interpretation(Scene):
    def construct(self):
        # 1. Header
        header = Text("Interpretation: The Power of the Eigenbasis", font_size=32, color=YELLOW, weight=BOLD).to_edge(UP)
        underline = Line(start=LEFT*4.5, end=RIGHT*4.5, color=YELLOW_D).next_to(header, DOWN, buff=0.15)
        self.play(FadeIn(header, shift=DOWN*0.2), Create(underline), run_time=1.2)
        
        # 2. NumberPlane and Eigenbasis
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-3.5, 3.5, 1],
            background_line_style={"stroke_color": TEAL_E, "stroke_width": 1.2, "stroke_opacity": 0.35}
        )
        self.play(Create(plane), run_time=1.2)
        
        # Eigenvectors v1 and v2
        ev1 = Arrow(ORIGIN, [1.5, 1.5, 0], buff=0, color=YELLOW, stroke_width=4.5)
        lbl_ev1 = Text("v₁ = [1, 1]ᵀ (λ₁=3)", font_size=18, color=YELLOW, weight=BOLD).next_to(ev1.get_end(), UR, buff=0.1)
        
        ev2 = Arrow(ORIGIN, [-1.5, 1.5, 0], buff=0, color=GREEN_B, stroke_width=4.5)
        lbl_ev2 = Text("v₂ = [-1, 1]ᵀ (λ₂=1)", font_size=18, color=GREEN_B, weight=BOLD).next_to(ev2.get_end(), UL, buff=0.1)
        
        self.play(GrowArrow(ev1), FadeIn(lbl_ev1), GrowArrow(ev2), FadeIn(lbl_ev2), run_time=1.8)
        self.wait(2.5)
        
        # 3. Arbitrary vector decomposition: w = c1 v1 + c2 v2
        w_vec = Arrow(ORIGIN, [2.5, 0.5, 0], buff=0, color=RED_B, stroke_width=4.5)
        lbl_w = Text("Arbitrary State w", font_size=18, color=RED_B, weight=BOLD).next_to(w_vec.get_end(), DR, buff=0.1)
        self.play(GrowArrow(w_vec), FadeIn(lbl_w), run_time=1.5)
        self.wait(2.5)
        
        # Formula card: Decoupling and Matrix Powers
        power_box = RoundedRectangle(corner_radius=0.2, width=9.0, height=2.0, color=BLUE_B, fill_color="#091424", fill_opacity=0.9).to_edge(DOWN).shift(UP*0.2)
        f1 = Text("Any vector:  w = c₁ v₁ + c₂ v₂", font_size=20, color=WHITE).shift(DOWN*2.0)
        f2 = Text("Matrix Power:  Aᵏ w = c₁ (3ᵏ) v₁ + c₂ (1ᵏ) v₂", font_size=22, color=YELLOW, weight=BOLD).shift(DOWN*2.6)
        power_group = VGroup(power_box, f1, f2)
        
        self.play(FadeIn(power_group), run_time=1.5)
        self.wait(4.0)
        
        # 4. Animate Repeated Applications (k = 1, 2, 3) pulling vector toward v1
        # A = [[2,1],[1,2]]
        mat = np.array([[2.0, 1.0], [1.0, 2.0]])
        pt = np.array([2.5, 0.5])
        
        # k=1
        pt_k1 = mat @ pt
        # Normalize slightly for visual bounds
        pt_k1_vis = pt_k1 / 2.0
        vec_k1 = Arrow(ORIGIN, [pt_k1_vis[0], pt_k1_vis[1], 0], buff=0, color=ORANGE, stroke_width=4.5)
        lbl_k1 = Text("A w (Rotating toward v₁!)", font_size=18, color=ORANGE).next_to(vec_k1.get_end(), UR, buff=0.1)
        
        self.play(Transform(w_vec, vec_k1), Transform(lbl_w, lbl_k1), run_time=2.5)
        self.wait(2.5)
        
        # k=2
        pt_k2 = mat @ pt_k1
        pt_k2_vis = pt_k2 / 5.5
        vec_k2 = Arrow(ORIGIN, [pt_k2_vis[0], pt_k2_vis[1], 0], buff=0, color=YELLOW, stroke_width=5)
        lbl_k2 = Text("A² w (Dominant 3ᵏ aligns with v₁!)", font_size=18, color=YELLOW, weight=BOLD).next_to(vec_k2.get_end(), UR, buff=0.1)
        
        self.play(Transform(w_vec, vec_k2), Transform(lbl_w, lbl_k2), run_time=2.5)
        self.wait(5.0)
        
        # 5. Real-World Applications Callout
        self.play(FadeOut(plane), FadeOut(ev1), FadeOut(ev2), FadeOut(lbl_ev1), FadeOut(lbl_ev2), FadeOut(w_vec), FadeOut(lbl_w), FadeOut(power_group), run_time=1.0)
        
        app_box = RoundedRectangle(corner_radius=0.25, width=10.5, height=3.6, color=GOLD_B, fill_color="#0b1626", fill_opacity=0.92).shift(DOWN*0.3)
        app_title = Text("Real-World Impact Across Science & Engineering", font_size=24, color=GOLD_A, weight=BOLD).next_to(app_box.get_top(), DOWN, buff=0.3)
        
        a1 = Text("• Google PageRank: Dominant eigenvector of web link transition matrix.", font_size=19, color=WHITE).shift(DOWN*0.1)
        a2 = Text("• Mechanical Engineering: Structural vibration modes & resonance frequencies.", font_size=19, color=WHITE).shift(DOWN*0.7)
        a3 = Text("• Machine Learning / PCA: Dimensionality reduction via principal axes.", font_size=19, color=WHITE).shift(DOWN*1.3)
        
        app_group = VGroup(app_box, app_title, a1, a2, a3)
        self.play(FadeIn(app_group), run_time=1.5)
        self.wait(7.0)
        
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.2)
        self.wait(0.5)
