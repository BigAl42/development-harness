---
name: validating-parametric-print-parts
description: Validate parametric CAD and 3D-print exports. Use for enclosures, brackets, fixtures, print plates, manifold checks, clearances, orientation, and reproducible artifacts.
user-invocable: true
---

# Validating Parametric Print Parts

Use this skill whenever an agent creates or modifies printable mechanical geometry.

## Inputs to collect

1. Target printer bed size, material, process, and required export formats.
2. Real measured dimensions or authoritative datasheet dimensions for fitted parts.
3. Fastener concept, tolerance expectations, cable/connector access, and assembly order.
4. The modeling tool and its strict validation/inspection commands.

## Procedure

### 1. Audit the parametric source

- Confirm the editable source is parametric and identifies units.
- Move important dimensions into named parameters where the tool supports it.
- Mark assumed dimensions clearly; do not present them as measured facts.
- Check component envelopes and insertion/assembly directions before detailed modeling.

### 2. Run strict source validation

Use the strictest tool mode available. For mesh/solid modeling, verify as applicable:

- watertight/manifold result
- zero non-manifold edges
- zero unintended boundary edges
- no unexpected disconnected shells
- no self-intersections or destructive boolean artifacts
- expected bounding boxes and units

If the tool supports assembly critique, run it and resolve collisions or unintended contacts instead of explaining them away.

### 3. Validate assembly and clearance

- Check minimum clearances between fitted parts, fasteners, cables, covers, and enclosure features.
- Use representative envelopes when exact CAD models are unavailable; document the envelope dimensions.
- Verify moving/removable parts can be inserted and removed in the intended order.

### 4. Validate print orientation and plate layout

For every printable part:

- orient it exactly as it should be printed
- verify build-plane contact (normally Z=0 unless intentionally otherwise)
- check bounding box against the target printer bed
- inspect thin walls, ribs, horizontal holes, embossed text, screw recesses, overhangs, and support needs
- split combined plates when bed size, color, or material separation makes them impractical

### 5. Regenerate and inspect artifacts

- Regenerate STL/3MF/STEP/OBJ, drawings, renders, and diagrams from the same source revision.
- Inspect exported artifacts independently where the tool allows it.
- Do not hand-edit meshes unless the mesh itself is the intended source of truth.

### 6. Reduce fit risk

- For uncertain fits, generate a small critical-feature test print before the full part.
- State what the user must measure after printing: screw holes, cable diameter, board thickness, connector height, shrinkage, or enclosure distortion.
- Update parameters from measurements and regenerate rather than patching exports.

### 7. Report validation evidence

Report compactly:

- strict validation result
- assembly critique/clearance result
- artifact inspection result
- print dimensions and bed requirements
- unresolved measurements and recommended test-print order

## Example adaptation

For Sculta, strict evaluation and inspection may use commands such as `sculta eval --strict --critique` and `sculta inspect --json`. For other CAD systems, use the closest native validation, export inspection, and assembly-interference checks.

## Never do

- Never claim printability from a screenshot alone.
- Never validate only the assembled scene when parts will be printed in a different orientation.
- Never hide failed checks by scaling, moving, or repairing exports outside the source model.
