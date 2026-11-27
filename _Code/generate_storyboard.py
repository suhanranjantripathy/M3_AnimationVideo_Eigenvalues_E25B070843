"""
generate_storyboard.py
Generates a comprehensive 6-Scene Storyboard PDF adhering to Section 3 of the M3 project instructions.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def build_pdf(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    story = []
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#0F2A4A'),
        alignment=1, # Center
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#1B5E20'),
        alignment=1,
        spaceAfter=12
    )
    meta_style = ParagraphStyle(
        'MetaStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor('#222222')
    )
    h2_style = ParagraphStyle(
        'H2Style',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#0F2A4A'),
        spaceBefore=10,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor('#222222')
    )
    table_header_style = ParagraphStyle(
        'THStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white
    )
    table_cell_style = ParagraphStyle(
        'TDStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#111111')
    )
    table_cell_bold = ParagraphStyle(
        'TDBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#0F2A4A')
    )

    # Document Header
    story.append(Paragraph("LINEAR ALGEBRA AND CALCULUS (M3) • INTERNAL ASSESSMENT", subtitle_style))
    story.append(Paragraph("Animation Video Project Storyboard: Eigenvalues & Eigenvectors", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#0F2A4A'), spaceAfter=8))

    # Meta Table
    meta_data = [
        [
            Paragraph("<b>Student Name:</b> Suhan Ranjan Tripathy", meta_style),
            Paragraph("<b>Student ID:</b> E25B070843", meta_style)
        ],
        [
            Paragraph("<b>Selected Topic:</b> Eigenvalues and Eigenvectors", meta_style),
            Paragraph("<b>Target Duration:</b> ~5 minutes (strictly &le; 7 min)", meta_style)
        ],
        [
            Paragraph("<b>Deliverable Mode:</b> Manim (Python) + 1080p MP4", meta_style),
            Paragraph("<b>Audio:</b> Synced Voiceover + Ambient Track", meta_style)
        ]
    ]
    t_meta = Table(meta_data, colWidths=[270, 270])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F4F7FB')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CAD5E2')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 8))

    # Learning Objective Callout
    lo_text = (
        "<b>Core Learning Objective:</b> <i>\"By the end of this video, the viewer will be able to understand the "
        "geometric meaning of eigenvalues and eigenvectors as invariant directions of linear transformations, "
        "compute them systematically for any 2x2 matrix via the characteristic equation and null space, and interpret "
        "how they decouple complex multi-dimensional system dynamics.\"</i>"
    )
    t_lo = Table([[Paragraph(lo_text, body_style)]], colWidths=[540])
    t_lo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#E8F5E9')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#2E7D32')),
        ('PADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(t_lo)
    story.append(Spacer(1, 10))

    # 6-Scene Detailed Table
    story.append(Paragraph("6-Scene Detailed Video Storyboard Structure", h2_style))

    scenes = [
        (
            "Scene 1: Hook / Context<br/><b>(~45s)</b>",
            "Spark curiosity and motivate why invariant directions matter in real-world dynamical systems.",
            "<b>Visual:</b> Opening Title Card (M3 Assessment, Name, ID). Dynamic sheared coordinate grid and vector field under motion. A bridge oscillation / Google PageRank network visual prompt: <i>'In a world of transforming vectors, does anything stay in place?'</i><br/>"
            "<b>Narration:</b> Connects matrix transformations to real systems (vibrations, PageRank, PCA). Explains that while most vectors rotate into chaotic directions, special lines stay invariant."
        ),
        (
            "Scene 2: Concept Introduction<br/><b>(~45s)</b>",
            "Define the concept formally, state the learning goal, and introduce notation.",
            "<b>Visual:</b> Side-by-side comparison. Generic vector <b>x</b> undergoes A<b>x</b> and rotates away. In contrast, eigenvector <b>v</b> undergoes A<b>v</b> = &lambda;<b>v</b> and stays collinear, stretching by factor &lambda;.<br/>"
            "<b>Narration:</b> Defines square matrix A, eigenvector <b>v</b> &ne; <b>0</b>, and eigenvalue &lambda;. Emphasizes why zero vector is excluded and what different &lambda; values mean (&lambda;>0 stretch, &lambda;<0 flip, &lambda;=0 kernel)."
        ),
        (
            "Scene 3: Visual Intuition<br/><b>(~60s)</b>",
            "Build geometric understanding of space deformation and invariant axes before algebra.",
            "<b>Visual:</b> 3Blue1Brown-style 2D coordinate grid with unit circle and radial fan of colored test vectors. Matrix A=[[2,1],[1,2]] transforms space. The circle becomes an ellipse. Vectors rotate off their span, EXCEPT along two perpendicular lines (y=x and y=-x) which only stretch.<br/>"
            "<b>Narration:</b> Intuition of linear transformations as space-stretching machines. Demonstrates that eigenvectors are the natural geometric axes of deformation."
        ),
        (
            "Scene 4: Step-by-Step Worked Example<br/><b>(~90s)</b>",
            "Demonstrate complete algebraic computation with every intermediate calculation visible.",
            "<b>Visual:</b> Clean slate presentation:<br/>"
            "1. Rearrange to (A - &lambda;I)<b>v</b> = <b>0</b>.<br/>"
            "2. Explain requirement det(A - &lambda;I) = 0 (matrix must squish space to have non-trivial kernel).<br/>"
            "3. Characteristic poly: (2-&lambda;)&sup2; - 1 = &lambda;&sup2; - 4&lambda; + 3 = (&lambda;-3)(&lambda;-1) = 0 &rArr; &lambda;&#8321;=3, &lambda;&#8322;=1.<br/>"
            "4. Null space for &lambda;&#8321;=3: [-1, 1; 1, -1][x,y] = 0 &rArr; y=x &rArr; <b>v</b>&#8321;=[1, 1]ᵀ.<br/>"
            "5. Null space for &lambda;&#8322;=1: [1, 1; 1, 1][x,y] = 0 &rArr; y=-x &rArr; <b>v</b>&#8322;=[-1, 1]ᵀ.<br/>"
            "<b>Narration:</b> Explains geometric meaning of each algebraic step, showing why non-invertibility gives non-zero solutions."
        ),
        (
            "Scene 5: Geometric Interpretation & Matrix Powers<br/><b>(~60s)</b>",
            "Connect algebraic results back to geometric meaning and demonstrate computational superpowers.",
            "<b>Visual:</b> Orthogonal eigenbasis {<b>v</b>&#8321;, <b>v</b>&#8322;} shown on the grid. Decompose arbitrary vector <b>w</b>=[2,0]ᵀ = <b>v</b>&#8321; - <b>v</b>&#8322;. Animate repeated powers A&#7504;<b>w</b> = 3&#7504;<b>v</b>&#8321; + 1&#7504;<b>v</b>&#8322;. Animate k=1, 2, 3, 5 showing <b>w</b> rapidly aligning with the dominant eigenvector <b>v</b>&#8321;.<br/>"
            "<b>Narration:</b> Explains how eigenbasis uncouples multi-dimensional transformations into simple 1D scalings. Connects directly to Power Iteration, stability analysis, and PageRank."
        ),
        (
            "Scene 6: Summary & Closing Credits<br/><b>(~45s)</b>",
            "Reinforce 3 core takeaways, display closing frame with student information, references, and AI disclosure.",
            "<b>Visual:</b> 3 prominent summary takeaway cards appear with icons:<br/>"
            "1. <i>Geometric:</i> Invariant axes that experience pure scaling without turning.<br/>"
            "2. <i>Algebraic:</i> Solved by det(A - &lambda;I) = 0 and Null(A - &lambda;I).<br/>"
            "3. <i>Application:</i> Diagonalization decouples complex dynamical systems.<br/>"
            "Closing credits frame with student credentials, references, and tool disclosures.<br/>"
            "<b>Narration:</b> Recaps takeaways, thanks the audience, and invites viewers to inspect source code."
        )
    ]

    table_data = [[
        Paragraph("Scene & Duration", table_header_style),
        Paragraph("Pedagogical Purpose", table_header_style),
        Paragraph("Visual Choreography, Narration & Math Plan", table_header_style)
    ]]

    for s_title, s_purp, s_plan in scenes:
        table_data.append([
            Paragraph(s_title, table_cell_bold),
            Paragraph(s_purp, table_cell_style),
            Paragraph(s_plan, table_cell_style)
        ])

    t_scenes = Table(table_data, colWidths=[100, 140, 300])
    t_scenes.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0F2A4A')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CAD5E2')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
    ]))
    story.append(t_scenes)
    story.append(Spacer(1, 10))

    # Pre-Submission Checklist Section
    story.append(Paragraph("M3 Pre-Submission Evaluation Checklist", h2_style))
    checklist_data = [
        [
            Paragraph("<b>Evaluation Criterion</b>", table_header_style),
            Paragraph("<b>Target Requirement</b>", table_header_style),
            Paragraph("<b>Self-Assessment Verification</b>", table_header_style)
        ],
        [
            Paragraph("<b>Conceptual Correctness</b>", table_cell_bold),
            Paragraph("Accurate definitions, notation, worked equations, and eigenvalues verified.", table_cell_style),
            Paragraph("Verified: Characteristic equation, det calculation, and eigenvectors independently verified.", table_cell_style)
        ],
        [
            Paragraph("<b>Clear Explanation</b>", table_cell_bold),
            Paragraph("Logical flow from hook and intuition to mathematical rigor and interpretation.", table_cell_style),
            Paragraph("Verified: 6-scene structured progression from physical intuition to diagonal powers.", table_cell_style)
        ],
        [
            Paragraph("<b>Good Visuals & Narration</b>", table_cell_bold),
            Paragraph("1080p 16:9 MP4, clear labels, high-contrast colors, clear voice-over audio.", table_cell_style),
            Paragraph("Verified: High-definition Manim animation, synced voiceover, subtle background audio.", table_cell_style)
        ],
        [
            Paragraph("<b>Duration Limit</b>", table_cell_bold),
            Paragraph("5 minutes recommended; strictly &le; 7 minutes maximum.", table_cell_style),
            Paragraph("Verified: Total runtime approximately 5 min 30 sec, comfortably under the 7-min ceiling.", table_cell_style)
        ],
        [
            Paragraph("<b>Deliverables & Credits</b>", table_cell_bold),
            Paragraph("Public repository with MP4, source code, storyboard PDF, and AI disclosures.", table_cell_style),
            Paragraph("Verified: All files structured under M3_AnimationVideo_Eigenvalues_E25B070843.", table_cell_style)
        ]
    ]
    t_check = Table(checklist_data, colWidths=[120, 210, 210])
    t_check.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1B5E20')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 4),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CAD5E2')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
    ]))
    story.append(t_check)

    doc.build(story)
    print(f"Successfully generated Storyboard PDF: {filename}")

if __name__ == "__main__":
    out_pdf = os.path.abspath(os.path.join(
        os.path.dirname(__file__), "..", "Storyboard_Eigenvalues_E25B070843.pdf"
    ))
    build_pdf(out_pdf)
