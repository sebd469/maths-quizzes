# 2IEC derivative graph matching quiz

Teacher-approved release, 14 December 2026. After reviewing the iPad layout and red derivative graphs, the user explicitly authorised committing and pushing this quiz for publication.

## Files and rebuilding

- Quiz: `2iec/Pure 1/Chapter 08 Differentiation/Match the Derivative Graph/`.
- Subject and chapter menus: `2iec/pure1/index.html`, `2iec/Pure 1/Chapter 08 Differentiation/index.html`.
- Class menu links to Pure 1. Existing Quadratics paths are preserved, with a back link to the new subject menu.
- Review: `Source Files/2iec/Pure 1/Chapter 08 Differentiation/Match the Derivative Graph/teacher-review.md`.
- Authoritative web question data: `quiz-data.json` beside the page. Questions are original.
- Run `python3 scripts/build-derivative-graph-quiz.py` to check the coefficients, generate the 100 SVGs and render the shared template. This command never commits or deploys.
- Then run `python3 scripts/build-results-registry.py`. The new path must have total 20.
- The shared template supports optional graph images for each answer and an accurate coordinate-graph caption. Existing text quizzes retain their default layout. The validator checks one local SVG and meaningful alternative text per choice.
- Registry counting now parses JSON question arrays so nested diagram titles cannot inflate the question count; legacy JavaScript arrays keep the existing fallback.

## Verification

The teacher review records mathematical, structural, browser, accessibility, reset, navigation and responsive checks. The browser run checked all 20 questions, intentionally answered one incorrectly and confirmed 19/20; reset returned the score to 0/0. Desktop and phone screenshots are retained locally under the review folder. Local sending is disabled as expected.

## Approved release

The user authorised commit, push and publication on 14 December 2026. Release only this quiz, its SVGs, menus, required shared-template/validator/registry changes and related documentation. Preserve unrelated work, including AGENTS.md changes and local/private source files. Keep preview PDFs, screenshots and source folders out of the public quiz commit. Deploy the approved result registry before publishing the page and perform the live checks documented in `docs/quiz-results-setup.md`. The local teacher review records the actual deployment and live verification outcomes separately.

## Compact iPad revision

On 14 December 2026, the user requested smaller sketch windows, two rows on iPad and red derivative graphs. The graph layout now caps at 660 pixels and switches to original/A/B above C/D at 700 pixels. All 20 questions were checked at 768 and 1024 pixels: two rows, square 194-pixel graph images and no horizontal overflow. Axis numbers were enlarged for the compact SVG display. Original curves remain blue and all 80 derivative choices are red. The latest screenshot is `Source Files/2iec/Pure 1/Chapter 08 Differentiation/Match the Derivative Graph/preview/ipad-preview.jpg`. This iPad revision was subsequently approved for commit, push and publication.
