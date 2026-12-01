# KTax Academy

KTax is an original, browser-first programming language and learning platform. The current preview includes a small interpreter written in JavaScript and an interactive editor in `index.html`.

## Run locally

Open `index.html` in a modern browser. No build step or installation is required.

## Current language preview

Implemented in this first milestone:

- `TRANSMIT` output
- `ANCHOR ACTIVE` and `ANCHOR FIXED`
- `ANCHOR GROUP` with fixed and active members
- Array and group literals, indexed access, and member access
- Collection operations: `APPEND`, `INSERT`, `REMOVE`, `REVERSE`, and `SORT`
- Expression built-ins: `LENGTH`, `NUMBER`, `TEXT`, `ROUND`, `FLOOR`, `CEILING`, `ABS`, `MIN`, `MAX`, `RANDOM`, `TYPE`, and `CONTAINS`
- `SHIFT`, `INCREASE`, and `DECREASE`
- `TRIGGER`, `OTHERWISE`, and `END TRIGGER`
- `REPEAT ... TIMES`
- `CHANNEL`, `INVOKE`, and `END CHANNEL`
- `HALT`
- Canvas setup and basic rectangle, circle, and line drawing
- Downloading editor contents as a `.ktax` file

This is an early preview, not the complete language specification. Syntax and behavior may evolve.

## Deploy

This is a static website. It can be deployed with GitHub Pages or Cloudflare Pages using the repository root as the build output directory. No framework or build command is needed.

## Project structure

- `index.html` — Academy interface, editor, and initial browser interpreter
- `examples/` — sample KTax programs
- `docs/` — language notes and roadmap

## Roadmap

1. Stabilize and test the language grammar and runtime.
2. Add proper functions with parameters and return values, local scopes, and stronger errors.
3. Expand graphics with animation, keyboard/mouse input, sprites, and sound.
4. Add lesson content, challenges, project saving, and downloadable projects.
5. Split the interpreter into maintainable modules and add automated tests.
