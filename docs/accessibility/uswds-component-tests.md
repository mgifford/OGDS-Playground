# USWDS component accessibility tests

The U.S. Web Design System publishes component-specific accessibility checklists. They are useful test plans, but they are not a substitute for testing the component in the context of this playground or the OGDS implementation.

Source: [USWDS accessibility tests](https://designsystem.digital.gov/components/list/accessibility-tests/)

## How this playground should use them

Each gallery fixture should eventually have a small, versioned test manifest with:

- The component and implementation source
- The canonical USWDS checklist URL, when one exists
- WCAG success criteria named by the source checklist
- Test mode: automated, manual, or conditional
- Preconditions and exact steps
- Expected result
- Result, evidence link and date for this playground build
- A note when the OGDS implementation differs from USWDS

Do not copy a USWDS pass result into this project. USWDS says its components are tested in isolation and that implementers must test the component in their own site context. A result imported here is a test plan until it has been run against the current fixture.

## Initial mapping

| Playground fixture | Related test plan | Initial test focus |
| --- | --- | --- |
| Accordion | [USWDS accordion accessibility tests](https://designsystem.digital.gov/components/accordion/accessibility-tests/) | 200% zoom, keyboard focus and activation, expanded/collapsed state, screen-reader announcement |
| Official site banner | [USWDS banner accessibility tests](https://designsystem.digital.gov/components/banner/accessibility-tests/) | 200% zoom, keyboard access, focus visibility, text alternatives and mobile presentation |
| Task list | [USWDS process-list accessibility tests](https://designsystem.digital.gov/components/process-list/accessibility-tests/) | Reading order, status text, link purpose, keyboard access and zoom |
| Definition list | [WCAG 1.3.1 Info and relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html) | Term/value relationships, reading order, zoom and screen-reader output |

The task-list mapping is a related test plan, not a claim that the OGDS task list is the same component as a USWDS process list.

## Test modes

- Automated checks can inspect DOM structure, labels, focus order, computed styles and safe rendering. They cannot establish quality of screen-reader speech or all visual usability.
- Manual checks should record browser, operating system, assistive technology, input method, date, tested commit and observed result.
- Conditional checks must state the condition, such as a mobile-only behavior or a browser feature.
- A forced-colors CSS simulation is not evidence for `@media (forced-colors: active)`. Real forced-colors testing must be recorded separately.

## Planned manifest shape

```json
{
  "component": "accordion",
  "implementation": "ogds-elements",
  "source": "https://github.com/open-government-design-system/ogds-elements",
  "upstreamChecklist": "https://designsystem.digital.gov/components/accordion/accessibility-tests/",
  "tests": [
    {
      "id": "accordion-keyboard-activation",
      "mode": "manual",
      "wcag": ["2.1.1"],
      "steps": ["Focus each header with the keyboard", "Activate it with Enter and Space"],
      "expected": "Each panel opens and closes without losing focus",
      "status": "not-tested"
    }
  ]
}
```

The manifest should be added only when the checklist has been reviewed for the actual OGDS fixture. The full catalog belongs in a separate follow-up so that source updates, licensing, provenance and test evidence remain reviewable.

