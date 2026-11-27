"""
Scene 4: Step-by-Step Worked Example
Comprehensive mathematical derivation of eigenvalues and eigenvectors for A = [[2,1],[1,2]],
showing characteristic equation, determinant condition, factoring, and null spaces.
Duration matched to audio: ~104.6s
"""

from manim import *

class Scene4Example(Scene):
    def construct(self):
        # 1. Header
        header = Text("Step-by-Step Calculation: Matrix A = [[2, 1], [1, 2]]", font_size=30, color=BLUE_B, weight=BOLD).to_edge(UP)
        underline = Line(start=LEFT*5, end=RIGHT*5, color=BLUE_D).next_to(header, DOWN, buff=0.15)
        self.play(FadeIn(header, shift=DOWN*0.2), Create(underline), run_time=1.2)
        self.wait(3.0)
        
        # 2. Phase 1: Characteristic Equation Setup
        card1 = RoundedRectangle(corner_radius=0.2, width=11.0, height=2.0, color=TEAL_D, fill_color="#0a1420", fill_opacity=0.9).shift(UP*1.2)
        t_step1 = Text("Step 1: The Characteristic Equation", font_size=20, color=TEAL_B, weight=BOLD).next_to(card1.get_top(), DOWN, buff=0.2)
        
        formula_setup = Text("A v = λ v   ⟺   (A - λ I) v = 0", font_size=26, color=YELLOW).next_to(t_step1, DOWN, buff=0.25)
        note_nontrivial = Text("For non-zero v, (A - λ I) must collapse space ⟹ det(A - λ I) = 0", font_size=18, color=GRAY_B).next_to(formula_setup, DOWN, buff=0.2)
        
        step1_group = VGroup(card1, t_step1, formula_setup, note_nontrivial)
        self.play(FadeIn(step1_group), run_time=1.5)
        self.wait(14.0)
        
        # 3. Phase 2: Determinant Expansion & Factoring
        card2 = RoundedRectangle(corner_radius=0.2, width=11.0, height=2.4, color=YELLOW_E, fill_color="#141820", fill_opacity=0.9).shift(DOWN*1.4)
        t_step2 = Text("Step 2: Solve the Characteristic Polynomial", font_size=20, color=YELLOW_B, weight=BOLD).next_to(card2.get_top(), DOWN, buff=0.2)
        
        det_eq = Text("det [ 2-λ    1   ]  =  (2-λ)² - (1)(1)  =  0\n    [  1    2-λ  ]", font_size=22, color=WHITE).next_to(t_step2, DOWN, buff=0.2)
        poly_expand = Text("λ² - 4λ + 3  =  (λ - 3)(λ - 1)  =  0", font_size=24, color=GOLD_A).next_to(det_eq, DOWN, buff=0.2)
        
        step2_group = VGroup(card2, t_step2, det_eq, poly_expand)
        self.play(FadeIn(step2_group), run_time=1.5)
        self.wait(15.0)
        
        # Eigenvalues Result Banner
        eigval_banner = RoundedRectangle(corner_radius=0.15, width=6.5, height=1.1, color=GREEN_B, fill_color="#0e2a1b", fill_opacity=0.95).shift(DOWN*1.4)
        eigval_text = Text("Eigenvalues:  λ₁ = 3 ,   λ₂ = 1", font_size=26, color=GREEN_A, weight=BOLD).move_to(eigval_banner)
        eigval_group = VGroup(eigval_banner, eigval_text)
        
        self.play(Transform(step2_group, eigval_group), run_time=1.5)
        self.wait(10.0)
        
        # Clear for Null Space Solutions
        self.play(FadeOut(step1_group), FadeOut(step2_group), run_time=1.0)
        
        # 4. Phase 3: Solve for Eigenvector 1 (λ₁ = 3)
        box_ev1 = RoundedRectangle(corner_radius=0.2, width=5.6, height=4.6, color=YELLOW_D, fill_color="#181c24", fill_opacity=0.85).shift(LEFT*3.1 + DOWN*0.4)
        title_ev1 = Text("Eigenvector 1 (λ₁ = 3)", font_size=22, color=YELLOW, weight=BOLD).next_to(box_ev1.get_top(), DOWN, buff=0.25)
        
        calc_ev1_1 = Text("Solve (A - 3 I) v = 0:", font_size=18, color=GRAY_B).next_to(title_ev1, DOWN, buff=0.25)
        calc_ev1_2 = Text("[ -1   1 ] [ x ]   [ 0 ]\n[  1  -1 ] [ y ] = [ 0 ]", font_size=20, color=WHITE).next_to(calc_ev1_1, DOWN, buff=0.2)
        calc_ev1_3 = Text("⟹ -x + y = 0   ⟹   y = x", font_size=20, color=GOLD_A).next_to(calc_ev1_2, DOWN, buff=0.25)
        
        res_ev1 = Text("v₁ = [ 1 ]\n     [ 1 ]\n(Scale Factor = 3×)", font_size=22, color=YELLOW, weight=BOLD).next_to(calc_ev1_3, DOWN, buff=0.25)
        group_ev1 = VGroup(box_ev1, title_ev1, calc_ev1_1, calc_ev1_2, calc_ev1_3, res_ev1)
        
        self.play(FadeIn(group_ev1), run_time=1.5)
        self.wait(20.0)
        
        # 5. Phase 4: Solve for Eigenvector 2 (λ₂ = 1)
        box_ev2 = RoundedRectangle(corner_radius=0.2, width=5.6, height=4.6, color=GREEN_D, fill_color="#0e1f18", fill_opacity=0.85).shift(RIGHT*3.1 + DOWN*0.4)
        title_ev2 = Text("Eigenvector 2 (λ₂ = 1)", font_size=22, color=GREEN_B, weight=BOLD).next_to(box_ev2.get_top(), DOWN, buff=0.25)
        
        calc_ev2_1 = Text("Solve (A - 1 I) v = 0:", font_size=18, color=GRAY_B).next_to(title_ev2, DOWN, buff=0.25)
        calc_ev2_2 = Text("[ 1   1 ] [ x ]   [ 0 ]\n[ 1   1 ] [ y ] = [ 0 ]", font_size=20, color=WHITE).next_to(calc_ev2_1, DOWN, buff=0.2)
        calc_ev2_3 = Text("⟹ x + y = 0   ⟹   y = -x", font_size=20, color=GREEN_A).next_to(calc_ev2_2, DOWN, buff=0.25)
        
        res_ev2 = Text("v₂ = [ -1 ]\n     [  1 ]\n(Scale Factor = 1×)", font_size=22, color=GREEN_B, weight=BOLD).next_to(calc_ev2_3, DOWN, buff=0.25)
        group_ev2 = VGroup(box_ev2, title_ev2, calc_ev2_1, calc_ev2_2, calc_ev2_3, res_ev2)
        
        self.play(FadeIn(group_ev2), run_time=1.5)
        self.wait(20.0)
        
        # Summary verification
        check_text = Text("Verification: A v₁ = 3 v₁  and  A v₂ = 1 v₂ (Both verified!)", font_size=20, color=WHITE).to_edge(DOWN)
        self.play(Write(check_text), run_time=1.2)
        self.wait(10.0)
        
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.2)
        self.wait(0.5)
