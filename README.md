# M3 Animation Video — Eigenvalues & Eigenvectors

**Course:** Linear Algebra and Calculus (M3) — Internal Assessment  
**Student:** Suhan Ranjan Tripathy  
**Student ID:** E25B070843  
**Topic:** Eigenvalues and Eigenvectors  
**Repository:** `M3_AnimationVideo_Eigenvalues_E25B070843`

---

## 🎬 Video Overview

A 3Blue1Brown-style educational animation video (~6 min) that explains **Eigenvalues and Eigenvectors** from geometric intuition through rigorous algebraic derivation, using Python + Manim Community v0.22.1 with AI-synthesized narration.

### Structure — 6 Scenes

| Scene | Title | Duration |
|-------|-------|----------|
| 1 | Hook / Context — Invariant Directions | ~46s |
| 2 | Formal Definition: A v = λ v | ~55s |
| 3 | Visual Intuition — Space as Elastic Fabric | ~58s |
| 4 | Worked Example: A = [[2,1],[1,2]] | ~105s |
| 5 | Interpretation — Eigenbasis & Matrix Powers | ~66s |
| 6 | Summary & Closing Credits | ~43s |

**Total runtime:** ~6 min 13 sec ✅ (within the ≤ 7 min limit)

---

## 📁 Repository Structure

```
M3_AnimationVideo_Eigenvalues_E25B070843/
├── M3_AnimationVideo_Eigenvalues_E25B070843_Video.mp4   ← Final deliverable
├── Storyboard_Eigenvalues_E25B070843.pdf                ← Storyboard PDF
└── _Code/
    ├── scenes/
    │   ├── scene1_hook.py           ← Hook / context animation
    │   ├── scene2_intro.py          ← Formal definition animation
    │   ├── scene3_intuition.py      ← Geometric intuition animation
    │   ├── scene4_example.py        ← Worked example animation
    │   ├── scene5_interpretation.py ← Eigenbasis interpretation animation
    │   └── scene6_summary.py        ← Summary and closing credits animation
    ├── audio/
    │   ├── scene1_hook.wav          ← Narration audio (scene 1)
    │   ├── scene2_intro.wav         ← Narration audio (scene 2)
    │   ├── scene3_intuition.wav     ← Narration audio (scene 3)
    │   ├── scene4_example.wav       ← Narration audio (scene 4)
    │   ├── scene5_interpretation.wav← Narration audio (scene 5)
    │   ├── scene6_summary.wav       ← Narration audio (scene 6)
    │   ├── bgm.wav                  ← Ambient background music (synthesized)
    │   └── durations.json           ← Scene timing manifest
    ├── generate_audio.py            ← Edge-TTS narration generator
    ├── generate_bgm.py              ← Ambient BGM synthesizer
    ├── generate_storyboard.py       ← PDF storyboard generator
    └── compose_video.py             ← Final video compositor (ffmpeg)
```

---

## 🚀 How to Reproduce

### Prerequisites

```bash
# Install Manim via Homebrew (macOS)
brew install manim pkg-config

# Create a Python 3.9+ virtual environment for audio tools
python3 -m venv .venv
source .venv/bin/activate
pip install edge-tts pydub "reportlab<4.0"
```

### Step 1 — Generate Narration Audio

```bash
source .venv/bin/activate
python _Code/generate_audio.py
```

### Step 2 — Generate Ambient BGM

```bash
/opt/homebrew/Cellar/manim/0.22.1/libexec/bin/python _Code/generate_bgm.py
```

### Step 3 — Render All 6 Manim Scenes

```bash
cd _Code
for s in scene1_hook:Scene1Hook scene2_intro:Scene2Intro scene3_intuition:Scene3Intuition scene4_example:Scene4Example scene5_interpretation:Scene5Interpretation scene6_summary:Scene6Summary; do
  IFS=: read file cls <<< "$s"
  manim -qh scenes/${file}.py ${cls}
done
```

### Step 4 — Compose Final Video

```bash
/opt/homebrew/Cellar/manim/0.22.1/libexec/bin/python _Code/compose_video.py
```

The final video will be written to:  
`M3_AnimationVideo_Eigenvalues_E25B070843_Video.mp4`

### Step 5 — Generate Storyboard PDF (optional)

```bash
source .venv/bin/activate
python _Code/generate_storyboard.py
```

---

## 🎓 Learning Objectives Covered

1. **Geometric Nature:** Eigenvectors are invariant axes of linear transformations — they experience pure scaling (λ) with zero rotation.
2. **Algebraic Recipe:** Eigenvalues found via `det(A - λI) = 0`; eigenvectors via `Null(A - λI)`.
3. **Matrix Powers:** The eigenbasis diagonalizes A, decoupling multi-variable dynamics: `Aᵏw = c₁(3ᵏ)v₁ + c₂(1ᵏ)v₂`.

---

## 📚 References

1. Gilbert Strang — *Linear Algebra and Its Applications*, 4th Ed. (Cengage Learning)
2. 3Blue1Brown — *Essence of Linear Algebra* series (YouTube, 2016) — geometric visualization approach
3. Manim Community Documentation — https://docs.manim.community
4. Horn, R.A. & Johnson, C.R. — *Matrix Analysis*, Cambridge University Press

---

## 🤖 AI & Tool Disclosures

| Tool | Purpose |
|------|---------|
| **Manim Community v0.22.1** | All 6 animated video scenes (Python) |
| **Microsoft Edge TTS (edge-tts v7.3.1)** | AI voice narration (voice: `en-US-AndrewNeural`) |
| **Google Antigravity (AI Assistant)** | Script writing, scene choreography, code generation, video composition pipeline |
| **FFmpeg v9.1** | Audio mixing (narration + BGM) and final video concatenation |

> **Declaration:** All mathematical content, derivations, and worked examples are verified correct by the student. AI tools were used for code generation, visual scripting, and narration synthesis only.
