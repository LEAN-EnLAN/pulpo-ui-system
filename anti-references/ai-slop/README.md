# Anti-Reference: AI Slop

> AI-generated UI patterns that look designed but say nothing.

## What to Avoid

- **Generic component structures** (copy-pasted card layouts, nav bars, footers)
- **Placeholder content** (Lorem ipsum, "Your content here", fake user data)
- **Debug artifacts** (console.log, border debugging, commented-out code)
- **TODO without context** (TODO: fix this, TODO: improve — improve how?)
- **AI-generated names** (Component1, Widget2, FeatureCard3)
- **Over-engineered simplicity** (12 files for a button component)
- **Design token overkill** (50 spacing values, 30 color shades, 12 font sizes)
- **"Best practice" cargo culting** (using patterns because tutorials say so)

## Why This Is Banned

1. **It looks designed but isn't.** AI slop has the appearance of design without the intention. Every element is there because the model predicted it, not because a human decided it should be.

2. **It's context-free.** Slop doesn't know what the content is, who the user is, or what the emotional goal is. It generates the average of all designs, which is no design.

3. **It's over-engineered.** AI tends to over-structure simple things. A button doesn't need 4 files, 12 variants, and 3 composition patterns.

4. **It leaves artifacts.** Debug code, TODOs, placeholder text — these are signs that the code was generated, not crafted.

5. **It has no point of view.** Slop is the average. Average is invisible. Invisible design is no design.

## How to Detect AI Slop in Your Own Code

- Can you explain why every element exists? If not, it's slop.
- Does this look like it could be on any website? If yes, it's slop.
- Are there TODOs without ticket references? That's slop.
- Is there placeholder content? That's slop.
- Are you using a pattern because a tutorial said so? That's slop.

## The Anti-Slop Checklist

Before committing any visual code:
- [ ] Every element has a justified purpose
- [ ] No placeholder content (real text or marked TBD with context)
- [ ] No debug artifacts (console.log, border debugging, commented code)
- [ ] No TODOs without ticket references
- [ ] Component names are descriptive, not generic
- [ ] The design has a point of view (could NOT be on any website)
- [ ] File count matches complexity (no over-engineering)
