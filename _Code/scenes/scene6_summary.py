"""
Scene 6: Summary and Closing Credits
Displays 3 core takeaways and mandatory closing frame with student details,
academic references, and AI tool disclosures.
Duration matched to audio: ~43.1s
"""

from manim import *

class Scene6Summary(Scene):
    def construct(self):
        # 1. Section Header
        header = Text("Summary: 3 Core Takeaways", font_size=34, color=YELLOW, weight=BOLD).to_edge(UP)
        underline = Line(start=LEFT*4, end=RIGHT*4, color=YELLOW_D).next_to(header, DOWN, buff=0.15)
        self.play(FadeIn(header, shift=DOWN*0.2), Create(underline), run_time=1.2)
        
        # 2. 3 Takeaway Cards
        card1 = RoundedRectangle(corner_radius=0.15, width=11.2, height=1.3, color=BLUE_D, fill_color="#0a1626", fill_opacity=0.9).shift(UP*1.1)
        t1_title = Text("1. Geometric Nature:", font_size=20, color=BLUE_B, weight=BOLD).shift(LEFT*3.8 + UP*1.1)
        t1_desc = Text("Eigenvectors are invariant axes that experience pure scaling (no tilt).", font_size=19, color=WHITE).next_to(t1_title, RIGHT, buff=0.2)
        g1 = VGroup(card1, t1_title, t1_desc)
        
        card2 = RoundedRectangle(corner_radius=0.15, width=11.2, height=1.3, color=GREEN_D, fill_color="#0a1f18", fill_opacity=0.9).shift(DOWN*0.35)
        t2_title = Text("2. Algebraic Recipe:", font_size=20, color=GREEN_B, weight=BOLD).shift(LEFT*3.8 + DOWN*0.35)
        t2_desc = Text("Found via det(A - λ I) = 0, followed by solving the null space.", font_size=19, color=WHITE).next_to(t2_title, RIGHT, buff=0.2)
        g2 = VGroup(card2, t2_title, t2_desc)
        
        card3 = RoundedRectangle(corner_radius=0.15, width=11.2, height=1.3, color=ORANGE, fill_color="#26180a", fill_opacity=0.9).shift(DOWN*1.8)
        t3_title = Text("3. Matrix Powers:", font_size=20, color=GOLD_A, weight=BOLD).shift(LEFT*3.8 + DOWN*1.8)
        t3_desc = Text("The eigenbasis decouples multi-variable systems: Aᵏ v = λᵏ v.", font_size=19, color=WHITE).next_to(t3_title, RIGHT, buff=0.2)
        g3 = VGroup(card3, t3_title, t3_desc)
        
        self.play(FadeIn(g1, shift=UP*0.2), run_time=1.2)
        self.wait(2.5)
        self.play(FadeIn(g2, shift=UP*0.2), run_time=1.2)
        self.wait(2.5)
        self.play(FadeIn(g3, shift=UP*0.2), run_time=1.2)
        self.wait(4.0)
        
        # 3. Transition to Closing Frame (Mandatory Requirement)
        self.play(FadeOut(header), FadeOut(underline), FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=1.0)
        
        closing_box = RoundedRectangle(corner_radius=0.25, width=11.5, height=5.6, color=BLUE_B, fill_color="#07111e", fill_opacity=0.95)
        c_title = Text("Linear Algebra & Calculus (M3) • Project Option 1", font_size=24, color=GRAY_B).next_to(closing_box.get_top(), DOWN, buff=0.3)
        c_concept = Text("Concept: Eigenvalues and Eigenvectors", font_size=30, color=YELLOW, weight=BOLD).next_to(c_title, DOWN, buff=0.2)
        
        c_student = Text("Suhan Ranjan Tripathy  |  ID: E25B070843", font_size=24, color=WHITE, weight=BOLD).next_to(c_concept, DOWN, buff=0.35)
        
        c_ref_title = Text("References & Academic Sources:", font_size=18, color=TEAL_B, weight=BOLD).next_to(c_student, DOWN, buff=0.3)
        c_ref = Text("1. Gilbert Strang - Linear Algebra and Its Applications  |  2. 3Blue1Brown - Essence of Linear Algebra", font_size=16, color=GRAY_A).next_to(c_ref_title, DOWN, buff=0.15)
        
        c_ai_title = Text("Tools & AI Disclosure:", font_size=17, color=ORANGE, weight=BOLD).next_to(c_ref, DOWN, buff=0.25)
        c_ai = Text("Visuals rendered using Manim Community v0.22.1. Narration synthesized with Edge-TTS.", font_size=15, color=GRAY_B).next_to(c_ai_title, DOWN, buff=0.12)
        
        closing_group = VGroup(closing_box, c_title, c_concept, c_student, c_ref_title, c_ref, c_ai_title, c_ai)
        self.play(FadeIn(closing_group), run_time=1.5)
        self.wait(8.0)
        self.play(FadeOut(closing_group), run_time=1.5)
        self.wait(0.5)
