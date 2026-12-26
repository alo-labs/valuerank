# Data visualization skill (procedure, transcribed)
Do in order; colour comes last.
1. Pick the form (references/choosing-a-form.md).
2. Assign colour by job: categorical = identity, hues in fixed order, never cycled (references/color-formula.md).
3. VALIDATE the palette with scripts/validate_palette.js "<hex,...>" --mode light, then --mode dark --surface <dark surface>; scatter/small multiples use at most a few slots and --pairs all. Fix every FAIL. CVD Delta E >= 8 target; 6-8 only with secondary encoding; normal-vision floor < 15 is a hard FAIL. A contrast WARN obligates visible labels or a table view.
4. Mark specs (references/marks-and-anatomy.md): thin marks, 2px lines, >=8px markers, 2px surface ring on overlapping marks, selective direct labels.
5. Hover layer by default: per-mark tooltip on dots; hit targets bigger than the mark (references/interaction.md).
6. Accessibility: legend for >=2 series plus direct labels for <=4; a table view; dark mode selected from its own steps and validated on the dark surface.
7. Render it and look at it for collisions, clipping, overflow.
Then check against references/anti-patterns.md.
Non-negotiables: one axis (no dual axis); colour follows the entity; text wears text inks, never the series colour; status colours reserved; plot the data you have.
