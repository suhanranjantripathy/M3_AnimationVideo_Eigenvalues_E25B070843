"""
Scene 1: Hook and Motivation
Visualizes chaotic vector deformation under matrix transformation,
the opening frame with student details, and the discovery of invariant directions.
Duration matched to audio: ~46.3s
"""

from manim import *
import numpy as np

class Scene1Hook(Scene):
    def construct(self):
        # 1. Opening Frame (Mandatory Deliverable Requirement)
        course_tag = Text("LINEAR ALGEBRA AND CALCULUS (M3)", font_size=24, color=GRAY_B)
        main_title = Text("Eigenvalues & Eigenvectors", font_size=46, color=YELLOW, weight=BOLD)
        subtitle = Text("Uncovering the Invariant Backbone of Linear Transformations", font_size=22, color=BLUE_B)
        
        student_box = Rectangle(width=8.0, height=1.4, color=BLUE_E, fill_color="#0d1b2a", fill_opacity=0.85)
        name_text = Text("Student: Suhan Ranjan Tripathy", font_size=24, color=WHITE)
        id_text = Text("Student ID: E25B070843", font_size=22, color=GREEN_B)
        student_info = VGroup(name_text, id_text).arrange(DOWN, buff=0.2).move_to(student_box.get_center())
        card = VGroup(student_box, student_info)
        
        opening_group = VGroup(course_tag, main_title, subtitle, card).arrange(DOWN, buff=0.35)
        
        self.play(FadeIn(course_tag, shift=UP*0.3), run_time=1.0)
        self.play(Write(main_title), run_time=1.5)
        self.play(FadeIn(subtitle), FadeIn(card), run_time=1.5)
        self.wait(5.0)
        self.play(FadeOut(opening_group), run_time=1.2)
        
        # 2. Dynamic Plane and Real-World Motivation
        plane = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={"stroke_color": TEAL_E, "stroke_width": 1.5, "stroke_opacity": 0.4}
        )
        self.play(Create(plane), run_time=1.5)
        
        hook_title = Text("What happens when space transforms?", font_size=30, color=WHITE).to_edge(UP)
        self.play(Write(hook_title), run_time=1.2)
        
        # Generate a radial fan of 12 vectors
        angles = np.linspace(0, 2*np.pi, 12, endpoint=False)
        vectors = VGroup()
        colors = [RED_B, ORANGE, GREEN_B, PURPLE_B, PINK, BLUE_C] * 2
        for theta, col in zip(angles, colors):
            v_end = 2.0 * np.array([np.cos(theta), np.sin(theta), 0])
            vec = Arrow(ORIGIN, v_end, buff=0, color=col, stroke_width=3.5, max_tip_length_to_length_ratio=0.2)
            vectors.add(vec)
            
        self.play(LaggedStart(*[GrowArrow(v) for v in vectors], lag_ratio=0.08), run_time=2.0)
        self.wait(1.5)
        
        # 3. Apply a shearing/stretching transformation matrix
        # Let matrix be [[1.5, 0.8], [0.3, 1.2]]
        mat = np.array([[1.5, 0.8], [0.3, 1.2]])
        transformed_vectors = VGroup()
        for v in vectors:
            old_tip = v.get_end()
            new_tip = np.array([
                mat[0, 0] * old_tip[0] + mat[0, 1] * old_tip[1],
                mat[1, 0] * old_tip[0] + mat[1, 1] * old_tip[1],
                0
            ])
            transformed_vectors.add(Arrow(ORIGIN, new_tip, buff=0, color=v.get_color(), stroke_width=3.5))
            
        chaos_label = Text("Most vectors rotate & get knocked off their line!", font_size=24, color=RED_B).next_to(hook_title, DOWN)
        self.play(
            Transform(vectors, transformed_vectors),
            FadeIn(chaos_label),
            run_time=3.5
        )
        self.wait(4.0)
        
        # 4. Highlight the invariant direction
        self.play(FadeOut(chaos_label), run_time=0.8)
        
        # The dominant eigenvector of [[1.5, 0.8], [0.3, 1.2]] is approx direction [0.93, 0.36]
        # Let's show an explicit invariant line
        eig_line = Line(start=[-6, -2.32, 0], end=[6, 2.32, 0], color=YELLOW, stroke_width=4.5)
        eig_label = Text("Invariant Direction: No rotation!", font_size=26, color=YELLOW, weight=BOLD).next_to(hook_title, DOWN)
        
        eig_vector = Arrow(ORIGIN, [2.5, 0.967, 0], buff=0, color=YELLOW, stroke_width=5)
        
        self.play(
            Create(eig_line),
            GrowArrow(eig_vector),
            Write(eig_label),
            vectors.animate.set_opacity(0.25),
            run_time=2.5
        )
        self.wait(3.5)
        
        # Animate the invariant vector stretching purely along its line
        stretched_eig = Arrow(ORIGIN, [4.5, 1.74, 0], buff=0, color=YELLOW, stroke_width=5)
        stretch_note = Text("Only Stretches by Factor λ (Eigenvalue)", font_size=24, color=GOLD_A).next_to(eig_label, DOWN)
        
        self.play(
            Transform(eig_vector, stretched_eig),
            FadeIn(stretch_note),
            run_time=3.0
        )
        self.wait(4.5)
        
        # Final takeaway teaser
        reveal_box = Rectangle(width=10.0, height=1.3, color=YELLOW_B, fill_color="#101820", fill_opacity=0.95).move_to(DOWN*2.5)
        reveal_text = Text("Eigenvectors: The Hidden Directional Backbone", font_size=28, color=YELLOW, weight=BOLD).move_to(reveal_box)
        reveal_group = VGroup(reveal_box, reveal_text)
        
        self.play(FadeIn(reveal_group, shift=UP*0.3), run_time=1.5)
        self.wait(4.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.5)
        self.wait(0.5)
