# TSIS 01 — Requirements baseline (draft for approval)

## Scope
Audience: classmates, teachers and prospective professional collaborators. Goal: understand the student's educational background, selected projects, interests and future plans in the visitor's preferred language, then find a safe contact method. In scope: public static portfolio, three languages, responsive design, accessible navigation, professional links, privacy notice. Out of scope: authentication, database, analytics, private photos, paid hosting and server-side contact form. Constraints: InfinityFree free subdomain, HTTPS, no paid dependencies, truthful public content only, five-hour work window. Risks: inaccurate translations, hosting activation, incomplete evidence, broken links and accidental disclosure. Mitigate through manual review, early hosting setup, traceability and local backups.

## Functional requirements
| ID | Requirement |
|---|---|
| FR-01 | Home displays a concise introduction and language selector. |
| FR-02 | Education displays KBTU, major and previous school or an explicit privacy-safe omission. |
| FR-03 | Learning portfolio displays accurately described selected subjects. |
| FR-04 | Projects display verified descriptions and approved links where available. |
| FR-05 | Interests, achievements and extracurricular activities display verified information or a truthful privacy-safe omission. |
| FR-06 | Future plans, a safe professional contact method and privacy statement are available. |
| FR-07 | Visitors can switch among kk, ru and en without losing their current section. |
| FR-08 | Navigation links reach all major sections. |
| FR-09 | Language selection persists locally if browser storage is available; otherwise switching still works for the current session. |

## Non-functional requirements
| ID | Requirement |
|---|---|
| NFR-01 | Layout is usable at 360px, 768px and 1440px without horizontal scrolling. |
| NFR-02 | All essential text, labels and metadata are translated, with correct UTF-8 and document language. |
| NFR-03 | All controls are keyboard usable, focus visible, semantic headings and meaningful accessible names provided; text contrast meets WCAG AA target. |
| NFR-04 | No private identifiers, credentials, unapproved third-party photos or tracking scripts are exposed. |
| NFR-05 | Public release loads over HTTPS with no mixed content; no unsafe insertion of user-controlled HTML. |
| NFR-06 | Initial HTML/CSS/JS total under 200 KB uncompressed; no unnecessary dependencies. |
| NFR-07 | Content and presentation separated; README and AGENTS specify commands, structure and acceptance checks. |
| NFR-08 | If storage fails or holds an unsupported language, site remains usable and defaults to English. |

## User stories and acceptance criteria
| Story | As a… I want… so that… | AC | Given / When / Then | Requirements |
|---|---|---|---|---|
| US-01 | Visitor / see education and learning / understand background | AC-01 | Given home is open, when I navigate to Education and Learning, then both display approved truthful content. | FR-01,02,03,08 |
| US-02 | Visitor / view projects and activities / understand interests and experience | AC-02 | Given the portfolio is loaded, when I select Projects and Activities, then verified content and approved links are visible. | FR-04,05,08 |
| US-03 | Collaborator / find future plans and contact / connect safely | AC-03 | Given the contact section is open, when I inspect the links and privacy notice, then a verified professional contact path is available and no private details are exposed. | FR-06,NFR-04 |
| US-04 | Multilingual visitor / choose a language / read comfortably | AC-04 | Given any section, when I choose kk, ru or en, then essential text and metadata change correctly and my section remains accessible. | FR-07,NFR-02 |
| US-04 | Returning visitor / retain language / avoid repeated selection | AC-05 | Given storage is enabled and a language is selected, when I reload, then it is restored; invalid or blocked storage falls back safely. | FR-09,NFR-08 |
| US-05 | Mobile visitor / use responsive layout / read and navigate easily | AC-06 | Given 360, 768 and 1440px viewports, when I view the site, then all content is readable without horizontal overflow. | NFR-01 |
| US-06 | Keyboard user / navigate without a mouse / access all content | AC-07 | Given the website is loaded, when I use Tab and Enter, then every interactive control is accessible with visible focus and meaningful names. | NFR-03 |
| US-07 | Visitor / use a safe fast site / access it reliably | AC-08 | Given the deployed site, when I open HTTPS and inspect assets, then no mixed content, exposed secrets or excessive source size are present. | NFR-04,05,06 |
| US-08 | Maintainer / update content independently / maintain the site | AC-09 | Given the repository, when I inspect its structure and instructions, then translation data, styling and logic are separated and documentation explains verification. | NFR-07 |

## Prioritized backlog and iterations
Iteration 1: P0 requirements/privacy (B01), design and diagrams (B02), initial code (B03), localized content and navigation (B04), responsive/accessibility baseline (B05).
Iteration 2: P0 manual and automated testing (B06), agent review and fixes (B07), HTTPS deployment and release checks (B08), final evidence and reflection (B09). P1 optional animation only if time and accessibility permit.

Checkpoint log: CP1 requirements, CP2 design, CP3 prototype, CP4 quality, CP5 launch. For each, record actual date/time, reviewer, feedback, change and evidence. Do not claim teacher approval unless received. If unavailable, label as self-review, teacher approval not obtained.
