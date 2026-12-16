# Rational–Affective Double Helix Demo

This scientific-visualization demo implements M4 as a bounded structural analogy:

- blue strand: Rationality;
- gold strand: Sensibility;
- cross-links: interdependence and interaction;
- vertical axis: time and cognitive evolution;
- changing line emphasis and bars: complementary Mental Resources allocation;
- translucent cylinder: Macro Cognitive Enclosure Space (MCES);
- local waves: bounded struggle; persistent double helix: unity.

Neither branch is permanently dominant. The baseline allocation is
`q_R(t) = 0.5 + 0.32 sin(omega t)` and `q_S(t) = 1 - q_R(t)`.
It is an illustrative animation function, not a validated psychological or biological law.

## Run

From this directory:

```powershell
python main.py
python main.py --preview ../output.demo/rational_affective_helix_preview.png
python main.py --output ../output.demo/rational_affective_double_helix.mp4
```

MP4 rendering requires FFmpeg. GIF rendering uses Pillow:

```powershell
python main.py --output ../output.demo/rational_affective_double_helix.gif
```

## Model boundary

The double helix is a cognitive mapping, not a claim that cognition is a DNA mechanism. Resource shares are visual variables, not observations of a person. Bounded rendering does not prove positive invariance, generalization or psychological validity. See M0–M4 in `docs/methodology/`.
