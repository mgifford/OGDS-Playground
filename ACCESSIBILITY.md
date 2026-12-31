# Accessibility status

The playground targets WCAG 2.2 AA for its editor interface. The live fixture
is user-editable, so a customized example can introduce its own barriers. The
automated checks below cover the starter state and are not a conformance claim.

## Automated evidence

Run `npm ci --ignore-scripts`, install the Playwright Chromium browser, then run
`python tests/smoke.py` and `python tests/a11y-smoke.py`. The checks cover the
editor labels, keyboard movement through the toolbar, the native accordion
interaction at 320 CSS pixels, the presence of the isolated starter fixture,
and axe-core results for the host editor. Colour contrast remains reported for human review because the
playground intentionally lets people change colours.

Record the tested commit, deployed URL, browser version, operating system and
date with every release review. A passing automated test does not replace
manual testing.

## Manual review matrix

| Check | Expected evidence | Status |
| --- | --- | --- |
| Keyboard-only editing | Search, select, edit, reset, share and download without a trap | Pending per release |
| VoiceOver with Safari | Labels, button states, live announcements and iframe content | Pending |
| NVDA with Firefox | Same journey and expanded/collapsed announcement | Pending |
| 200% zoom and 320 CSS pixels | No page-wide horizontal scroll in the editor | Automated starter check, manual confirmation pending |
| Forced colours | Focus, boundaries and status remain visible | Pending |
| Reduced motion | No required motion is used by the playground | Review on release |
| Text spacing | Preview and editor remain usable with user styles | Pending |

## Reporting

Report a defect with the commit, URL, browser and assistive technology, exact
steps, expected and observed result, impact, and whether it belongs to the
playground or the upstream OGDS fixture. Do not describe scanner output as a
manual pass.
