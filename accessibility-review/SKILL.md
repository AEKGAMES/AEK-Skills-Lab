---
name: accessibility-review
description: Check a web page or component against WCAG 2.2 AA basics and provide fixes - semantics, contrast, keyboard, ARIA, forms, media. Use when asked to make a site accessible or review a UI.
---

# Accessibility review (WCAG 2.2 AA)

- **Semantics**: landmarks (`header/nav/main/footer`), one `h1`, proper lists/tables, buttons vs links.
- **Text alternatives**: meaningful `alt`, empty `alt=""` for decorative, captions/transcripts for media.
- **Contrast**: text ≥ 4.5:1 (large ≥ 3:1), UI components ≥ 3:1; don't rely on color alone.
- **Keyboard**: everything reachable, visible focus, logical order, no traps, skip link.
- **Forms**: visible labels, error messages linked with `aria-describedby`, autocomplete attributes.
- **ARIA**: only when native HTML can't do it; correct roles/states.
- **Responsive/zoom**: works at 200 % zoom and 320 px width; target size ≥ 24×24 px.
- **Motion**: respect `prefers-reduced-motion`; no flashing > 3/s.

Output: issue · WCAG criterion · element/selector · fix snippet. Recommend verifying with axe, Lighthouse and manual keyboard/screen-reader tests; automated tools catch only part of the issues.
