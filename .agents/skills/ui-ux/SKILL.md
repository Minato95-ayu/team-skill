---
name: ui-ux
description: Designs and checks UI. Use for screens, layout, colors, animation or 3D.
---
1. Ask: who uses it, on which device, which mood. Then pick one style.
2. Reuse shadcn/ui before writing components.
3. Colors: 60% background, 30% surface, 10% accent. Text contrast 4.5:1+.
   Light: bg #F8FAFC, text #0F172A, button #2563EB with white text
   Dark: bg #0A0A0A, text #F5F5F5, button #DC2626 with white text
4. Motion only when it helps. Respect prefers-reduced-motion.
5. 3D only if the product needs it. Lazy-load it, give a 2D fallback,
   test on a low-end phone.
6. Check: mobile width, keyboard use, empty, loading and error states.
