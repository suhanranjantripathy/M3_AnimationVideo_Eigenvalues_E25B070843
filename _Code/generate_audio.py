"""
generate_audio.py
Synthesizes professional voiceover narration for all 6 scenes of the M3 Animation Project.
Voice: en-US-AndrewNeural (natural, authoritative, conversational).
"""

import asyncio
import os
import json
import edge_tts
from pydub import AudioSegment

NARRATION_SCRIPTS = {
    "scene1_hook": (
        "Welcome to Linear Algebra and Calculus M3. "
        "Have you ever wondered what connects the structural resonance of swaying suspension bridges, "
        "the secret behind Google's PageRank algorithm, and facial recognition technology? "
        "Whenever a complex real-world system undergoes change, we can model it using matrices. "
        "When a matrix transforms space, it stretches, shears, and rotates almost every vector in its path. "
        "Chaos seems everywhere. But in the midst of this turbulent motion, something extraordinary happens. "
        "Certain special directions remain completely steadfast. "
        "They refuse to rotate, standing as the hidden invariant backbone of the entire transformation. "
        "These special directions are eigenvectors, and their scaling factors are eigenvalues. "
        "Let us discover why they matter."
    ),
    "scene2_intro": (
        "Let us formalize this intuition. "
        "By the end of this video, you will understand the geometric meaning of eigenvalues and eigenvectors, "
        "how to calculate them systematically for any matrix, and why they govern the long-term behavior of linear systems. "
        "Consider a square matrix A acting on an n-dimensional space. "
        "Normally, multiplying A by a vector x knocks x into a completely new direction. "
        "However, if there exists a non-zero vector v such that matrix multiplication simply scales v by a factor lambda, "
        "then v is called an eigenvector of A, and lambda is its associated eigenvalue. "
        "Notice the two non-negotiable conditions in our equation: A times v equals lambda times v. "
        "First, v must not be the zero vector, because zero maps trivially to zero. "
        "Second, lambda is a scalar—it can be positive, stretching v; negative, flipping v; or zero, collapsing v into the null space."
    ),
    "scene3_intuition": (
        "Now, let us build geometric intuition before diving into algebraic calculations. "
        "Think of a two-by-two matrix not as a static table of numbers, but as a dynamic machine that stretches and shears the two-dimensional coordinate plane. "
        "Imagine placing a circular fan of vectors pointing in every conceivable direction around the origin. "
        "As our matrix transformation acts on space, grid lines remain parallel and evenly spaced, but the circular region transforms into an elongated ellipse. "
        "Watch closely as the vectors swing around. "
        "Most vectors are visibly deflected and knocked off their original span. "
        "Yet, look along the principal axes of this deformation! "
        "Along two distinct directions, the vectors experience zero rotation whatsoever. "
        "They simply stretch outward along their original line of action. "
        "These invariant axes are the eigenvectors of the transformation! "
        "The degree to which space expands or contracts along each invariant axis is precisely the eigenvalue lambda."
    ),
    "scene4_example": (
        "How do we systematically calculate these eigenvalues and eigenvectors? Let us walk through a concrete worked example. "
        "Consider the symmetric transformation matrix: A equals the two-by-two matrix with entries two, one, one, two. "
        "We begin with the core definition: A times v equals lambda times v. "
        "Rearranging terms, we rewrite this as the matrix difference A minus lambda times the identity matrix I, multiplied by vector v, equals the zero vector. "
        "Since our eigenvector v cannot be zero, this homogeneous system can only have non-trivial solutions if the matrix A minus lambda I squashes space into a lower dimension. "
        "And a matrix squashes space if and only if its determinant is zero! "
        "This gives us the characteristic equation: the determinant of the matrix with diagonal two minus lambda and off-diagonal one must equal zero. "
        "Expanding the determinant: two minus lambda squared minus one equals lambda squared minus four lambda plus three, which factors cleanly into lambda minus three times lambda minus one equals zero! "
        "Thus, our matrix has two distinct eigenvalues: lambda one equals three, and lambda two equals one. "
        "Now, we find the eigenvectors. For lambda one equals three, we substitute into A minus three I, giving negative x plus y equals zero, meaning y equals x. "
        "Our first eigenvector is the vector one, one. Along this diagonal, space stretches by a factor of three! "
        "For lambda two equals one, substituting yields x plus y equals zero, meaning y equals negative x. "
        "Our second eigenvector is the vector negative one, one. Along this perpendicular axis, vectors remain completely unchanged in length, with a scale factor of one!"
    ),
    "scene5_interpretation": (
        "Now that we have computed the algebra, what does this truly mean for the geometry and real-world systems? "
        "Notice that our two eigenvectors, v one and v two, are completely perpendicular to each other. "
        "Together, they form a natural, tailored coordinate system for the plane, known as an eigenbasis. "
        "Any arbitrary vector w can be expressed as a linear combination: c one v one plus c two v two. "
        "Why is this so powerful? Because when we apply our matrix A repeatedly—computing A to the power k—we do not need to do painful matrix multiplications! "
        "Instead, A to the power k times w is simply c one times three to the k times v one, plus c two times one to the k times v two. "
        "As k grows, the term three to the power k massively explodes, while the second term stays constant. "
        "Consequently, almost every state in the system gets pulled exponentially toward the dominant eigenvector direction! "
        "This fundamental principle powers Google's PageRank ranking billions of web pages, principal component analysis in machine learning, and modal vibration analysis in civil engineering."
    ),
    "scene6_summary": (
        "Let us recap the three core takeaways from our exploration of eigenvalues and eigenvectors. "
        "Takeaway one: Geometrically, eigenvectors are the invariant axes of a linear transformation that experience pure scaling with zero rotation. "
        "Takeaway two: Algebraically, eigenvalues are the roots of the characteristic polynomial, found by demanding that the determinant of A minus lambda I equals zero. "
        "Takeaway three: The eigenbasis decouples complex, coupled multidimensional systems into simple, independent one-dimensional scalings. "
        "Thank you for watching this visual journey through Linear Algebra. "
        "Full project code, Manim scripts, and storyboard documentation are available in the public repository below."
    )
}

async def generate_all_audio(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    voice = "en-US-AndrewNeural"
    durations = {}
    
    print("Synthesizing audio narration using edge-tts...")
    for scene_id, text in NARRATION_SCRIPTS.items():
        mp3_path = os.path.join(output_dir, f"{scene_id}.mp3")
        wav_path = os.path.join(output_dir, f"{scene_id}.wav")
        communicate = edge_tts.Communicate(text, voice, rate="+0%", pitch="+0Hz")
        await communicate.save(mp3_path)
        
        # Convert to wav and get exact duration
        sound = AudioSegment.from_mp3(mp3_path)
        # Add 1.0 second padding at the end for natural pause
        sound = sound + AudioSegment.silent(duration=1000)
        sound.export(wav_path, format="wav")
        duration_sec = len(sound) / 1000.0
        durations[scene_id] = {
            "text": text,
            "mp3": mp3_path,
            "wav": wav_path,
            "duration": duration_sec
        }
        print(f"  [✓] {scene_id}: {duration_sec:.2f} seconds")
        
    total_time = sum(d["duration"] for d in durations.values())
    print(f"Total Narration Duration: {total_time:.2f} seconds ({total_time/60:.2f} minutes)")
    
    with open(os.path.join(output_dir, "durations.json"), "w") as f:
        json.dump(durations, f, indent=2)
    return durations

if __name__ == "__main__":
    out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "audio"))
    asyncio.run(generate_all_audio(out_dir))
