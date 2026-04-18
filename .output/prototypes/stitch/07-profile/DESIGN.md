# The Design System: Editorial High-Tech Minimalism

## 1. Overview & Creative North Star: "The Neon Luminary"
The North Star for this design system is **"The Neon Luminary."** We are moving away from the "chat-bubble-in-a-box" aesthetic common in AI apps. Instead, we treat the AI assistant as an ethereal, intelligent presence that lives *within* the interface rather than on top of it. 

To achieve a high-end editorial feel, the design system utilizes **intentional asymmetry** and **tonal depth**. We break the standard grid by using oversized display typography that bleeds into the margins and overlapping "glass" containers that create a sense of physical space. This system prioritizes breathing room (whitespace) over density, ensuring the mobile experience feels expansive and premium.

---

## 2. Color & Surface Architecture
The palette is rooted in deep obsidian tones, punctuated by high-energy synthetic accents.

### The Palette (Material Design Mapping)
*   **Background:** `#131318` (The canvas)
*   **Surface (Default):** `#131318`
*   **Primary:** `#4cd7f6` (Cyan Glow)
*   **Secondary:** `#d0bcff` (Soft Purple)
*   **Tertiary:** `#ffb873` (Golden Warning/Warmth)
*   **Surface Container Tiers:**
    *   `surface-container-lowest`: `#0e0e13`
    *   `surface-container-low`: `#1b1b20`
    *   `surface-container`: `#1f1f24`
    *   `surface-container-high`: `#2a292f`
    *   `surface-container-highest`: `#35343a`

### The "No-Line" Rule
**Explicit Instruction:** Do not use 1px solid borders to section content. Boundaries must be defined through background color shifts. For example, a card (using `surface-container-high`) should sit on the `background` without a stroke. Separation is achieved through value contrast, not outlines.

### Glass & Gradient Signature
To move beyond a "flat" dark mode, use the following:
*   **Signature Gradient:** `linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%)`. Use this for primary CTAs and active AI states.
*   **Glassmorphism:** For floating navigation bars or modal headers, use `surface-container-high` at 70% opacity with a `backdrop-blur` of 20px. This allows the primary/secondary accents to bleed through the UI, creating "soul."

---

## 3. Typography: Editorial Authority
We utilize a pairing of **Manrope** for high-impact display moments and **Inter** for utility and readability.

*   **Display (Manrope):** Use `display-lg` (3.5rem) with tight letter-spacing (-0.02em) for hero AI greetings. Let the text breathe; don't be afraid of large margins.
*   **Headlines (Manrope):** `headline-sm` (1.5rem) should be used for section headers. Use **Bold** weights to create a strong anchor for the eye.
*   **Body (Inter):** `body-md` (0.875rem) is the workhorse. Keep line height generous (1.6) to maintain the "high-end" feel.
*   **Labels (Inter):** `label-sm` (0.6875rem) in **All Caps** with +0.05em tracking for metadata or small tags.

The contrast between the aggressive, large Display type and the refined, small Labels creates a "Swiss-style" editorial hierarchy that feels custom-built for this assistant.

---

## 4. Elevation & Depth: Tonal Layering
Traditional shadows are prohibited. Depth is a result of light logic and material stacking.

*   **The Layering Principle:** Stack `surface-container-lowest` on top of `surface-container-high` to create an "inset" look (common for input fields). Stack `surface-container-highest` on `background` to create a "raised" look.
*   **Ambient Shadows:** If a floating element (like a FAB) requires a shadow, it must be an "Ambient Glow." Use a 24px blur at 8% opacity using the `primary` color (`#4cd7f6`) instead of black. This mimics the light emitted from the AI.
*   **The Ghost Border:** If accessibility requires a container boundary, use the `outline-variant` (`#3d494c`) at **15% opacity**. It should be felt, not seen.

---

## 5. Components & Interactions

### Buttons
*   **Primary:** Uses the **Signature Gradient**. Corner radius: `12px`. Text is `on-primary` (`#003640`) for maximum legibility against the glow.
*   **Secondary:** Ghost style. No fill, `outline-variant` at 20% opacity. Corner radius: `12px`.
*   **Tertiary:** Text-only with an icon. Use the `primary` color for the label.

### Cards & Lists
*   **The No-Divider Rule:** Forbid 1px dividers between list items. Use 16px of vertical whitespace or alternating `surface-container` tiers to group content.
*   **AI Response Cards:** Use `surface-container-low`. Apply a 2px "Top Glow" (a subtle gradient stroke on the top edge only) to indicate the AI is "thinking" or "active."

### Input Fields
*   **Sizing:** 24px corner radius (pill-shaped) to distinguish from square cards.
*   **State:** When active, the background shifts from `surface-container-lowest` to `surface-container-high`. No heavy focus rings; use a subtle `primary` glow.

### The AI "Orb" (Custom Component)
Instead of a standard "Send" button, use a floating, pulsating orb using the **Signature Gradient** with a `40px` backdrop blur. This is the heart of the UI.

---

## 6. Do's and Don'ts

### Do:
*   **Use Asymmetry:** Place a `display-md` headline on the left and a small `label-sm` on the far right of the same row to create visual tension.
*   **Embrace the Dark:** Keep 90% of the UI in the `surface` and `background` range. Let the gradients be the "stars" that guide the user.
*   **Optimize for One-Handed Use:** Keep all interactive elements (buttons, inputs) within the bottom 40% of the 390x844px frame.

### Don't:
*   **Don't use pure black (#000000):** It kills the depth. Use `background` (#131318).
*   **Don't use standard icons:** Use "Thin" or "Light" weight stroke icons (1px or 1.5px) to match the refined typography.
*   **Don't crowd the screen:** If you think a screen is finished, add 8px of padding to every container. High-end design requires space to breathe.