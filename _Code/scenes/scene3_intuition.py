"""
Scene 3: Visual Intuition of Linear Transformations
3Blue1Brown style geometric visualization showing space deformation under A=[[2,1],[1,2]],
circle deforming into an ellipse, and invariant axes emerging.
Duration matched to audio: ~58.0s
"""

from manim import *
import numpy as np

class Scene3Intuition(Scene):
    def construct(self):
        # 1. Title
        title = Text("Visual Intuition: Space as an Elastic Fabric", font_size=32, color=YELLOW, weight=BOLD).to_edge(UP)
        self.play(FadeIn(title, shift=DOWN*0.2), run_time=1.0)
        
        # 2. Coordinate Grid Plane
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-3.5, 3.5, 1],
            background_line_style={"stroke_color": TEAL_E, "stroke_width": 1.2, "stroke_opacity": 0.4}
        )
        self.play(Create(plane), run_time=1.2)
        
        # Matrix indicator badge
        mat_badge = RoundedRectangle(corner_radius=0.15, width=4.0, height=1.3, color=BLUE_B, fill_color="#0b1728", fill_opacity=0.9).to_corner(UL).shift(DOWN*0.5)
        mat_text1 = Text("Matrix A =", font_size=20, color=WHITE).shift(LEFT*0.8)
        mat_text2 = Text("[ 2   1 ]\n[ 1   2 ]", font_size=20, color=YELLOW).next_to(mat_text1, RIGHT, buff=0.15)
        badge_group = VGroup(mat_badge, VGroup(mat_text1, mat_text2).move_to(mat_badge))
        self.play(FadeIn(badge_group), run_time=1.0)
        self.wait(3.5)
        
        # 3. Unit circle and radial vector fan
        circle = Circle(radius=1.2, color=WHITE, stroke_width=2.5, stroke_opacity=0.8)
        num_vecs = 16
        thetas = np.linspace(0, 2*np.pi, num_vecs, endpoint=False)
        fan_vectors = VGroup()
        colors_list = [BLUE_C, GREEN_C, YELLOW_C, RED_C] * 4
        
        for th, col in zip(thetas, colors_list):
            pt = 1.2 * np.array([np.cos(th), np.sin(th), 0])
            arrow = Arrow(ORIGIN, pt, buff=0, color=col, stroke_width=3, max_tip_length_to_length_ratio=0.22)
            fan_vectors.add(arrow)
            
        circle_label = Text("Unit Circle of Test Vectors", font_size=20, color=WHITE).to_corner(UR).shift(DOWN*0.6)
        self.play(Create(circle), LaggedStart(*[GrowArrow(a) for a in fan_vectors], lag_ratio=0.04), FadeIn(circle_label), run_time=2.0)
        self.wait(6.0)
        
        # 4. Deform space with Matrix A = [[2,1],[1,2]]
        mat = np.array([[2.0, 1.0], [1.0, 2.0]])
        
        # Create transformed vectors
        transformed_fan = VGroup()
        for v in fan_vectors:
            pt = v.get_end()
            new_pt = np.array([
                mat[0,0]*pt[0] + mat[0,1]*pt[1],
                mat[1,0]*pt[0] + mat[1,1]*pt[1],
                0
            ])
            transformed_fan.add(Arrow(ORIGIN, new_pt, buff=0, color=v.get_color(), stroke_width=3, max_tip_length_to_length_ratio=0.15))
            
        # Transformed ellipse
        ellipse = Circle(radius=1.2).apply_matrix(mat).set_color(ORANGE).set_stroke(width=3)
        transform_label = Text("Circle Deforms into an Ellipse!", font_size=22, color=ORANGE).to_corner(UR).shift(DOWN*0.6)
        
        self.play(
            Transform(circle, ellipse),
            Transform(circle_label, transform_label),
            Transform(fan_vectors, transformed_fan),
            run_time=4.5
        )
        self.wait(7.0)
        
        # 5. Highlight the Invariant Axes (Eigenvectors)
        # Axis 1: y = x (eigenvector [1, 1], eigenvalue 3)
        line_eig1 = Line(start=[-4, -4, 0], end=[4, 4, 0], color=YELLOW, stroke_width=4.5)
        lbl_eig1 = Text("Eigenvector 1: y = x (Stretched 3×)", font_size=20, color=YELLOW, weight=BOLD).shift(RIGHT*2.8 + UP*2.2)
        
        # Axis 2: y = -x (eigenvector [-1, 1], eigenvalue 1)
        line_eig2 = Line(start=[-3.5, 3.5, 0], end=[3.5, -3.5, 0], color=GREEN_B, stroke_width=4.5)
        lbl_eig2 = Text("Eigenvector 2: y = -x (Stretched 1×)", font_size=20, color=GREEN_B, weight=BOLD).shift(LEFT*2.8 + UP*2.2)
        
        self.play(
            Create(line_eig1), FadeIn(lbl_eig1),
            fan_vectors.animate.set_opacity(0.2),
            circle.animate.set_opacity(0.3),
            run_time=2.5
        )
        self.wait(5.0)
        self.play(Create(line_eig2), FadeIn(lbl_eig2), run_time=2.5)
        self.wait(6.5)
        
        # Summary callout
        summary_box = Rectangle(width=10.5, height=1.3, color=BLUE_C, fill_color="#0a1424", fill_opacity=0.9).to_edge(DOWN)
        summary_text = Text("Eigenvectors form the natural axes of space deformation!", font_size=23, color=WHITE).move_to(summary_box)
        self.play(FadeIn(VGroup(summary_box, summary_text)), run_time=1.2)
        self.wait(12.0)
        
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.2)
        self.wait(0.5)
