# Context Gravity Spatial Model

This reproducible demo models AI context as overlapping probabilistic subspaces, a partial order, a weighted connected graph, and a Matthew–siphon feedback field bounded by evidence constraints.

![Context Gravity spatial model preview](../output.demo/context_gravity_spatial_model_preview.png)

[Animated preview](../output.demo/context_gravity_spatial_model.gif) · [Interactive HTML](index.html)

> Connectivity means a splice is possible. The most reasonable context sequence is the highest-scoring connected path that also satisfies partial-order and evidence constraints.

## Run

```powershell
python -m unittest test_model.py
python render_preview.py
```

Open `index.html` for the interactive animation. Public previews are written to `demos/output.demo/`.

## Mathematical core

`pi* = argmax score(pi), subject to pi satisfying the partial order.`

Frequency changes allocation pressure but is never treated as truth. High-frequency visual priors can deepen an attractor and create a shortcut, while the constraint gate preserves low-frequency source facts that are structurally required.

## V1 / D1 interpretation

- **V1** passed bounded observable constraints in the station handover scene.
- **D1** shows that a visually successful path can remain connected while bypassing required causal nodes at chapter scale.

Therefore: `visual pass != content-constraint pass`.
