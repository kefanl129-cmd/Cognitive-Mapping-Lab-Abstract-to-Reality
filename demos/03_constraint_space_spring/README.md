# Cross-domain Constraint-Space Spring Demo

This synthetic Python demo combines:

- O–A–B–C mass-spring dynamics;
- high-stiffness/low-sensitivity algebraic-type constraints;
- low-stiffness/high-sensitivity transcendental-type constraints;
- a hard Macro Cognitive Enclosure Space (MCES);
- steady, trough, and concurrent burst traffic;
- a reduced central-governance structural analogy.

O is foundational cognitive logic, A is decision logic, B is rational processing, and C is affective processing. O–A is the strongest and shortest connection. A–B–C begins as an equal triangle, so rationality and affect are parallel interacting branches.

The simulation is a structural visualization, not a psychological measurement, clinical bipolar-disorder model, or literal reconstruction of the Three Lords and Nine Ministers.

## Run

```powershell
python main.py
python main.py --preview ../output.demo/constraint_space_spring_preview.png
python main.py --output ../output.demo/constraint_space_spring_demo.mp4
python -m unittest test_model.py
```

MP4 output requires FFmpeg. The optional `imageio-ffmpeg` package is detected automatically when system FFmpeg is unavailable.
