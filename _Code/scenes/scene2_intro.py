"""
Scene 2: Concept Introduction and Formal Definition
Contrasts generic vector rotation vs eigenvector collinear scaling.
Presents formal definition A v = λ v and the meaning of λ.
Duration matched to audio: ~55.5s
"""

from manim import *

class Scene2Intro(Scene):
    def construct(self):
        # 1. Section Title
        sec_title = Text("Formal Definition & The Core Equation", font_size=34, color=BLUE_B, weight=BOLD).to_edge(UP)
        underline = Line(start=LEFT*4, end=RIGHT*4, color=BLUE_D).next_to(sec_title, DOWN, buff=0.15)
        self.play(FadeIn(sec_title, shift=DOWN*0.2), Create(underline), run_time=1.2)
        self.wait(3.5)
        
        # 2. Side-by-side comparison boxes
        left_box = RoundedRectangle(corner_radius=0.2, width=5.5, height=4.2, color=RED_E, fill_color="#1a1118", fill_opacity=0.7).shift(LEFT*3.3 + DOWN*0.4)
        right_box = RoundedRectangle(corner_radius=0.2, width=5.5, height=4.2, color=GREEN_E, fill_color="#0e1f18", fill_opacity=0.7).shift(RIGHT*3.3 + DOWN*0.4)
        
        left_header = Text("Typical Vector x", font_size=22, color=RED_B, weight=BOLD).next_to(left_box.get_top(), DOWN, buff=0.25)
        right_header = Text("Eigenvector v", font_size=22, color=GREEN_B, weight=BOLD).next_to(right_box.get_top(), DOWN, buff=0.25)
        
        self.play(
            FadeIn(left_box), FadeIn(right_box),
            Write(left_header), Write(right_header),
            run_time=1.5
        )
        
        # Left animation: vector rotating
        origin_l = left_box.get_center() + DOWN*0.6
        vec_x = Arrow(origin_l, origin_l + [1.8, 0.4, 0], buff=0, color=RED_B, stroke_width=4)
        lbl_x = Text("x", font_size=20, color=RED_B).next_to(vec_x.get_end(), RIGHT, buff=0.1)
        
        ax_vec = Arrow(origin_l, origin_l + [-0.8, 1.9, 0], buff=0, color=ORANGE, stroke_width=4)
        lbl_ax = Text("Ax (Rotated!)", font_size=20, color=ORANGE).next_to(ax_vec.get_end(), UP, buff=0.1)
        
        # Right animation: vector stretching along line
        origin_r = right_box.get_center() + DOWN*0.6
        axis_line = Line(origin_r + [-2.0, -1.0, 0], origin_r + [2.0, 1.0, 0], color=GRAY_D, stroke_width=2, stroke_opacity=0.6)
        vec_v = Arrow(origin_r, origin_r + [1.2, 0.6, 0], buff=0, color=GREEN_B, stroke_width=4)
        lbl_v = Text("v", font_size=20, color=GREEN_B).next_to(vec_v.get_end(), DR, buff=0.1)
        
        av_vec = Arrow(origin_r, origin_r + [2.4, 1.2, 0], buff=0, color=YELLOW, stroke_width=4)
        lbl_av = Text("Av = λv (Same Line!)", font_size=20, color=YELLOW).next_to(av_vec.get_end(), UR, buff=0.1)
        
        self.play(GrowArrow(vec_x), FadeIn(lbl_x), GrowArrow(vec_v), FadeIn(lbl_v), Create(axis_line), run_time=1.5)
        self.wait(3.5)
        self.play(Transform(vec_x, ax_vec), Transform(lbl_x, lbl_ax), Transform(vec_v, av_vec), Transform(lbl_v, lbl_av), run_time=2.5)
        self.wait(7.5)
        
        # 3. Transition to Core Equation Card
        self.play(
            FadeOut(left_box), FadeOut(right_box), FadeOut(left_header), FadeOut(right_header),
            FadeOut(vec_x), FadeOut(lbl_x), FadeOut(vec_v), FadeOut(lbl_v), FadeOut(axis_line),
            run_time=1.2
        )
        
        eq_box = RoundedRectangle(corner_radius=0.25, width=9.5, height=2.2, color=YELLOW_B, fill_color="#0b1728", fill_opacity=0.9).shift(UP*0.5)
        eq_text = Text("A v  =  λ v", font_size=48, color=YELLOW, weight=BOLD).move_to(eq_box.get_center() + UP*0.35)
        
        lbl_matrix = Text("A: n×n Matrix", font_size=18, color=BLUE_B).shift(LEFT*2.8 + UP*0.1)
        lbl_eigvec = Text("v: Eigenvector (v ≠ 0)", font_size=18, color=GREEN_B).shift(ORIGIN + UP*0.1)
        lbl_eigval = Text("λ: Eigenvalue (Scalar)", font_size=18, color=ORANGE).shift(RIGHT*2.8 + UP*0.1)
        
        self.play(FadeIn(eq_box), Write(eq_text), run_time=1.5)
        self.play(FadeIn(lbl_matrix), FadeIn(lbl_eigvec), FadeIn(lbl_eigval), run_time=1.5)
        self.wait(9.0)
        
        # 4. Two Vital Rules
        rule_box = Rectangle(width=10.5, height=2.2, color=GRAY_E, fill_color="#080e18", fill_opacity=0.85).shift(DOWN*2.0)
        r1 = Text("1. Eigenvector v must be non-zero (v ≠ 0): zero vector is trivial.", font_size=20, color=WHITE).shift(DOWN*1.4)
        r2 = Text("2. Eigenvalue λ is a scalar: determines stretch (>0), flip (<0), or collapse (=0).", font_size=20, color=GOLD_A).shift(DOWN*2.1)
        
        self.play(FadeIn(rule_box), FadeIn(r1), FadeIn(r2), run_time=2.0)
        self.wait(14.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.2)
        self.wait(0.5)
