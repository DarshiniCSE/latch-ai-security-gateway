# 18 — AI Slop Avoidance Catalogue (500 Frontend Design Anti-Patterns)

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Provides an actionable 500-item design quality checklist organised into 25 categories (20 distinct entries per category) so the LATCH frontend avoids generic AI-generated "slop" aesthetics and maintains enterprise-grade visual precision.

> **Usage Guidance (APPROVED):** This is a design quality checklist, not a command to blindly ban every pattern in every context. Each entry documents any legitimate exception.

## Current Approved Information

- **Catalogue Structure (APPROVED):** Exactly 500 unique numbered anti-patterns across 25 categories (20 entries per category).
- **Target Application (APPROVED):** LATCH Light-Theme-First Enterprise Security Dashboard (`frontend/src/`).

## Decisions

- **Quality Gate (PROPOSED):** Active frontend contributors cross-review major dashboard views against relevant categories before demo freeze.

## Constraints

- Every entry must remain distinct and actionable; do not duplicate entries.

## Unknowns

- None at this time.

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Frontend, Branding, UI behaviour, Documentation.
- **Authoritative Sources:** [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md), [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md), and direct programmatic verification of this file.
- **How Claims Are Verified:** Audited programmatically to verify exactly 25 categories, 500 unique numbered entries (`1`–`500`), 20 entries per category, and all 4 required fields per entry.
- **Assumptions & Unknowns:** None.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md)
- [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md)
- [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)

---

## Category 1: Generic Hero Designs (1–20)

### 1. Centered Buzzword Hero Banner on an Operational App
- **What it looks like:** A massive centered marketing headline ("Supercharge Your AI Security!") pushing the actual dashboard below the fold.
- **Why it harms the design:** Wastes prime viewport space and signals a template landing page rather than a working security console.
- **What to do instead:** Open directly into the operational workspace with a compact page header and live security summary strip.
- **Legitimate exception:** A dedicated public marketing site separate from the operational dashboard.

### 2. Full-Viewport Abstract Mesh Hero Background
- **What it looks like:** A 100vh purple-blue blurred blob behind giant white text at the top of the app.
- **Why it harms the design:** Destroys light-theme enterprise calm and hurts text legibility.
- **What to do instead:** Use `#F5F7FA` canvas and `#FFFFFF` structured surfaces with clear typographic hierarchy.
- **Legitimate exception:** Brand keynote slides, not an operational security UI.

### 3. Dual Competing Hero CTAs ("Get Started" + "Watch Demo") Inside a Console
- **What it looks like:** Two oversized pill buttons in the top banner that lead nowhere or duplicate navigation.
- **Why it harms the design:** Creates fake marketing clutter inside a tool meant for security operators.
- **What to do instead:** Provide one real contextual action (e.g., "Refresh Events" or "Run Scenario") when backed by real functionality.
- **Legitimate exception:** First-run onboarding modal when zero data exists.

### 4. Fake "Trusted By" Logo Wall in a Hackathon Console
- **What it looks like:** Monochrome logos of Fortune 500 companies claiming they use the prototype.
- **Why it harms the design:** Violates truthfulness rules and immediately destroys credibility with judges.
- **What to do instead:** Omit customer logo walls entirely; show real system status and environment metadata.
- **Legitimate exception:** None for an unlaunched hackathon prototype.

### 5. Eyebrow Pill "✨ Powered by Next-Gen AI" Above Headline
- **What it looks like:** A rounded sparkle pill sitting above an oversized H1.
- **Why it harms the design:** Screams generic AI template and contradicts LATCH's deterministic security positioning.
- **What to do instead:** Use plain technical labels (e.g., `Gateway Policy Engine · Deterministic`).
- **Legitimate exception:** Version/release tags like `v0.1 · Local Sandbox` when genuinely informative.

### 6. Oversized 72px Display Headline in a Data Dashboard
- **What it looks like:** Giant marketing-scale H1 text pushing tables off screen.
- **Why it harms the design:** Breaks visual scale relative to 13–14px tabular operational data.
- **What to do instead:** Use a restrained 20–24px page title with crisp 13–14px subtitle metadata.
- **Legitimate exception:** Dedicated presentation cover screen.

### 7. Split Hero with Fake Isometric Laptop Mockup
- **What it looks like:** Left side text, right side angled screenshot of the very same dashboard.
- **Why it harms the design:** Redundant self-referential filler that delays access to real controls.
- **What to do instead:** Render the real interactive approval queue and audit log directly.
- **Legitimate exception:** External product documentation or README screenshots.

### 8. Animated Typewriter Headline Cycling Buzzwords
- **What it looks like:** "Protect your [Emails | Files | Payments | AI]" typing and erasing endlessly.
- **Why it harms the design:** Distracts operators and causes layout jitter.
- **What to do instead:** Use a static, precise page heading.
- **Legitimate exception:** None in a security operations interface.

### 9. Hero Stat Strip with Fabricated "99.99% Threats Blocked"
- **What it looks like:** Three giant numbers in a hero bar hardcoded in JSX.
- **Why it harms the design:** Violates honesty rules and misleads judges about real runtime state.
- **What to do instead:** Display only real counts returned by `GET /api/v1/dashboard/summary`.
- **Legitimate exception:** None; never fabricate metrics.

### 10. Floating "Live Threat Map" World Globe in Hero
- **What it looks like:** Animated arcs shooting across a dark world map with no real geo data.
- **Why it harms the design:** Classic cybersecurity cliché with zero operational value for local enterprise agents.
- **What to do instead:** Show concrete agent-to-tool request timelines with real IDs and decisions.
- **Legitimate exception:** Global CDN/DDoS telemetry with genuine GeoIP data.

### 11. Hero Search Bar That Filters Nothing
- **What it looks like:** A wide centered "Ask LATCH anything..." input box with no backend handler.
- **Why it harms the design:** Broken affordance that embarrasses during live judging.
- **What to do instead:** Place compact, wired filter controls directly above the audit table.
- **Legitimate exception:** None; every input must work.

### 12. Giant Gradient Subheadline Paragraph Spanning 1000px
- **What it looks like:** Three lines of centered 20px text stretching edge-to-edge across wide monitors.
- **Why it harms the design:** Poor line length (>75 characters) reduces readability.
- **What to do instead:** Constrain descriptive prose to 60–70ch and align left.
- **Legitimate exception:** Short single-line banner notices.

### 13. Hero Banner Repeating the Navbar Brand Name Twice
- **What it looks like:** Top bar says "LATCH AI Security Gateway" and immediately below a giant hero says "Welcome to LATCH AI Security Gateway."
- **Why it harms the design:** Wastes vertical space with zero new information.
- **What to do instead:** Use the page header to state the active view ("Security Overview", "Pending Approvals").
- **Legitimate exception:** None.

### 14. Stock Photo Background with Heavy Dark Overlay
- **What it looks like:** A blue-tinted stock photo of a server rack or hooded hacker behind hero text.
- **Why it harms the design:** Cliché, low-trust, and clashes with `#F5F7FA` light enterprise aesthetics.
- **What to do instead:** Use clean solid surfaces and structural hairlines.
- **Legitimate exception:** Editorial blog posts outside the application.

### 15. Giant "Scroll Down" Bouncing Chevron in a Dashboard
- **What it looks like:** An animated down-arrow telling users to scroll past an oversized header.
- **Why it harms the design:** Admits that the header is too tall and hides the actual product.
- **What to do instead:** Keep the header under 64px so primary content is immediately visible.
- **Legitimate exception:** Long-form storytelling pages.

### 16. Hero Carousel Rotating Three Marketing Taglines
- **What it looks like:** Auto-advancing slides with dots at the top of the dashboard.
- **Why it harms the design:** Creates motion noise and hides information behind timed slides.
- **What to do instead:** Display static, scannable operational sections.
- **Legitimate exception:** Image galleries where users manually step through screenshots.

### 17. Oversized Inline Video Player Placeholder in Hero
- **What it looks like:** A 16:9 play-button card with no video file.
- **Why it harms the design:** Dead UI element that screams unfinished template.
- **What to do instead:** Remove placeholders; show live system views.
- **Legitimate exception:** A real, playable product walkthrough in a help modal.

### 18. Hero Announcement Ribbon Advertising Fake Pricing Tiers
- **What it looks like:** "🎉 Enterprise Plan 20% Off — Upgrade Now!" at the top of a hackathon tool.
- **Why it harms the design:** Irrelevant SaaS boilerplate that breaks immersion.
- **What to do instead:** Reserve top notices strictly for real runtime alerts (e.g., backend unreachable).
- **Legitimate exception:** Real production billing notifications.

### 19. Asymmetric Blob Cutout Dividing Hero from Content
- **What it looks like:** An SVG wavy divider separating a coloured hero from the page body.
- **Why it harms the design:** Consumer-blog aesthetic that undermines technical authority.
- **What to do instead:** Use clean 1px `#E2E8F0` horizontal borders and consistent section spacing.
- **Legitimate exception:** Playful consumer marketing sites.

### 20. Hero Checklist of Generic Security Buzzwords
- **What it looks like:** "✓ Zero Trust ✓ Military Grade ✓ AI Powered ✓ 100% Secure" badges in a hero strip.
- **Why it harms the design:** Fabricates security guarantees and triggers scepticism from security engineers.
- **What to do instead:** State concrete verified mechanisms ("Deterministic Policy Engine · Non-Bypassable Gateway · SQLite Audit Log").
- **Legitimate exception:** None for hyperbolic claims like "100% Secure."

---

## Category 2: Repetitive Card Patterns (21–40)

### 21. Wrapping Every Single Metric, Row, and Button in Nested Cards
- **What it looks like:** Cards inside cards inside cards, each with its own border, radius, and padding.
- **Why it harms the design:** Creates "box soup," wastes horizontal space, and flattens visual hierarchy.
- **What to do instead:** Use one surface container per logical section and separate inner items with clean 1px dividers.
- **Legitimate exception:** A genuinely distinct callout alert inside a detail drawer.

### 22. Identical 3-Column Feature Cards Repeating Obvious Concepts
- **What it looks like:** Three equal boxes: "Fast," "Secure," "Reliable" with centered icons and 2-line blurbs.
- **Why it harms the design:** Pure AI-template filler with zero operational data.
- **What to do instead:** Replace marketing feature cards with live operational tables and actionable queues.
- **Legitimate exception:** Concise onboarding overview on an empty initial screen.

### 23. Representing Tabular Audit Logs as Giant Stacked Cards
- **What it looks like:** Each audit event rendered as a 180px-tall card instead of a compact table row.
- **Why it harms the design:** Operators can only see 3 events per screen and cannot scan columns vertically.
- **What to do instead:** Use a crisp, scannable data table with an expandable row or side drawer for details.
- **Legitimate exception:** Narrow mobile viewports where horizontal tables collapse cleanly into compact list rows.

### 24. Uniform Height Cards With Huge Empty White Voids
- **What it looks like:** A 4-card row where one card has 5 lines and the other three stretch to match with 120px of blank bottom space.
- **Why it harms the design:** Looks unbalanced and wastes viewport real estate.
- **What to do instead:** Keep sibling KPI cards structurally identical in line count, or place rich content in a separate full-width panel.
- **Legitimate exception:** Intentional equal-height metric strips with identical 2-line layouts.

### 25. Card Hover Lift Jumping 8px Upward
- **What it looks like:** Non-clickable summary cards jumping upward with a heavy shadow on mouseover.
- **Why it harms the design:** False interactive affordance; makes the interface feel twitchy.
- **What to do instead:** Only apply subtle border/background hover states to elements that are genuinely clickable.
- **Legitimate exception:** Selectable cards that act as real navigation links or radio options.

### 26. Coloured Top Accent Stripe on Every Card
- **What it looks like:** A thick 4px rainbow bar (blue, purple, green, orange) across the top of every card.
- **Why it harms the design:** Dilutes semantic status colour meaning and looks dated.
- **What to do instead:** Use neutral `#E2E8F0` borders and reserve status colours strictly for actual security state badges.
- **Legitimate exception:** A single critical active-incident banner needing immediate eye attraction.

### 27. Card Header Icons Inside Oversized Pastel Circles
- **What it looks like:** Every card starting with a 48px light-purple circle containing a generic icon.
- **Why it harms the design:** Visually noisy and repetitive across every widget.
- **What to do instead:** Use crisp typography and minimal 16px monochrome icons only where they aid scanning.
- **Legitimate exception:** Distinct avatar/entity badges in an agent directory.

### 28. Repeating "View All →" Footer Links on Every Card That Do Nothing
- **What it looks like:** Five cards all ending in a blue "View All →" link pointing to `#`.
- **Why it harms the design:** Dead interactions erode trust during evaluation.
- **What to do instead:** Only render navigation links when a real target view or filter exists.
- **Legitimate exception:** Real links that switch active view or apply a filter.

### 29. Overloaded Summary Cards Cramming 6 Different Stats Into One Box
- **What it looks like:** One KPI card trying to show total, delta, percentage, sparkline, breakdown, and a button.
- **Why it harms the design:** Impossible to scan at a glance.
- **What to do instead:** One primary metric per KPI tile (label + exact live integer + concise factual sublabel).
- **Legitimate exception:** A dedicated breakdown panel with clear internal rows.

### 30. Card-Per-Field Form Layouts
- **What it looks like:** Putting each approval comment or filter input inside its own shadowed card.
- **Why it harms the design:** Fragments a single logical task into disconnected visual islands.
- **What to do instead:** Group related form controls in a single structured container with clean spacing.
- **Legitimate exception:** Multi-step wizard sections with distinct data domains.

### 31. Identical Card Templates for Completely Different Entity Types
- **What it looks like:** Agents, audit events, and pending approvals all rendered with the exact same generic card layout.
- **Why it harms the design:** Fails to reflect each entity's unique operational workflow (e.g., approvals need clear Approve/Reject controls and argument inspection).
- **What to do instead:** Design purpose-built components tailored to each entity's primary action.
- **Legitimate exception:** Unified global search results list with clear type labels.

### 32. Truncated Card Titles Cutting Off Crucial Identifiers
- **What it looks like:** `apr_001...` or `Access to conf...` clipped by `overflow: hidden` with no way to read the full string.
- **Why it harms the design:** Hides the exact reason or resource name a security reviewer needs to decide safely.
- **What to do instead:** Allow wrapping on reason strings and provide click-to-expand or full-width detail inspection.
- **Legitimate exception:** Secondary hash IDs when full text is copyable and visible on expand.

### 33. Decorative Progress Bars Inside Non-Progress Cards
- **What it looks like:** Putting a 72% blue bar under "Blocked Requests: 5" with no meaningful denominator.
- **Why it harms the design:** Visually misleading; implies a goal or quota where none exists.
- **What to do instead:** Show the exact integer count and, if relevant, exact ratio (`5 of 14 requests`).
- **Legitimate exception:** True bounded ratios like quota consumption (`45 / 100`).

### 34. Card Flip Animations to Reveal Details
- **What it looks like:** 3D CSS flip on click to show audit JSON on the "back" of a card.
- **Why it harms the design:** Disorienting, breaks text selection/copying, and looks gimmicky.
- **What to do instead:** Use a clean expandable panel or right-hand inspection drawer.
- **Legitimate exception:** Flashcard study apps, never security dashboards.

### 35. Floating Action Menu (`...`) Containing Only One Option
- **What it looks like:** Hiding the sole "Inspect" button inside a 3-dot dropdown on every card.
- **Why it harms the design:** Forces an unnecessary extra click and hides the primary affordance.
- **What to do instead:** Expose the primary action directly as a clean text/outline button.
- **Legitimate exception:** Dense rows with 4+ infrequent secondary actions.

### 36. Card Lists With Zero Visual Distinction Between Pending and Resolved Items
- **What it looks like:** `PENDING`, `APPROVED`, and `REJECTED` approvals looking identical except for one tiny word.
- **Why it harms the design:** Reviewers miss urgent pending approvals among resolved history.
- **What to do instead:** Separate `Pending Approvals` into its own priority section/tab with clear semantic status indicators.
- **Legitimate exception:** Chronological audit log where status badges clearly differentiate rows.

### 37. Repeating Company Name or "LATCH" Inside Every Card Title
- **What it looks like:** "LATCH Total Requests", "LATCH Blocked Actions", "LATCH Agents".
- **Why it harms the design:** Redundant prefix noise slows scanning.
- **What to do instead:** Use concise titles: "Total Requests", "Blocked", "Active Agents".
- **Legitimate exception:** External embeddable widgets placed on third-party sites.

### 38. Masonry Waterfall Layout for Operational Cards
- **What it looks like:** Staggered Pinterest-style columns of security widgets.
- **Why it harms the design:** Destroys reading order and horizontal alignment.
- **What to do instead:** Use a disciplined CSS Grid with aligned rows and clear primary/secondary hierarchy.
- **Legitimate exception:** Photo/media inspiration boards.

### 39. Cards With Heavy Drop Shadows AND Thick Borders AND Tinted Backgrounds
- **What it looks like:** Combining 2px borders, dark shadows, and blue-grey fills on every container.
- **Why it harms the design:** Visual heaviness makes the console exhausting to read.
- **What to do instead:** Use crisp `#FFFFFF` surfaces with a 1px `#E2E8F0` border on `#F5F7FA` canvas.
- **Legitimate exception:** Elevated modal dialogs or popovers that need clear z-axis separation.

### 40. Empty Placeholder Cards Saying "Coming Soon!"
- **What it looks like:** Three greyed-out cards in the live dashboard for "Slack Guard," "Browser Guard," and "Calendar Guard."
- **Why it harms the design:** Makes the prototype look half-broken instead of intentionally scoped.
- **What to do instead:** Show only real V1 features in the active UI; document future extensions in `context/06-ENVIRONMENT-CATALOG.md`.
- **Legitimate exception:** A subtle settings/roadmap page explicitly labelled as planned extensions.

---

## Category 3: Coloured Sidebars and Decorative Blocks (41–60)

### 41. Full-Height Deep Blue or Purple Gradient Sidebar
- **What it looks like:** A loud `#2563EB`-to-`#7C3AED` left navigation rail dominating 260px of a light-theme app.
- **Why it harms the design:** Competes with actual security alerts (`#DC2626`, `#D97706`) and fatigues the eye.
- **What to do instead:** Use a clean `#FFFFFF` or `#F8FAFC` sidebar with a 1px `#E2E8F0` right border and `#DBEAFE`/`#2563EB` active-item highlight.
- **Legitimate exception:** Brand-heavy consumer apps where navigation is the primary focus.

### 42. Jet-Black Sidebar Paired With Stark White Content Without Harmony
- **What it looks like:** High-contrast `#000000` sidebar bolted onto a `#FFFFFF` dashboard with harsh seam contrast.
- **Why it harms the design:** Feels like a legacy admin template from 2015 and breaks calm enterprise cohesion.
- **What to do instead:** Keep navigation within the cohesive light palette (`#FFFFFF` / `#F5F7FA` / `#172033`).
- **Legitimate exception:** Intentionally architected hybrid themes with tuned slate neutrals and balanced contrast.

### 43. Decorative "Upgrade to Pro" Promo Card Pinned to Sidebar Bottom
- **What it looks like:** A bright blue box at the bottom of the sidebar with a crown icon.
- **Why it harms the design:** Fake commercial clutter in an internal security gateway.
- **What to do instead:** Place a compact, real backend health indicator (`GET /health`) or local sandbox status in the sidebar footer.
- **Legitimate exception:** Actual freemium SaaS products with working billing flows.

### 44. Wide 320px Sidebar Leaving Cramped Space for Data Tables
- **What it looks like:** Overly wide navigation rail squeezing the audit table into horizontal scrolling.
- **Why it harms the design:** Prioritizes static links over high-value operational data.
- **What to do instead:** Keep sidebar width compact (200–224px) or use a clean top navigation bar for 4–5 views.
- **Legitimate exception:** Multi-level file tree explorers requiring long nested labels.

### 45. Decorative Diagonal Stripe Patterns on Section Headers
- **What it looks like:** CSS repeating-linear-gradient caution stripes behind the "Blocked Events" header.
- **Why it harms the design:** Cheapens the aesthetic and lowers text contrast.
- **What to do instead:** Use clean typography, whitespace, and a crisp `#DC2626` semantic badge.
- **Legitimate exception:** None in an enterprise SaaS console.

### 46. Random Pastel Colour Blocks Grouping Unrelated Widgets
- **What it looks like:** Pink background for Agents, mint green for Approvals, yellow for Audit Logs.
- **Why it harms the design:** Turns the dashboard into a preschool chart and destroys semantic colour discipline.
- **What to do instead:** Keep all structural surfaces `#FFFFFF` on `#F5F7FA`; use colour solely for semantic state and primary focus.
- **Legitimate exception:** Distinct colour-coded calendar categories chosen by the user.

### 47. Full-Bleed Coloured Banner Strips Between Every Section
- **What it looks like:** Alternating white and saturated blue bands down a dashboard page.
- **Why it harms the design:** Marketing-page rhythm that disrupts operational scanning.
- **What to do instead:** Use consistent vertical spacing (24–32px) between clean `#FFFFFF` surface panels.
- **Legitimate exception:** Editorial landing pages.

### 48. Decorative Left-Border Accent Bars on Every List Item
- **What it looks like:** Thick 6px coloured left borders on every single row regardless of severity.
- **Why it harms the design:** Creates visual noise when every row screams for attention.
- **What to do instead:** Use subtle neutral row dividers and concise semantic status pills.
- **Legitimate exception:** Highlighting only the currently selected row (`3px solid #2563EB`) or an active urgent warning.

### 49. Oversized Decorative Watermark Letters Behind Panels
- **What it looks like:** Huge 200px grey "LATCH" text sitting behind table rows.
- **Why it harms the design:** Interferes with text legibility inside tables.
- **What to do instead:** Keep table and card backgrounds completely clean `#FFFFFF`.
- **Legitimate exception:** Printed certificates or exported PDF headers.

### 50. Sidebar Containing 15 Unimplemented Navigation Links
- **What it looks like:** Links for "Integrations," "Billing," "Team," "SSO," "Reports," "Webhooks" that all show empty screens.
- **Why it harms the design:** Exposes hollow scope and breaks judge confidence.
- **What to do instead:** Include only navigation items backed by real V1 views (e.g., Overview, Approvals, Audit Log, Agents).
- **Legitimate exception:** None.

### 51. Bright Red Full-Width Banner When Zero Threats Exist
- **What it looks like:** A permanent crimson header bar reading "SECURITY MONITOR ACTIVE."
- **Why it harms the design:** Trains operators to ignore red (`#DC2626`), causing alert fatigue.
- **What to do instead:** Reserve `#DC2626` exclusively for real `BLOCK` decisions or actual backend/security failures.
- **Legitimate exception:** None.

### 52. Decorative Corner Ribbons ("NEW", "BETA") Slanted Across Cards
- **What it looks like:** 45-degree rotated ribbons overlapping card titles.
- **Why it harms the design:** Clips content and feels like a 2012 e-commerce template.
- **What to do instead:** Use a compact inline neutral tag next to a section title only if genuinely needed.
- **Legitimate exception:** None in a security console.

### 53. Unnecessary Secondary Right-Hand Sidebar Always Open
- **What it looks like:** Permanent left sidebar + permanent right "Tips & Activity" column crushing the main table to 500px.
- **Why it harms the design:** Starves primary data tables of horizontal breathing room.
- **What to do instead:** Open a right-hand detail drawer **only** when a user selects an event or approval to inspect.
- **Legitimate exception:** Dedicated split-pane master/detail views on wide screens (≥1440px).

### 54. Decorative Dot-Grid or Graph-Paper Canvas Behind Tables
- **What it looks like:** CSS radial-gradient dots tiling the entire `#F5F7FA` background.
- **Why it harms the design:** Adds visual static behind dense technical data.
- **What to do instead:** Keep `#F5F7FA` completely solid and quiet.
- **Legitimate exception:** Interactive node/canvas diagramming editors (like Figma or Mermaid editors).

### 55. Solid Coloured Table Header Row in Saturated Primary Blue
- **What it looks like:** `#2563EB` background with bold white text on every table header.
- **Why it harms the design:** Overpowers the actual data rows and makes the primary action colour lose prominence.
- **What to do instead:** Use `#F8FAFC` / `#F5F7FA` header background with `#64748B` uppercase/semibold 12px labels and a 1px `#E2E8F0` bottom border.
- **Legitimate exception:** None in a light enterprise dashboard.

### 56. Decorative Vertical Colour Divider Between Two Equal Metrics
- **What it looks like:** A thick glowing gradient bar separating "Allowed" and "Blocked."
- **Why it harms the design:** Visual clutter with no semantic meaning.
- **What to do instead:** Use a clean 1px `#E2E8F0` divider or consistent grid gap.
- **Legitimate exception:** None.

### 57. Sidebar User Profile Card With Fake Executive Avatar & Title
- **What it looks like:** Stock portrait photo labelled "John Doe — Chief Security Officer" with a broken dropdown.
- **Why it harms the design:** Fake identity data contradicts LATCH's real identity model (`employee_id` / `reviewer_id`).
- **What to do instead:** Display the actual active reviewer/operator context (e.g., `security_admin_001`) wired to approval submissions.
- **Legitimate exception:** Real authenticated user profile menu.

### 58. Coloured Background Fill Behind Every Filter Chip
- **What it looks like:** Five rainbow pills (`ALLOW`, `BLOCK`, `PENDING`, `EMAIL`, `FILES`) all filled with bright colours even when inactive.
- **Why it harms the design:** Impossible to tell which filters are active vs. inactive.
- **What to do instead:** Keep inactive filters neutral (`#FFFFFF` + `#E2E8F0` border); tint only the active filter (`#DBEAFE` + `#2563EB`).
- **Legitimate exception:** None.

### 59. Decorative Footer Bar Mimicking a Marketing Sitemap
- **What it looks like:** A 250px dark footer with "Privacy Policy," "Careers," "Twitter," "Press Kit" at the bottom of the app.
- **Why it harms the design:** Out of place inside an operational web application.
- **What to do instead:** Omit marketing footers in the console; keep status metadata compact.
- **Legitimate exception:** Public documentation or marketing homepage.

### 60. Coloured Callout Boxes Used for Ordinary Helper Text
- **What it looks like:** Wrapping every 1-line subtitle in a bright blue info alert box with an info icon.
- **Why it harms the design:** Causes banner blindness so real warnings go unnoticed.
- **What to do instead:** Render routine guidance as quiet `#64748B` secondary text.
- **Legitimate exception:** Critical security warnings or irreversible action notices (e.g., "Approving will execute this simulated payment").

---

## Category 4: Gradient Misuse (61–80)

### 61. Purple-to-Cyan "AI Startup" Gradient Everywhere
- **What it looks like:** Linear gradients from `#8B5CF6` to `#06B6D4` on buttons, headers, and badges.
- **Why it harms the design:** The #1 visual cliché of generic AI templates; violates LATCH's `#2563EB` precision palette.
- **What to do instead:** Use solid `#2563EB` for primary actions and solid semantic colours for status states.
- **Legitimate exception:** None in LATCH.

### 62. Gradient Text Clipping on Dashboard Headings
- **What it looks like:** `background-clip: text` making "Security Overview" fade from blue to pink.
- **Why it harms the design:** Reduces contrast, fails accessibility checks, and looks unserious.
- **What to do instead:** Use crisp solid `#172033` for primary headings.
- **Legitimate exception:** Large brand display wordmarks on a marketing cover (with verified contrast).

### 63. Gradient Borders on Every Card (`border-image` Rainbow)
- **What it looks like:** 2px animated pink-blue borders around KPI tiles.
- **Why it harms the design:** Distracts from real numerical values and breaks calm hierarchy.
- **What to do instead:** Use solid 1px `#E2E8F0` borders.
- **Legitimate exception:** None in operational consoles.

### 64. Multi-Stop Gradients Inside Status Badges
- **What it looks like:** `BLOCK` badge shaded from bright orange to crimson to magenta.
- **Why it harms the design:** Muddy contrast and inconsistent semantic recognition.
- **What to do instead:** Use crisp flat semantic fills (e.g., `#FEF2F2` background, `#DC2626` text, subtle `#FECACA` border).
- **Legitimate exception:** None.

### 65. Gradient Backgrounds Behind Data Tables
- **What it looks like:** A subtle blue-to-white fade behind table rows.
- **Why it harms the design:** Causes uneven contrast across rows and makes zebra striping or hover states muddy.
- **What to do instead:** Use solid `#FFFFFF` behind table rows.
- **Legitimate exception:** Horizontal scroll overflow edge fade indicating more columns off-screen.

### 66. Glossy Web-2.0 Vertical Gradient Buttons
- **What it looks like:** Buttons with a sharp white highlight on the top half and dark bottom half.
- **Why it harms the design:** Looks dated and cluttered alongside flat modern typography.
- **What to do instead:** Use solid `#2563EB` with a clean hover darken (`#1D4ED8`) and crisp focus ring.
- **Legitimate exception:** None.

### 67. Animated Shifting Background Gradients on Page Canvas
- **What it looks like:** CSS `@keyframes` slowly panning a rainbow gradient behind the entire app.
- **Why it harms the design:** Burns CPU/GPU, distracts operators, and triggers motion sensitivity.
- **What to do instead:** Keep `#F5F7FA` completely static.
- **Legitimate exception:** None in a security dashboard.

### 68. Gradient Fills Under Empty or Meaningless Sparklines
- **What it looks like:** Heavy translucent blue gradient area charts under 3 data points.
- **Why it harms the design:** Visual drama disproportionate to tiny sample data.
- **What to do instead:** Display exact counts and structured tables instead of decorative area charts.
- **Legitimate exception:** Real time-series telemetry with sufficient data points and clear axes.

### 69. Conflicting Gradient Directions Across Adjacent Components
- **What it looks like:** Top bar fading left-to-right, sidebar fading top-to-bottom, buttons fading diagonally.
- **Why it harms the design:** Visual chaos with no coherent lighting model.
- **What to do instead:** Avoid decorative gradients altogether; rely on flat tonal layering (`#F5F7FA` → `#FFFFFF`).
- **Legitimate exception:** None.

### 70. Low-Contrast Light-Grey-to-White Gradients Hiding Boundaries
- **What it looks like:** Cards fading imperceptibly into `#F5F7FA` at the bottom edge.
- **Why it harms the design:** Blurs container boundaries and makes grouped content look floating/unanchored.
- **What to do instead:** Use crisp `#FFFFFF` containers with 1px `#E2E8F0` borders.
- **Legitimate exception:** Intentional bottom scroll-fade masks inside fixed-height scrollable drawers.

### 71. Gradient Hover Overlays on Table Rows
- **What it looks like:** Hovering a table row washes it with a left-to-right blue gradient.
- **Why it harms the design:** Makes cells on the right side look disconnected from the left.
- **What to do instead:** Use a uniform subtle flat tint (e.g., `#F8FAFC`) across the entire row.
- **Legitimate exception:** None.

### 72. Gradient Icon Fills on 16px Monochrome UI Icons
- **What it looks like:** Tiny SVG icons filled with a 3-colour gradient.
- **Why it harms the design:** Turns muddy and unreadable at 16–20px scale.
- **What to do instead:** Use crisp single-colour `currentColor` strokes (`#64748B`, `#172033`, or semantic status colour).
- **Legitimate exception:** Large 48px+ brand logomarks if intentionally designed.

### 73. Gradient Progress Bars Mixing Red and Green Without Thresholds
- **What it looks like:** A single bar fading smoothly from green to red for an arbitrary count.
- **Why it harms the design:** Confuses operators about whether the current value is healthy or dangerous.
- **What to do instead:** Use discrete segmented counts for `ALLOW` (`#16A34A`), `REQUIRE_APPROVAL` (`#D97706`), and `BLOCK` (`#DC2626`).
- **Legitimate exception:** Continuous risk-score scales with clearly labelled numeric ticks.

### 74. Radial Spotlight Gradients Following the Mouse Cursor
- **What it looks like:** A glowing circle tracking the mouse across card borders.
- **Why it harms the design:** Gimmicky developer-portfolio trope that adds zero clarity to security decisions.
- **What to do instead:** Use deterministic, calm hover states on interactive elements only.
- **Legitimate exception:** Creative portfolios, not enterprise security consoles.

### 75. Heavy Dark Vignette Gradient Around Modal Backdrops
- **What it looks like:** Radial black vignette darkening screen edges dramatically.
- **Why it harms the design:** Feels theatrical rather than precise.
- **What to do instead:** Use a uniform subtle scrim (`rgba(23, 32, 51, 0.4)`) behind modal dialogs.
- **Legitimate exception:** Media/lightbox viewers.

### 76. Gradient Avatars With Clashing Neon Pairs
- **What it looks like:** Every agent row showing a lime-to-magenta gradient circle.
- **Why it harms the design:** Draws attention away from actual `ALLOW`/`BLOCK` status indicators.
- **What to do instead:** Use restrained neutral slate/light-blue (`#DBEAFE` / `#2563EB`) monogram badges.
- **Legitimate exception:** None.

### 77. Gradient Dividers Fading Out at Both Ends
- **What it looks like:** Horizontal rules that fade from transparent to blue to transparent.
- **Why it harms the design:** Weakens structural grid alignment.
- **What to do instead:** Use full-width solid 1px `#E2E8F0` hairlines.
- **Legitimate exception:** Ornamental editorial dividers.

### 78. Gradient Scrollbars Styled in Neon Blue
- **What it looks like:** Custom thick gradient WebKit scrollbars.
- **Why it harms the design:** Visual distraction and poor cross-browser consistency.
- **What to do instead:** Use native or subtle neutral slate scrollbars.
- **Legitimate exception:** None.

### 79. Gradient Tooltip Backgrounds
- **What it looks like:** Hover tooltips rendered with a purple-blue gradient.
- **Why it harms the design:** Hurts legibility of small 12px helper text.
- **What to do instead:** Use solid `#172033` background with `#FFFFFF` text and high contrast.
- **Legitimate exception:** None.

### 80. Gradient Skeleton Loaders Flashing Bright Colours
- **What it looks like:** Shimmering pink/blue rainbow loading bars.
- **Why it harms the design:** Looks chaotic and draws unwanted attention to loading latency.
- **What to do instead:** Use a subtle neutral `#E2E8F0` → `#F1F5F9` pulse.
- **Legitimate exception:** None.

---

## Category 5: Glassmorphism (81–100)

### 81. Frosted Glass Cards Over a Solid `#F5F7FA` Background
- **What it looks like:** Applying `backdrop-filter: blur(16px)` and `rgba(255,255,255,0.6)` over a plain flat canvas.
- **Why it harms the design:** Achieves nothing visually except washing out contrast and burning GPU compositing layers.
- **What to do instead:** Use opaque `#FFFFFF` surfaces with 1px `#E2E8F0` borders.
- **Legitimate exception:** Sticky headers scrolling directly over dense content where slight translucency preserves context.

### 82. Translucent Modal Dialogs Bleeding Table Text Through
- **What it looks like:** An approval confirmation modal with 50% opacity showing audit rows blurred right behind the `Approve` button.
- **Why it harms the design:** Severely degrades legibility during a high-stakes security decision.
- **What to do instead:** Use a 100% opaque `#FFFFFF` modal surface over a clean dim backdrop.
- **Legitimate exception:** None for approval or security confirmation dialogs.

### 83. Glassmorphic Sidebar Overlapping Scrolling Content
- **What it looks like:** Semi-transparent nav rail letting scrolled table text bleed behind menu labels.
- **Why it harms the design:** Causes visual collision and fails WCAG contrast unpredictably.
- **What to do instead:** Use an opaque `#FFFFFF` sidebar with a clean 1px `#E2E8F0` border.
- **Legitimate exception:** OS-level desktop chrome (macOS native apps), not dense web data tables.

### 84. Translucent Status Badges Losing Semantic Contrast
- **What it looks like:** `rgba(220, 38, 38, 0.08)` red badge with thin text over a tinted surface.
- **Why it harms the design:** Fails contrast ratios and makes `BLOCK` look passive.
- **What to do instead:** Use verified high-contrast opaque semantic badge palettes.
- **Legitimate exception:** None.

### 85. Glassmorphic Dropdown Menus Letting Rows Show Through
- **What it looks like:** Filter dropdowns with `backdrop-filter: blur(8px)` where underlying text interferes with menu items.
- **Why it harms the design:** Hard to read option labels quickly.
- **What to do instead:** Use opaque `#FFFFFF` popovers with a crisp `#E2E8F0` border and subtle elevation shadow.
- **Legitimate exception:** None.

### 86. Stacked Multiple Glass Layers Causing Muddy Grey Haze
- **What it looks like:** Glass panel inside glass container inside glass drawer.
- **Why it harms the design:** Destroys depth hierarchy and degrades rendering performance.
- **What to do instead:** Limit depth to 2–3 crisp opaque tonal levels (`#F5F7FA` canvas → `#FFFFFF` surface → `#F8FAFC` inset).
- **Legitimate exception:** None.

### 87. White 1px "Glass Shine" Borders Invisible on Light Theme
- **What it looks like:** `border: 1px solid rgba(255,255,255,0.4)` copied from a dark-mode glass template onto a light page.
- **Why it harms the design:** Containers lose their edges completely on `#F5F7FA`.
- **What to do instead:** Use `#E2E8F0` borders engineered specifically for light themes.
- **Legitimate exception:** None.

### 88. Glassmorphic Floating Pill Navigation Bar Detaching From Viewport
- **What it looks like:** A blurry floating pill hovering 16px from the top edge over scrolling tables.
- **Why it harms the design:** Awkward gap lets table headers peek above the navbar, looking broken.
- **What to do instead:** Dock the top bar cleanly to `top: 0` with an opaque `#FFFFFF` surface and bottom hairline.
- **Legitimate exception:** Full-bleed map/canvas applications.

### 89. Frosted Toast Notifications Obscuring Action Buttons
- **What it looks like:** Translucent toasts floating directly over the `Approve` / `Reject` buttons.
- **Why it harms the design:** Blocks interaction and creates visual clutter.
- **What to do instead:** Use opaque, crisp, dismissible notifications positioned in an unobstructed corner.
- **Legitimate exception:** None.

### 90. Glassmorphic Tooltips With Blurred Code Underneath
- **What it looks like:** Semi-transparent JSON tooltips over monospace audit logs.
- **Why it harms the design:** Monospace characters behind translucent text become illegible.
- **What to do instead:** Use solid dark `#172033` tooltips with `#FFFFFF` text.
- **Legitimate exception:** None.

### 91. Heavy `blur(40px)` Causing Scroll Jank on Laptops
- **What it looks like:** Applying huge CSS backdrop blurs to 10+ cards on one page.
- **Why it harms the design:** Drops frame rates during scrolling and live demos.
- **What to do instead:** Use zero `backdrop-filter` on regular cards.
- **Legitimate exception:** Single sticky overlay bar with modest blur (`<=8px`) if needed.

### 92. Translucent Input Fields Blending Into Canvas
- **What it looks like:** Search/comment inputs with `rgba(255,255,255,0.4)` background and faint borders.
- **Why it harms the design:** Users cannot tell where editable fields start and end.
- **What to do instead:** Use solid `#FFFFFF` input fills with clear `#CBD5E1`/`#E2E8F0` borders and `#2563EB` focus rings.
- **Legitimate exception:** None.

### 93. Frosted Glass Overlay Covering an Entire Table During Refresh
- **What it looks like:** Blurring out all audit events every 5 seconds while polling for updates.
- **Why it harms the design:** Prevents operators from reading events while data refreshes.
- **What to do instead:** Update rows smoothly in place and show a quiet subtle refresh indicator in the header.
- **Legitimate exception:** Initial load when no data has been fetched yet.

### 94. Glassmorphic Code/JSON Viewer Panel
- **What it looks like:** Rendering `arguments` or `execution_result` JSON on a translucent card.
- **Why it harms the design:** Destroys monospace code readability.
- **What to do instead:** Use a solid `#F8FAFC` inset surface with `#E2E8F0` border and `#172033` monospace text.
- **Legitimate exception:** None.

### 95. Translucent Table Header Letting Scrolled Text Bleed Under Column Names
- **What it looks like:** Sticky `<thead>` with 70% opacity so scrolled IDs ghost behind "Decision" and "Action."
- **Why it harms the design:** Makes column headers unreadable while scrolling.
- **What to do instead:** Keep sticky `<thead>` 100% opaque `#F8FAFC` with a crisp bottom border.
- **Legitimate exception:** None.

### 96. Glassmorphic KPI Cards Over Decorative Colour Blobs
- **What it looks like:** Adding hidden pink/blue blurred circles solely so glassmorphism has something to blur.
- **Why it harms the design:** Pure decorative artifice that sabotages enterprise trust.
- **What to do instead:** Remove both the blobs and the glass effect; use clean solid surfaces.
- **Legitimate exception:** None in LATCH.

### 97. Translucent Primary Action Buttons
- **What it looks like:** An `Approve` button rendered as frosted translucent green glass.
- **Why it harms the design:** Weakens call-to-action clarity and contrast.
- **What to do instead:** Use solid `#16A34A` / `#2563EB` buttons with crisp `#FFFFFF` text.
- **Legitimate exception:** Subtle secondary overlay buttons on top of photography.

### 98. Glassmorphic Drawer With No Scrim Separation
- **What it looks like:** Translucent side panel sliding over a table with no border or backdrop contrast.
- **Why it harms the design:** Drawer fields visually merge with underlying table columns.
- **What to do instead:** Use an opaque `#FFFFFF` drawer with a crisp left border and light elevation shadow.
- **Legitimate exception:** None.

### 99. Frosted Glass Empty-State Box
- **What it looks like:** Translucent floating card saying "No events yet."
- **Why it harms the design:** Looks unfinished and inconsistent with opaque siblings.
- **What to do instead:** Render a clean, centered empty state directly inside the opaque table/panel container.
- **Legitimate exception:** None.

### 100. Browser-Dependent Glass Fallbacks Breaking Contrast
- **What it looks like:** Semi-transparent cards becoming nearly invisible in browsers or low-power modes where `backdrop-filter` is disabled.
- **Why it harms the design:** Unpredictable accessibility failure on different demo machines.
- **What to do instead:** Rely on solid opaque colours that render identically everywhere.
- **Legitimate exception:** None.

---

## Category 6: Excessive Rounding (101–120)

### 101. Pill-Shaped (`9999px`) Multi-Line Cards
- **What it looks like:** Content boxes with massive 32–40px border radius clipping inner padding corners.
- **Why it harms the design:** Looks childish/bubbly and wastes corner space in dense enterprise layouts.
- **What to do instead:** Use disciplined 8–10px radius for major panels and 6px for inputs/buttons.
- **Legitimate exception:** Compact single-line status pills or toggle switches.

### 102. Giant Pill Buttons (`border-radius: 9999px`) for Dense Table Row Actions
- **What it looks like:** Oversized capsule-shaped `Approve` and `Reject` buttons inside 44px table rows.
- **Why it harms the design:** Feels like a consumer mobile checkout instead of a precision security console.
- **What to do instead:** Use compact 6px-radius rectangular buttons aligned neatly with table baselines.
- **Legitimate exception:** Standalone floating primary CTAs on consumer landing pages.

### 103. Concentric Radius Mismatch (Inner Radius Larger Than Outer Radius)
- **What it looks like:** A 12px-radius card containing a 16px-radius nested alert box with 8px padding.
- **Why it harms the design:** Creates awkward pinched corners that subconsciously feel sloppy.
- **What to do instead:** Follow `innerRadius = max(0, outerRadius - padding)` (e.g., 10px outer, 8px padding → 4–6px inner).
- **Legitimate exception:** Full-circle avatars (`50%`) inside rectangular cards.

### 104. Fully Rounded Search Inputs Next to Square Dropdowns
- **What it looks like:** A `9999px` pill search bar sitting right beside a `4px` filter select box.
- **Why it harms the design:** Breaks visual system cohesion along the same toolbar row.
- **What to do instead:** Standardize all toolbar inputs, selects, and buttons on the exact same `6px` radius token.
- **Legitimate exception:** Distinct global command-palette pill isolated in the top header.

### 105. Heavy Rounding on Dense Data Tables Clipping Header Corners
- **What it looks like:** `border-radius: 24px` on a table wrapper cutting off the first and last column headers.
- **Why it harms the design:** Clips text and forces excessive horizontal padding.
- **What to do instead:** Use `8px` radius on the table wrapper with `overflow: hidden` and generous 12–16px cell padding.
- **Legitimate exception:** None.

### 106. Bubble-Shaped Textareas for Approval Comments
- **What it looks like:** Multi-line comment boxes with `24px` corners where the first line of text sits awkwardly far from the top-left edge.
- **Why it harms the design:** Feels toy-like and wastes vertical padding.
- **What to do instead:** Use `6px` radius on all textareas.
- **Legitimate exception:** Single-line chat composer bars in consumer messaging apps.

### 107. Overly Rounded Code/JSON Inspection Blocks
- **What it looks like:** Monospace JSON payloads inside `24px`-radius bubble containers.
- **Why it harms the design:** Clashes with technical monospace geometry.
- **What to do instead:** Use `6px` radius on code/JSON blocks.
- **Legitimate exception:** None.

### 108. Circular (`50%`) Action Buttons With No Text Labels
- **What it looks like:** Three tiny floating circles for Approve, Reject, and Inspect with mystery icons.
- **Why it harms the design:** Ambiguous in high-stakes approval workflows where accidental clicks matter.
- **What to do instead:** Use clearly labelled rectangular buttons (`Approve`, `Reject`, `Details`).
- **Legitimate exception:** Universal single-purpose close (`×`) button in a modal corner with `aria-label`.

### 109. Asymmetric "Organic" Blob Radii (`border-radius: 30% 70% 70% 30%`)
- **What it looks like:** Squishy organic shapes wrapping security metrics or icons.
- **Why it harms the design:** Undermines precision and deterministic security branding.
- **What to do instead:** Use clean geometric rectangles and consistent radius tokens.
- **Legitimate exception:** Playful children's or wellness brands.

### 110. Mixing Sharp `0px` Panels With `24px` Bubbly Modals
- **What it looks like:** Crisp flat enterprise tables suddenly launching a huge ultra-rounded iOS-sheet dialog.
- **Why it harms the design:** Feels stitched together from two incompatible UI kits.
- **What to do instead:** Keep modals consistent with panel radius (`10–12px`).
- **Legitimate exception:** Full-bleed edge-to-edge mobile bottom sheets.

### 111. Pill-Shaped Tab Bars Floating Over Flat Content
- **What it looks like:** Thick grey capsule enclosing floating white pill tabs above a sharp-cornered table.
- **Why it harms the design:** Clashes with crisp structural alignment when overused for top-level navigation.
- **What to do instead:** Use clean bottom-bordered tabs (`2px solid #2563EB` active indicator) or restrained 6px segmented controls.
- **Legitimate exception:** Compact 2–3 option inline toggle (e.g., `Table | JSON`).

### 112. Oversized Rounded Checkboxes Resembling Radio Buttons
- **What it looks like:** `border-radius: 50%` on multi-select table checkboxes.
- **Why it harms the design:** Violates universal platform conventions (circles = single choice, squares = multi-select).
- **What to do instead:** Use `4px`-radius square checkboxes and circular radio buttons.
- **Legitimate exception:** Single-item task-completion checkmarks in to-do apps.

### 113. Rounding Full-Bleed Sticky Top Headers
- **What it looks like:** Giving the viewport-wide top navbar `border-radius: 0 0 20px 20px`.
- **Why it harms the design:** Creates awkward white corner triangles as content scrolls underneath.
- **What to do instead:** Keep full-width docked headers `border-radius: 0` with a crisp `1px solid #E2E8F0` bottom border.
- **Legitimate exception:** None.

### 114. Thick Pill Outlines Around Every Table Cell Value
- **What it looks like:** Wrapping `employee_001`, `email`, `read_emails`, and `ALLOW` all in separate rounded capsules on the same row.
- **Why it harms the design:** Turns the table into a noisy pile of jellybeans.
- **What to do instead:** Render IDs and tool/action names as clean plain/monospace text; reserve pills strictly for the semantic `decision` status.
- **Legitimate exception:** Multi-value tag arrays (e.g., `allowed_tools`) rendered as subtle compact `4px` tags.

### 115. Over-Rounded Sidebar Navigation Items Eating Padding
- **What it looks like:** `9999px` pill nav items inside a narrow 200px sidebar.
- **Why it harms the design:** Truncates labels prematurely and looks bubbly.
- **What to do instead:** Use `6px`-radius nav items with clean 8–12px horizontal padding.
- **Legitimate exception:** None.

### 116. Pill-Shaped Alert Banners Spanning Full Width
- **What it looks like:** A 1000px-wide error banner with `border-radius: 9999px`.
- **Why it harms the design:** Looks stretched and clips multi-line error details awkwardly.
- **What to do instead:** Use `8px` radius for full-width alert banners.
- **Legitimate exception:** Compact single-line floating toast pills.

### 117. Rounded Corners on Docked Side Drawers
- **What it looks like:** A right-edge inspection drawer with `24px` rounding on its top-right and bottom-right viewport edges.
- **Why it harms the design:** Leaves tiny background gaps in the corners of the screen.
- **What to do instead:** Keep viewport-docked drawer edges `0px` (or `8px` only on the inner floating edge if styled as a detached sheet).
- **Legitimate exception:** Intentionally detached floating drawers with uniform 12px margin on all four sides.

### 118. Extreme Rounding on Tooltip Arrows/Containers
- **What it looks like:** Capsule tooltips that collide awkwardly with their tiny triangular pointer.
- **Why it harms the design:** Pointer looks misaligned on curved edges.
- **What to do instead:** Use `6px` radius on compact tooltips.
- **Legitimate exception:** None.

### 119. Rounding Progress Track Without Rounding Inner Fill
- **What it looks like:** A pill track containing a sharp square inner progress bar sticking out of the curve.
- **Why it harms the design:** Immediate visual bug signalling lack of polish.
- **What to do instead:** Apply matching radius and `overflow: hidden` on the track.
- **Legitimate exception:** None.

### 120. Random Per-Component Radius Values (`3px`, `7px`, `13px`, `19px`, `28px`)
- **What it looks like:** Every developer inventing a different pixel radius in each CSS file.
- **Why it harms the design:** Erodes systematic enterprise polish.
- **What to do instead:** Lock to 3–4 CSS custom property tokens (`--radius-sm: 4px`, `--radius-md: 6px`, `--radius-lg: 10px`, `--radius-pill: 9999px`).
- **Legitimate exception:** None.

---

## Category 7: Floating Decorative Elements (121–140)

### 121. Floating Blurred Colour Orbs Drifting Behind Cards
- **What it looks like:** Large CSS-blurred cyan and violet circles positioned behind the dashboard.
- **Why it harms the design:** Pure AI-template noise that degrades contrast and wastes GPU resources.
- **What to do instead:** Keep `#F5F7FA` canvas completely clean and free of decorative orbs.
- **Legitimate exception:** None in LATCH.

### 122. Floating "AI Assistant" Sparkle FAB Covering Bottom-Right Controls
- **What it looks like:** A pulsing circular bot button pinned to `bottom: 24px; right: 24px` with no real purpose.
- **Why it harms the design:** Blocks pagination or drawer buttons and adds a fake/unwired control.
- **What to do instead:** Never add decorative floating action buttons; place real controls in structured toolbars.
- **Legitimate exception:** Real, wired customer-support widget in a production SaaS portal.

### 123. Floating Micro-Badges ("+12% ↑") Overlapping Card Corners
- **What it looks like:** Little pills positioned with negative margins hanging off the top-right edge of KPI tiles.
- **Why it harms the design:** Breaks grid alignment and causes clipping inside overflow containers.
- **What to do instead:** Place real metadata cleanly inside the card's internal flex layout.
- **Legitimate exception:** Compact numeric notification counter on a sidebar tab (e.g., pending approvals count `2`).

### 124. Animated Floating Particles / Constellations Canvas (`tsparticles`)
- **What it looks like:** Interactive spiderweb dots connecting behind a login or header bar.
- **Why it harms the design:** Classic 2016 crypto/AI cliché that screams template.
- **What to do instead:** Use clean flat surfaces and sharp typography.
- **Legitimate exception:** Interactive graph/network visualisations displaying real data nodes.

### 125. Decorative Floating Code Snippets Tilted at 6 Degrees
- **What it looks like:** Fake JSON snippets floating near headings for "tech vibes."
- **Why it harms the design:** Confuses operators by showing fake payloads alongside real audit logs.
- **What to do instead:** Display only real `arguments` and `execution_result` JSON from actual backend responses.
- **Legitimate exception:** Marketing documentation explaining the API schema.

### 126. Floating Animated Lock / Shield Icons Bobbing Up and Down
- **What it looks like:** CSS `@keyframes float` gently bouncing a giant shield graphic.
- **Why it harms the design:** Distracting, cliché, and violates LATCH's brand direction.
- **What to do instead:** Use a static, crisp geometric LATCH gate/bracket mark.
- **Legitimate exception:** None.

### 127. Unanchored Floating Filter Bar Hovering Mid-Page
- **What it looks like:** A filter toolbar floating over rows with a heavy shadow instead of sitting in the table header.
- **Why it harms the design:** Obscures rows and feels detached from the data it filters.
- **What to do instead:** Dock filters cleanly inside the top bar of the table panel.
- **Legitimate exception:** Bulk-action bar appearing **only** when one or more rows are explicitly checked.

### 128. Floating Decorative Status Dots Pulsing on Static Headers
- **What it looks like:** Green sonar-ping ripples next to every section heading ("Audit Log", "Agents").
- **Why it harms the design:** Overuses live-pulse semantics until nothing feels genuinely live.
- **What to do instead:** Show a subtle live indicator **only** on the actual backend health connection (`GET /health`).
- **Legitimate exception:** Genuine live streaming log tailing mode while actively connected.

### 129. Floating "Quick Stats" Tooltip Pills Scattered Over Diagrams
- **What it looks like:** Decorative callout bubbles floating over static boxes with fake latency numbers.
- **Why it harms the design:** Fabricates telemetry and clutters layout.
- **What to do instead:** Omit decorative callouts; show verified API data only.
- **Legitimate exception:** Real interactive chart hover tooltips bound to actual data points.

### 130. Floating Geometric Triangles/Crosses Sprinkled in Whitespace
- **What it looks like:** Tiny SVG `+`, `○`, and `△` confetti shapes placed in margins.
- **Why it harms the design:** Turns purposeful whitespace into cluttered noise.
- **What to do instead:** Respect whitespace as an active structural element.
- **Legitimate exception:** Playful consumer event microsites.

### 131. Floating "Feedback" Tab Glued Sideways to the Right Viewport Edge
- **What it looks like:** A vertical rotated blue button hugging the right edge of the browser.
- **Why it harms the design:** Interferes with scrollbars and side drawers, and is irrelevant in a hackathon console.
- **What to do instead:** Remove entirely.
- **Legitimate exception:** Real user-research feedback widget in a production beta.

### 132. Floating Cookie Consent Banner on a Localhost Prototype
- **What it looks like:** A fake GDPR modal blocking the dashboard on first load.
- **Why it harms the design:** Boilerplate template artifact with zero real cookies/analytics.
- **What to do instead:** Never include fake compliance banners.
- **Legitimate exception:** Real public websites using analytics/marketing cookies.

### 133. Floating Decorative Avatar Stacks ("+42 engineers online")
- **What it looks like:** Overlapping stock-photo circles claiming dozens of operators are online.
- **Why it harms the design:** Fabricates live user presence.
- **What to do instead:** Display real registered agents/employees from `GET /api/v1/agents`.
- **Legitimate exception:** Real collaborative multiplayer editors (e.g., Figma, Google Docs).

### 134. Floating Scroll-to-Top Rocket Button on Short Pages
- **What it looks like:** A persistent circular rocket icon hovering over the bottom right of a 900px page.
- **Why it harms the design:** Visual clutter when scrolling takes one wheel flick.
- **What to do instead:** Keep views concise and structured; only show back-to-top on very long documents if genuinely helpful.
- **Legitimate exception:** Multi-thousand-row log viewers after scrolling far down.

### 135. Floating Decorative Wave Shapes Behind KPI Numbers
- **What it looks like:** Static SVG sine waves placed behind numbers inside stat cards to look like charts.
- **Why it harms the design:** Misleads users into thinking there is a real trendline.
- **What to do instead:** Keep KPI tiles clean with exact numbers and zero fake curves.
- **Legitimate exception:** None.

### 136. Floating Ribbon "LIVE DEMO MODE" Blocking Navigation Links
- **What it looks like:** A fixed-position banner overlapping the top bar on smaller laptop screens.
- **Why it harms the design:** Breaks click targets during live judging.
- **What to do instead:** Render environment badges cleanly inline inside the header flex layout.
- **Legitimate exception:** None.

### 137. Floating Confetti Explosion When an Approval Succeeds
- **What it looks like:** Canvas confetti raining down after clicking `Approve` on a payment.
- **Why it harms the design:** Completely inappropriate tone for an enterprise security gateway.
- **What to do instead:** Show a calm, crisp confirmation banner with the returned `audit_event_id` and execution result.
- **Legitimate exception:** Consumer milestone celebrations (not security approvals).

### 138. Floating Sticky "Help & Docs" Bubble With Dead Links
- **What it looks like:** Bottom-left `?` button opening a menu of broken documentation links.
- **Why it harms the design:** Dead affordance.
- **What to do instead:** Omit unless backed by real working content.
- **Legitimate exception:** Production SaaS with maintained help center.

### 139. Floating Unaligned Breadcrumb Pill Above Sidebar
- **What it looks like:** A detached white pill showing `Home > Dashboard > Overview` floating in canvas padding.
- **Why it harms the design:** Redundant in a flat 1-level dashboard navigation.
- **What to do instead:** Use a clean page title inside the main workspace header.
- **Legitimate exception:** Deeply nested 3+ level resource hierarchies (e.g., Org → Project → Policy → Rule).

### 140. Floating Decorative Mouse-Scroll Indicator
- **What it looks like:** An animated wireframe mouse outline pulsing at the bottom of the screen.
- **Why it harms the design:** Marketing-site trope with zero place in an operational dashboard.
- **What to do instead:** Ensure primary operational content is immediately visible above the fold.
- **Legitimate exception:** Full-screen editorial showcases.

---

## Category 8: Generic Iconography (141–160)

### 141. Sparkles (`✨`) Icon Used for Everything AI-Related
- **What it looks like:** Three little stars next to headings, buttons, agents, and policy rules.
- **Why it harms the design:** Instant AI-slop signal and misrepresents LATCH's deterministic security controls.
- **What to do instead:** Use precise technical icons (gate, bracket, terminal, document, mail, database, ledger).
- **Legitimate exception:** Explicitly denoting a genuinely generative text-completion button.

### 142. Generic Glowing Brain Icon for the AI Agent
- **What it looks like:** A circuit-board human brain SVG representing `agent_001`.
- **Why it harms the design:** Cliché and explicitly disallowed by LATCH's brand direction.
- **What to do instead:** Use a clean geometric node/terminal or bracketed agent mark.
- **Legitimate exception:** Neuroscience/medical software.

### 143. Cliché Cybersecurity Shield-With-Checkmark Everywhere
- **What it looks like:** Huge shield icons on the logo, every KPI card, every row, and empty states.
- **Why it harms the design:** Generic antivirus aesthetic; contradicts LATCH's gate/latch identity.
- **What to do instead:** Use LATCH's distinctive gate/bracket motif for branding and crisp status indicators for decisions.
- **Legitimate exception:** A subtle 16px policy/rule icon where semantically standard, never as the primary brand mark.

### 144. Friendly Cartoon Robot Head for Enterprise Agents
- **What it looks like:** A smiling toy robot icon representing an automated enterprise assistant.
- **Why it harms the design:** Trivializes enterprise security risk.
- **What to do instead:** Use restrained geometric monogram or technical agent identifiers (`agent_001`).
- **Legitimate exception:** Consumer chatbot toys.

### 145. Mixing 4 Different Icon Libraries and Stroke Weights
- **What it looks like:** Filled Material icons next to thin 1px Feather strokes next to duotone FontAwesome next to emojis.
- **Why it harms the design:** Looks chaotic and uncoordinated across components.
- **What to do instead:** Standardize on one consistent icon style (uniform `1.5px` or `1.75px` stroke, consistent `16px`/`20px` sizes).
- **Legitimate exception:** Brand/tool logomarks where official geometry differs.

### 146. Using Raw OS Emojis (`🔥`, `🚨`, `✅`, `❌`) as Production UI Icons
- **What it looks like:** Emoji sirens and red X marks inside enterprise tables and nav items.
- **Why it harms the design:** Renders inconsistently across Windows/macOS/Linux and feels unprofessional.
- **What to do instead:** Use crisp, uniform inline SVGs styled with semantic palette tokens.
- **Legitimate exception:** User-authored free-text comments or chat messages.

### 147. Icon-Only Navigation With Ambiguous Metaphors
- **What it looks like:** A sidebar of unlabeled icons (lightning bolt, flame, eye, key) forcing users to guess what each page is.
- **Why it harms the design:** High cognitive load and slow navigation during demos.
- **What to do instead:** Always pair icons with crisp text labels ("Overview", "Approvals", "Audit Log", "Agents").
- **Legitimate exception:** Universally understood utility icons (close `×`, search magnifying glass) with `aria-label` and tooltip.

### 148. Oversized 64px Icons Inside Small KPI Cards
- **What it looks like:** A massive faint blue icon swallowing half of a 120px stat tile.
- **Why it harms the design:** Competes visually with the actual metric number.
- **What to do instead:** Let the crisp numeric value lead; use a restrained 16–18px icon beside the label or omit icons entirely.
- **Legitimate exception:** Centered empty-state illustrations when a table genuinely has zero rows.

### 149. Decorative Icon Placed Inside Every Table Cell
- **What it looks like:** Adding an icon before every employee ID, every timestamp, every tool name, and every reason.
- **Why it harms the design:** Creates visual noise and slows horizontal scanning.
- **What to do instead:** Use icons sparingly (e.g., tool category or status dot) so they carry real visual signal.
- **Legitimate exception:** File-type icons in a dedicated file browser.

### 150. Using a Padlock Icon for Both "Allowed" and "Blocked"
- **What it looks like:** Green padlock for `ALLOW` and red padlock for `BLOCK`.
- **Why it harms the design:** Semantically confusing—does a green lock mean locked/blocked or safe/allowed?
- **What to do instead:** Pair distinct shapes with text labels: check/pass for `ALLOW`, slash/stop for `BLOCK`, clock/gate for `REQUIRE_APPROVAL`.
- **Legitimate exception:** None.

### 151. Misaligned Icon Baselines Next to Text
- **What it looks like:** Icons sitting 3px too high or low relative to adjacent 14px text.
- **Why it harms the design:** Immediate sign of unpolished CSS.
- **What to do instead:** Use `display: inline-flex; align-items: center; gap: 6px;` and `flex-shrink: 0` on all icons.
- **Legitimate exception:** None.

### 152. Stretched or Non-Square SVG `viewBox` Icons
- **What it looks like:** An icon squished horizontally because width/height didn't match `viewBox`.
- **Why it harms the design:** Looks visibly broken.
- **What to do instead:** Always use square `viewBox="0 0 24 24"` (or `0 0 20 20`) with explicit equal `width` and `height`.
- **Legitimate exception:** Intentionally rectangular wordmarks or horizontal gate marks.

### 153. Hardcoded Black `#000000` Icons on `#172033` / `#64748B` Text
- **What it looks like:** Harsh pure-black icons overpowering softer slate secondary labels.
- **Why it harms the design:** Visual imbalance.
- **What to do instead:** Set SVG `stroke="currentColor"` so icons automatically inherit the parent text token.
- **Legitimate exception:** None.

### 154. Using a Lightning Bolt (`⚡`) to Mean "Security" or "Gateway"
- **What it looks like:** Lightning bolts on every AI action and policy rule.
- **Why it harms the design:** Implies speed/power rather than controlled authorisation.
- **What to do instead:** Use precise metaphors (gate, filter, check, audit log).
- **Legitimate exception:** Genuine performance/latency diagnostics.

### 155. Tiny 10px Complex Icons With 15 Fine Lines
- **What it looks like:** A detailed server-rack illustration shrunk down to 12×12px.
- **Why it harms the design:** Renders as an unreadable grey smudge.
- **What to do instead:** Use simple geometric icons designed specifically for 16–20px grids.
- **Legitimate exception:** None.

### 156. Icons Repeating Exact Words Without Adding Value
- **What it looks like:** Putting a calendar icon next to the word "Date", a user icon next to "User", and a tag icon next to "ID" in every table column header.
- **Why it harms the design:** Clutters column headers and forces premature header wrapping.
- **What to do instead:** Keep table column headers clean text (`Timestamp`, `Employee`, `Tool`, `Decision`).
- **Legitimate exception:** Sort direction indicator arrows on sortable headers.

### 157. Colour-Only Status Dots Without Shape or Text
- **What it looks like:** A bare 8px red or green dot in the Decision column with no text label.
- **Why it harms the design:** Fails colour-blind accessibility (WCAG 1.4.1) and forces users to memorize colour meanings.
- **What to do instead:** Always include explicit text (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`) alongside colour.
- **Legitimate exception:** Compact supplementary indicator when full status text appears immediately adjacent.

### 158. Generic Globe Icon for Local Simulated Tools
- **What it looks like:** Using a world globe to represent the local company database or file sandbox.
- **Why it harms the design:** Inaccurate metaphor that misrepresents local enterprise scope.
- **What to do instead:** Use domain-accurate icons (envelope for Email, folder/file for Files, cylinder for Database, card/banknote for Payment).
- **Legitimate exception:** Marking genuinely external outbound domains (e.g., `attacker@external.com`).

### 159. Spinning Gear Icons Animating Permanently on Settings/Policy Panels
- **What it looks like:** Continuously rotating cogs next to "Policy Engine Active."
- **Why it harms the design:** Distracts the eye and looks like an infinite loading spinner.
- **What to do instead:** Reserve spinning animation strictly for active in-flight network requests.
- **Legitimate exception:** None.

### 160. Duotone Icons With Unrelated Accent Colours
- **What it looks like:** Teal-and-orange duotone icons inside a `#2563EB` enterprise light UI.
- **Why it harms the design:** Introduces unapproved hues that clash with semantic status colours.
- **What to do instead:** Restrict icon colours strictly to palette neutrals (`#64748B`, `#172033`), `#2563EB`, or semantic state colours.
- **Legitimate exception:** None.

---

## Category 9: AI-Generated Illustrations (161–180)

### 161. Glossy Midjourney Cyberpunk Hacker Graphic in Header
- **What it looks like:** A dark neon-lit hooded figure surrounded by floating holographic code.
- **Why it harms the design:** Cliché, clashes completely with `#F5F7FA` light enterprise UI, and screams stock AI art.
- **What to do instead:** Use clean UI structure, typography, and real gateway data.
- **Legitimate exception:** None in LATCH.

### 162. Corporate Memphis Flat-Vector People With Giant Purple Hands
- **What it looks like:** Generic wavy-limbed cartoon characters holding a giant magnifying glass in empty states.
- **Why it harms the design:** Feels dated, generic, and mismatched with serious cybersecurity infrastructure.
- **What to do instead:** Use crisp, quiet typographic empty states with a single subtle 24px geometric icon.
- **Legitimate exception:** Friendly consumer onboarding apps, not security gateways.

### 163. AI-Generated Isometric Server Room Illustration With Garbled Text
- **What it looks like:** Raster image of glowing cubes containing mangled AI-rendered pseudo-letters.
- **Why it harms the design:** Garbled text immediately signals low-effort AI slop.
- **What to do instead:** Use clean Mermaid diagrams in docs and crisp vector/HTML structure in UI.
- **Legitimate exception:** None.

### 164. Photorealistic AI Robot Shaking Hands With a Human Executive
- **What it looks like:** Uncanny valley stock image placed on a welcome panel.
- **Why it harms the design:** Cheesy, distracting, and zero informational value.
- **What to do instead:** Omit stock/AI photography from the operational console entirely.
- **Legitimate exception:** None.

### 165. Decorative AI-Generated Avatars for Simulated Employees
- **What it looks like:** Glossy, overly airbrushed AI portraits for `employee_001` and `security_admin_001`.
- **Why it harms the design:** Distracting, inconsistent, and unnecessary weight in a clean enterprise table.
- **What to do instead:** Use crisp monospace IDs (`employee_001`) and clean two-letter neutral initials if avatars are needed.
- **Legitimate exception:** Real corporate directory profile photos in production.

### 166. Oversized Empty-State Raster Artwork Pushing Action Buttons Off Screen
- **What it looks like:** A 360px-tall illustration when `audit_events` is empty.
- **Why it harms the design:** Wastes vertical space and feels theatrical.
- **What to do instead:** Keep empty states compact (120–160px tall) with a clear explanation ("No audit events recorded yet").
- **Legitimate exception:** None.

### 167. Mismatched Illustration Styles Across Different Views
- **What it looks like:** 3D clay render on Overview, line-art cartoon on Approvals, photorealistic banner on Agents.
- **Why it harms the design:** Breaks visual unity completely.
- **What to do instead:** Avoid decorative illustrations altogether; rely on cohesive typographic and tabular design.
- **Legitimate exception:** None.

### 168. Heavy Uncompressed PNG Illustrations Slowing Initial Load
- **What it looks like:** Multi-megabyte AI-generated PNGs bundled into `frontend/public/` for decorative backgrounds.
- **Why it harms the design:** Bloats repo size and slows rendering for zero functional value.
- **What to do instead:** Keep assets minimal and vector-based (small clean SVGs only).
- **Legitimate exception:** Real product screenshots in external documentation.

### 169. White-Box JPEG Illustrations Floating Awkwardly on `#F5F7FA` Canvas
- **What it looks like:** An illustration with a stark `#FFFFFF` square bounding box sitting on a `#F5F7FA` background.
- **Why it harms the design:** Looks like a sloppy copy-paste.
- **What to do instead:** Omit decorative raster art; use transparent clean SVGs when visuals are genuinely required.
- **Legitimate exception:** Framed screenshots with intentional 1px `#E2E8F0` borders.

### 170. AI-Generated "Circuit Brain" Watermark Behind Login or Header
- **What it looks like:** Faded neural-network lines stretched behind the LATCH title.
- **Why it harms the design:** Generic AI cliché contradicting LATCH's deterministic gate identity.
- **What to do instead:** Keep backgrounds crisp and clean.
- **Legitimate exception:** None.

### 171. Decorative Mascot Character Offering "Security Tips"
- **What it looks like:** A cartoon owl/dog/bot in the corner saying "Tip: Always check approvals!"
- **Why it harms the design:** Infantile tone for an enterprise security gateway.
- **What to do instead:** Present concise, factual inline context directly in the approval review panel.
- **Legitimate exception:** Consumer educational apps (e.g., Duolingo).

### 172. Complex Abstract 3D Glass Torus Floating Next to Page Title
- **What it looks like:** A shiny iridescent donut rendered via AI or Blender next to "LATCH Gateway."
- **Why it harms the design:** Zero semantic connection to AI agent security.
- **What to do instead:** Use functional architectural clarity and real metrics.
- **Legitimate exception:** 3D graphics/design software showcases.

### 173. AI-Generated Illustration Depicting Fake Analytics Dashboards
- **What it looks like:** Putting a picture of a futuristic hologram dashboard inside the actual dashboard.
- **Why it harms the design:** Absurd and redundant.
- **What to do instead:** Show the real dashboard data.
- **Legitimate exception:** None.

### 174. Low-Resolution Upscaled Artwork With Visible Compression Artifacts
- **What it looks like:** Blurry raster banners that pixelate on Retina/HiDPI displays.
- **Why it harms the design:** Immediately makes the product look amateurish.
- **What to do instead:** Use crisp CSS, typography, and SVG vectors that scale cleanly at any DPI.
- **Legitimate exception:** None.

### 175. Decorative Padlock-Over-Earth Artwork on Error Pages
- **What it looks like:** Dramatic sci-fi artwork when `GET /health` fails.
- **Why it harms the design:** Distracts from the actionable troubleshooting message.
- **What to do instead:** Show a clear, factual error state: "Cannot reach LATCH backend at `http://127.0.0.1:8000` — Retry."
- **Legitimate exception:** None.

### 176. AI-Generated Banner Images Cropping Important Visual Elements on Resize
- **What it looks like:** Responsive container slicing a decorative illustration awkwardly in half.
- **Why it harms the design:** Looks broken across laptop vs. projector resolutions.
- **What to do instead:** Build purely responsive structural layouts without decorative banners.
- **Legitimate exception:** None.

### 177. Dark-Background AI Artwork Pasted Into a Light-Theme Card
- **What it looks like:** Pitch-black neon sci-fi thumbnail sitting inside a bright `#FFFFFF` card.
- **Why it harms the design:** Harsh visual jolt that breaks light-theme harmony.
- **What to do instead:** Keep all visual elements native to the light palette.
- **Legitimate exception:** Actual dark-themed code screenshot if explicitly illustrating a terminal.

### 178. Decorative Storytelling Comics Explaining Prompt Injection Inside the Console
- **What it looks like:** A 4-panel cartoon taking up half the Overview tab.
- **Why it harms the design:** Belongs in a pitch deck, not inside the live security console.
- **What to do instead:** Let the real live attack scenario execution and audit trail tell the story.
- **Legitimate exception:** External presentation slides.

### 179. AI-Generated Faux-Handwritten Signatures on Approval Receipts
- **What it looks like:** Fake cursive signature image rendered when an approval is accepted.
- **Why it harms the design:** Gimmicky and fabricates legal e-signature semantics.
- **What to do instead:** Display verified metadata: `reviewer_id`, `decided_at` (UTC), `comment`, and `audit_event_id`.
- **Legitimate exception:** Actual e-signature products (DocuSign).

### 180. Generic "Matrix Falling Green Code" Background Graphic
- **What it looks like:** Cascading green katakana/binary characters behind a security panel.
- **Why it harms the design:** Most overused cybersecurity cliché in history; kills legibility.
- **What to do instead:** Use calm, authoritative `#F5F7FA` / `#FFFFFF` / `#172033` surfaces.
- **Legitimate exception:** None.

---

## Category 10: Fake 3D Effects (181–200)

### 181. Neumorphism (Soft Extruded Plastic Buttons on Grey Canvas)
- **What it looks like:** Double light/dark inset-outset shadows making buttons look like squishy grey rubber.
- **Why it harms the design:** Terrible contrast, ambiguous interactive boundaries, and fails accessibility.
- **What to do instead:** Use crisp `#FFFFFF` surfaces with 1px `#E2E8F0` borders and solid `#2563EB` primary buttons.
- **Legitimate exception:** None in enterprise security consoles.

### 182. Mouse-Driven 3D Tilt Perspective (`rotateX`/`rotateY`) on Data Cards
- **What it looks like:** KPI cards wobbling in 3D space as the user moves their mouse across the table.
- **Why it harms the design:** Makes text blurry during transforms and feels deeply unprofessional.
- **What to do instead:** Keep all operational containers completely flat and stable.
- **Legitimate exception:** Collectible trading-card showcases.

### 183. Beveled 3D Embossed Borders on Panels
- **What it looks like:** Thick bright-top / dark-bottom borders mimicking Windows 95 chiseled steel.
- **Why it harms the design:** Looks dated and visually heavy.
- **What to do instead:** Use clean 1px flat `#E2E8F0` hairlines.
- **Legitimate exception:** None.

### 184. 3D Extruded "Pushable" Buttons With Thick Bottom Ledges
- **What it looks like:** Toy-like arcade buttons (`border-bottom: 6px solid #1E40AF`) that sink 6px on click.
- **Why it harms the design:** Gamified consumer aesthetic mismatched with calm enterprise governance.
- **What to do instead:** Use flat, crisp buttons with subtle hover/active colour shifts.
- **Legitimate exception:** Children's learning games.

### 185. Fake 3D Pie Charts With Tilted Extruded Slices
- **What it looks like:** Perspective-skewed 3D pie chart showing Allowed vs. Blocked percentages.
- **Why it harms the design:** Perspective distortion literally falsifies visual proportions (front slices look larger than equal back slices).
- **What to do instead:** Use exact integers, horizontal segmented bars, or flat 2D charts only when backed by sufficient real data.
- **Legitimate exception:** None — 3D pie charts are universally bad data visualisation.

### 186. Fake 3D Bar Charts With Extruded Depth Faces
- **What it looks like:** Isometric rectangular prisms making it impossible to read exact bar heights against the Y-axis.
- **Why it harms the design:** Reduces numerical reading precision.
- **What to do instead:** Use clean flat 2D bars with exact numeric labels.
- **Legitimate exception:** None.

### 187. Isometric Skewed UI Previews Inside the Live App
- **What it looks like:** Tilting a real component with `transform: skewY(-6deg)` for "visual flair."
- **Why it harms the design:** Distorts typography and breaks usability.
- **What to do instead:** Keep every live interface element strictly orthogonal (`0deg`).
- **Legitimate exception:** Static marketing hero graphics outside the app.

### 188. Glossy 3D Metallic Status Orbs Instead of Crisp Badges
- **What it looks like:** Shiny red/green glass marbles with specular white highlights for `BLOCK`/`ALLOW`.
- **Why it harms the design:** 2006 skeuomorphism that lacks text labels and looks dated.
- **What to do instead:** Use flat semantic badges with crisp text (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`).
- **Legitimate exception:** None.

### 189. Heavy Inset Shadows Making Tables Look Sunk in a Pit
- **What it looks like:** Deep dark `box-shadow: inset 0 4px 12px rgba(0,0,0,0.2)` around audit tables.
- **Why it harms the design:** Creates muddy edges around the first row and header.
- **What to do instead:** Use clean flat `#FFFFFF` containers with a crisp 1px `#E2E8F0` border.
- **Legitimate exception:** Subtle 1px inset shadow on focused text inputs if desired.

### 190. 3D Carousel / Coverflow for Switching Agents or Scenarios
- **What it looks like:** Angled rotating cards swinging through 3D space to pick `agent_001`.
- **Why it harms the design:** Slow, gimmicky, and hides sibling options.
- **What to do instead:** Use a clean flat table, list, or compact selector.
- **Legitimate exception:** None in an operational console.

### 191. Fake Chrome/Metallic Text Effects on Brand Title
- **What it looks like:** Reflective silver gradient + drop shadow on "LATCH."
- **Why it harms the design:** Cheap, illegible, and off-brand.
- **What to do instead:** Render "LATCH" in solid crisp `#172033` with clean letter spacing.
- **Legitimate exception:** None.

### 192. 3D Flip Transitions Between Tabs
- **What it looks like:** Rotating the entire viewport 180 degrees along the Y-axis when clicking "Audit Log."
- **Why it harms the design:** Causes motion sickness and slows down workflow.
- **What to do instead:** Instantaneous clean view switches (or subtle 100–150ms opacity transition).
- **Legitimate exception:** None.

### 193. Fake 3D Toggle Switches With Heavy Plastic Ridges
- **What it looks like:** Oversized skeuomorphic light-switch graphics for simple boolean filters.
- **Why it harms the design:** Visually loud and wastes toolbar space.
- **What to do instead:** Use clean minimal flat checkboxes or compact flat toggles.
- **Legitimate exception:** None.

### 194. Stacked 3D Card Deck Effect Behind Pending Approvals
- **What it looks like:** Fake peeking card layers stacked beneath an approval card to imply "more items."
- **Why it harms the design:** Hides how many approvals actually exist and obscures details of subsequent items.
- **What to do instead:** Show all pending approvals clearly in a structured queue/table with exact count.
- **Legitimate exception:** None.

### 195. 3D Perspective Floor Grid Under Header
- **What it looks like:** Synthwave receding horizon grid lines in CSS perspective.
- **Why it harms the design:** Retro-arcade aesthetic totally alien to enterprise security.
- **What to do instead:** Use crisp horizontal structural dividers.
- **Legitimate exception:** None.

### 196. Faux-3D Layered Paper-Cut Drop Shadows on Modals
- **What it looks like:** Five stacked offset coloured rectangles behind a dialog box.
- **Why it harms the design:** Brutalist/poster styling that clashes with calm enterprise SaaS.
- **What to do instead:** Use one clean subtle elevation shadow + `1px solid #E2E8F0` border.
- **Legitimate exception:** Deliberate neo-brutalist creative brands (not LATCH).

### 197. 3D Rotating Cube Loader
- **What it looks like:** A spinning wireframe 3D cube while fetching `/api/v1/audit/events`.
- **Why it harms the design:** Distracting and disproportionate for a fast local API call.
- **What to do instead:** Use a quiet neutral skeleton row or minimal 16px circular spinner.
- **Legitimate exception:** 3D CAD/WebGL loading screens.

### 198. Skeuomorphic Leather/Paper Texture Behind Audit Logs
- **What it looks like:** Repeating noise/paper grain PNG behind the audit table.
- **Why it harms the design:** Lowers contrast of small monospace text.
- **What to do instead:** Keep surfaces clean solid `#FFFFFF`.
- **Legitimate exception:** None.

### 199. 3D Ribbon Fold Banners Over Panel Edges
- **What it looks like:** CSS triangle folds wrapping a banner around the left and right edges of a card.
- **Why it harms the design:** Dated 2011 blog decoration that breaks clean alignment.
- **What to do instead:** Keep headers flush inside the container's padding grid.
- **Legitimate exception:** None.

### 200. WebGL / Three.js Canvas Imported Just for a Decorative Background
- **What it looks like:** Pulling in `three` (600KB+) to render a spinning 3D mesh behind the dashboard.
- **Why it harms the design:** Violates minimal-dependency rules, slows startup, and adds zero security value.
- **What to do instead:** Zero unnecessary 3D libraries; focus 100% on crisp data and real interactions.
- **Legitimate exception:** Actual 3D scientific/spatial visualisation apps.

---

## Category 11: Excessive Shadows (201–220)

### 201. Heavy Black Drop Shadows (`0 20px 50px rgba(0,0,0,0.35)`) on Flat Cards
- **What it looks like:** Every KPI card casting a huge muddy charcoal smog onto `#F5F7FA`.
- **Why it harms the design:** Makes the interface look dirty, heavy, and floating awkwardly above the page.
- **What to do instead:** Rely on 1px `#E2E8F0` borders with either no shadow or an ultra-subtle `0 1px 2px rgba(23,32,51,0.04)`.
- **Legitimate exception:** Transient floating overlays (modals, popovers, dropdowns).

### 202. Coloured Drop Shadows Matching Card Status (`0 12px 30px rgba(220,38,38,0.4)`)
- **What it looks like:** Blocked metric tiles casting a bright red haze onto neighbouring cards.
- **Why it harms the design:** Bleeds across grid gutters and turns clean surfaces muddy.
- **What to do instead:** Keep shadows strictly neutral slate (`rgba(23,32,51,...)`) and subtle.
- **Legitimate exception:** None in a light enterprise console.

### 203. Drop Shadows on Inline Badges and Pills
- **What it looks like:** `ALLOW` and `BLOCK` pills inside table rows casting individual drop shadows.
- **Why it harms the design:** Adds noise to every single row and slows visual scanning.
- **What to do instead:** Keep status badges 100% flat with crisp borders/fills.
- **Legitimate exception:** None.

### 204. Shadows Applied to Every Individual Table Row
- **What it looks like:** Turning each `<tr>` into a floating shadowed bar separated by 8px gaps.
- **Why it harms the design:** Breaks vertical column scanlines and wastes vertical screen height.
- **What to do instead:** Keep rows flush inside one `#FFFFFF` table container separated by 1px `#E2E8F0` dividers.
- **Legitimate exception:** None for dense audit tables.

### 205. Text Drop Shadows (`text-shadow`) on Body or Heading Copy
- **What it looks like:** Blurry grey or white halos behind dashboard titles and KPI numbers.
- **Why it harms the design:** Makes crisp sans-serif and monospace text look fuzzy.
- **What to do instead:** Never use `text-shadow` on light-theme UI copy; achieve legibility through solid contrast (`#172033` on `#FFFFFF`).
- **Legitimate exception:** Text overlaid directly on variable photography (avoided in LATCH).

### 206. Hard Offset Comic Shadows (`box-shadow: 6px 6px 0 #172033`)
- **What it looks like:** Thick solid black offset rectangles behind every button and panel.
- **Why it harms the design:** Neo-brutalist zine styling that clashes with calm, trustworthy enterprise security.
- **What to do instead:** Use subtle borders and restrained modern elevation.
- **Legitimate exception:** Deliberate neo-brutalist indie brands (not LATCH).

### 207. Upward Shadows on Top Navigation Bars
- **What it looks like:** Negative Y-offset shadow bleeding upward or sideways awkwardly.
- **Why it harms the design:** Violates consistent top-down light physics.
- **What to do instead:** Use a clean 1px `#E2E8F0` bottom border on the top bar.
- **Legitimate exception:** Bottom-docked sticky action bars using a gentle upward `0 -2px 8px rgba(23,32,51,0.06)`.

### 208. Conflicting Elevation Levels (Lower Element Casting Larger Shadow Than Modal)
- **What it looks like:** Background KPI cards having `shadow-xl` while the open approval modal has `shadow-sm`.
- **Why it harms the design:** Breaks spatial depth hierarchy so the modal feels recessed.
- **What to do instead:** Strict elevation scale: canvas (`none`) < surface (`none` or `xs`) < dropdown (`sm`) < modal/drawer (`md`).
- **Legitimate exception:** None.

### 209. Shadows Clipped Abruptly by Parent `overflow: hidden`
- **What it looks like:** Card shadows sliced cleanly off on the left and right edges by a tight wrapper.
- **Why it harms the design:** Obvious CSS bug that looks sloppy.
- **What to do instead:** Use crisp 1px borders (which never clip) or give parent wrappers sufficient padding for elevation shadows.
- **Legitimate exception:** None.

### 210. Heavy Hover Shadow Explosion on Non-Interactive Containers
- **What it looks like:** Static summary panels suddenly ballooning with a 30px drop shadow on mouse hover.
- **Why it harms the design:** Tricks users into clicking things that aren't clickable.
- **What to do instead:** Zero hover elevation on non-interactive panels.
- **Legitimate exception:** Clickable cards that navigate or open a drawer.

### 211. Drop Shadows on SVG Icons Inside Tables
- **What it looks like:** `filter: drop-shadow(...)` on 16px icons.
- **Why it harms the design:** Blurs crisp 1.5px SVG strokes.
- **What to do instead:** Keep UI icons completely flat and razor sharp.
- **Legitimate exception:** None.

### 212. Layered 5-Shadow "Realistic Ambient" Stack on Every Input Field
- **What it looks like:** Massive multi-layer box shadows under a simple search input.
- **Why it harms the design:** Makes inputs look like floating popups instead of grounded form fields.
- **What to do instead:** Use a crisp 1px border (`#CBD5E1`) and clean 2px `#2563EB` focus ring.
- **Legitimate exception:** Standalone global command palette modal (`Cmd+K`).

### 213. Heavy Drop Shadows Under Sticky Table Headers Covering First Row
- **What it looks like:** A 20px dark gradient shadow falling from `<thead>` across the first data row.
- **Why it harms the design:** Darkens and obscures the top-most (most recent) audit event.
- **What to do instead:** Use a crisp `1px solid #E2E8F0` bottom border on `<thead>` (and at most a tiny `2px` shadow only once scrolled).
- **Legitimate exception:** None.

### 214. Shadows on Divider Lines
- **What it looks like:** `<hr>` elements styled with drop shadows.
- **Why it harms the design:** Looks like an embossed 1998 HTML rule.
- **What to do instead:** Use `1px solid #E2E8F0`.
- **Legitimate exception:** None.

### 215. Unnecessary Shadow on Full-Width Page Wrapper
- **What it looks like:** Centering the entire app inside a shadowed white box floating on grey margins.
- **Why it harms the design:** Feels cramped and wastes desktop width on wide monitors.
- **What to do instead:** Let the `#F5F7FA` canvas span full viewport width with a well-proportioned `max-width` content container (e.g., 1280–1440px).
- **Legitimate exception:** Single-column print-preview or document editors.

### 216. Dark Pure-Black `rgba(0,0,0,0.5)` Shadow on Primary Blue Buttons
- **What it looks like:** Harsh black mud underneath `#2563EB` buttons.
- **Why it harms the design:** Clashes with crisp light-theme surfaces.
- **What to do instead:** Keep buttons flat or use a barely perceptible `0 1px 2px rgba(23,32,51,0.08)`.
- **Legitimate exception:** Floating action buttons over busy maps/photos (not used in LATCH).

### 217. Inset Shadows on Read-Only Badges or Tags
- **What it looks like:** Recessed shadow making a status pill look like a pressed-in text input.
- **Why it harms the design:** Confuses read-only labels with editable controls.
- **What to do instead:** Keep read-only tags flat.
- **Legitimate exception:** None.

### 218. Shadow Bleed Across Tight 4px Grid Gaps
- **What it looks like:** Overlapping shadows between tightly spaced sibling tiles creating dark grey bands.
- **Why it harms the design:** Looks muddy and cluttered.
- **What to do instead:** Use generous 16–20px grid gaps and flat 1px borders instead of overlapping shadows.
- **Legitimate exception:** None.

### 219. Shadow Transitions Lagging Behind Layout Resizes
- **What it looks like:** Animating `box-shadow` on 50 rows simultaneously when expanding/filtering.
- **Why it harms the design:** Triggers expensive browser repaints and janky scrolling.
- **What to do instead:** Avoid heavy animated shadows on repeating list items.
- **Legitimate exception:** Subtle hover transition on a single primary dialog/card.

### 220. Using Shadows as the Only Boundary Between `#FFFFFF` Card and `#FFFFFF` Background
- **What it looks like:** White card on white background separated solely by a faint blurry shadow.
- **Why it harms the design:** Edges disappear on low-contrast projectors during hackathon demos.
- **What to do instead:** Place `#FFFFFF` surfaces on `#F5F7FA` canvas with explicit `1px solid #E2E8F0` borders.
- **Legitimate exception:** None.

---

## Category 12: Glow and Neon Effects (221–240)

### 221. Neon Cyan/Magenta Outer Glow on Cards (`0 0 20px #00FFFF`)
- **What it looks like:** Radioactive halo lighting up dashboard tiles.
- **Why it harms the design:** Gaming/cyberpunk cliché completely incompatible with calm enterprise light mode.
- **What to do instead:** Use crisp `#E2E8F0` borders and `#2563EB` focus/selection states.
- **Legitimate exception:** None in LATCH.

### 222. Pulsing Neon Green Glow Around "System Healthy" Badge
- **What it looks like:** Bright lime radioactive aura throbbing around `status: ok`.
- **Why it harms the design:** Distracts operators while reading audit logs.
- **What to do instead:** Use a calm, static `#16A34A` dot and concise text (`Backend Connected`).
- **Legitimate exception:** None.

### 223. Glowing Red Siren Aura Around Every `BLOCK` Row
- **What it looks like:** Neon crimson box-shadow pulsing on every blocked historical audit event.
- **Why it harms the design:** Exhausts the eye when viewing a history of 10 blocked attack attempts.
- **What to do instead:** Use clean flat `#FEF2F2` / `#DC2626` semantic badges that remain calm and scannable.
- **Legitimate exception:** None.

### 224. Neon Text Glow (`text-shadow: 0 0 10px #2563EB`) on KPI Numbers
- **What it looks like:** Fuzzy blue aura around large digits.
- **Why it harms the design:** Reduces numeric sharpness and looks gimmicky.
- **What to do instead:** Render tabular numerals (`font-variant-numeric: tabular-nums`) in crisp solid `#172033`.
- **Legitimate exception:** None.

### 225. Electric Glowing Focus Borders (`0 0 15px #3B82F6`) on Inputs
- **What it looks like:** Massive blurry blue fog bleeding out of focused search boxes.
- **Why it harms the design:** Obscures adjacent labels and looks messy.
- **What to do instead:** Use a crisp, tight `2px solid #2563EB` focus ring (with `2px` offset or `0 0 0 3px #DBEAFE`).
- **Legitimate exception:** None.

### 226. Animated Laser-Beam Scanning Line Sweeping Across Cards
- **What it looks like:** A glowing horizontal line endlessly scanning up and down a "Policy Engine" box.
- **Why it harms the design:** Pure sci-fi movie prop with zero functional meaning.
- **What to do instead:** Show real policy decision results and reason strings.
- **Legitimate exception:** None.

### 227. Neon Laser-Border Chase Animation Around Primary Button
- **What it looks like:** Conic-gradient glowing light orbiting around an `Approve` button.
- **Why it harms the design:** Cheapens a serious financial/security approval action into a casino button.
- **What to do instead:** Use a solid, confident `#2563EB` or `#16A34A` button.
- **Legitimate exception:** None.

### 228. Glowing Neon Underlines Under Navigation Tabs
- **What it looks like:** Bright blue bar casting a fuzzy downward light cone onto the content below.
- **Why it harms the design:** Visual clutter and uneven contrast.
- **What to do instead:** Use a razor-sharp `2px solid #2563EB` bottom border.
- **Legitimate exception:** None.

### 229. Fluorescent Yellow (`#FFFF00`) Highlights for `REQUIRE_APPROVAL`
- **What it looks like:** Blinding neon yellow badges with white or black text.
- **Why it harms the design:** Harsh on the eyes and often fails contrast on light backgrounds.
- **What to do instead:** Use the approved amber warning token `#D97706` paired with soft `#FEF3C7` background and dark `#92400E` text.
- **Legitimate exception:** None.

### 230. Neon Lime (`#00FF00`) Used for `ALLOW` Decisions
- **What it looks like:** Pure `#00FF00` terminal green on a `#FFFFFF` surface.
- **Why it harms the design:** Illegible on white (contrast ratio ~1.3:1) and causes eye strain.
- **What to do instead:** Use approved `#16A34A` (or `#15803D` text on `#DCFCE7` fill) for high contrast.
- **Legitimate exception:** None.

### 231. Glowing Halo Behind Logo Mark
- **What it looks like:** Fuzzy blue spotlight radiating behind the LATCH logo in the navbar.
- **Why it harms the design:** Makes the brand mark look blurry and amateurish.
- **What to do instead:** Render a razor-sharp vector LATCH gate/bracket mark on solid `#FFFFFF`.
- **Legitimate exception:** None.

### 232. Neon Progress/Loader Bars With Trailing Sparks
- **What it looks like:** Glowing blue laser bar shooting across the top of the page.
- **Why it harms the design:** Overly theatrical for fast local requests.
- **What to do instead:** Use a subtle flat 2px `#2563EB` progress indicator if needed.
- **Legitimate exception:** None.

### 233. Glowing Ring Around Active Agent Avatar
- **What it looks like:** Animated rainbow Instagram-Story ring around `agent_001`.
- **Why it harms the design:** Social-media trope unrelated to enterprise agent security.
- **What to do instead:** Show explicit text status (`active` / `suspended`) in a clean table column.
- **Legitimate exception:** None.

### 234. Neon Hover Highlights on Sidebar Links
- **What it looks like:** Sidebar links lighting up with bright glowing cyan text on hover.
- **Why it harms the design:** Unreadable on light surfaces and breaks visual calm.
- **What to do instead:** Use subtle `#F1F5F9` hover fill and `#DBEAFE`/`#2563EB` active state.
- **Legitimate exception:** None.

### 235. Glowing Border Around Code/JSON Blocks
- **What it looks like:** Blue/purple neon frame around `arguments` JSON.
- **Why it harms the design:** Distracts from reading keys and values in the payload.
- **What to do instead:** Use `#F8FAFC` inset surface with `1px solid #E2E8F0`.
- **Legitimate exception:** None.

### 236. Fluorescent Pink/Purple Accent Chips for Tool Categories
- **What it looks like:** Hot-pink `payment`, electric-purple `database`, neon-cyan `email` tags.
- **Why it harms the design:** Competes visually with actual security decision colours (`#16A34A`, `#DC2626`, `#D97706`).
- **What to do instead:** Keep tool domain labels neutral (`#F1F5F9` fill, `#172033` text, `#E2E8F0` border) so security decision colours stand out immediately.
- **Legitimate exception:** None.

### 237. Glowing "AI Magic" Aura Around Trigger Scenario Buttons
- **What it looks like:** Shimmering violet glow on a demo runner button.
- **Why it harms the design:** Pure AI-slop cliché.
- **What to do instead:** Use a clean primary `#2563EB` or neutral outline button with precise label.
- **Legitimate exception:** None.

### 238. Neon Chart Lines With Heavy Gaussian Blur Filters
- **What it looks like:** SVG `<feGaussianBlur>` glow underneath chart polylines.
- **Why it harms the design:** Blurs exact plotted data values.
- **What to do instead:** Use crisp 2px flat strokes (only when real chart data exists).
- **Legitimate exception:** None.

### 239. Glowing Modal Backdrop Edges
- **What it looks like:** Neon blue vignette framing the edges of an open approval dialog.
- **Why it harms the design:** Looks like a video-game HUD.
- **What to do instead:** Use a neutral dim scrim (`rgba(23,32,51,0.4)`) and crisp `#FFFFFF` dialog.
- **Legitimate exception:** None.

### 240. Forced Dark-Neon "Hacker Mode" Overriding Approved Light Theme
- **What it looks like:** Ignoring `#F5F7FA` and building a pitch-black neon-green terminal theme because "it's cybersecurity."
- **Why it harms the design:** Directly violates [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md) and often washes out on bright hackathon venue projectors.
- **What to do instead:** Commit strictly to LATCH's approved light-theme-first enterprise palette.
- **Legitimate exception:** An optional user-toggled dark mode added only *after* the light theme is perfected and approved.

---

## Category 13: Repetitive Grid Layouts (241–260)

### 241. Endless 4-Column Equal-Box Bento Grids for Every Page
- **What it looks like:** Overview, Approvals, Audit Log, and Agents all forced into identical 4-box grids.
- **Why it harms the design:** Ignores the natural structure of each workflow (audit logs are linear tables; approvals are actionable queues).
- **What to do instead:** Match layout to task: compact KPI strip → priority Approvals queue → full-width filterable Audit table.
- **Legitimate exception:** Top-level summary strip of 4 homogeneous counters.

### 242. Cramping 6 Columns Across a 1280px Laptop Screen
- **What it looks like:** Six tiny narrow KPI cards side-by-side causing numbers and labels to wrap onto 3 lines.
- **Why it harms the design:** Destroys scannability and looks claustrophobic.
- **What to do instead:** Limit KPI strips to 4 well-proportioned columns (`repeat(4, minmax(0, 1fr))`), wrapping to 2×2 on smaller viewports.
- **Legitimate exception:** Ultra-compact single-word status matrix on wide monitors.

### 243. Two-Column 50/50 Split Forcing a Wide Table Into Half the Screen
- **What it looks like:** Placing the Audit Events table in the left 50% column and Agents in the right 50% column.
- **Why it harms the design:** Truncates timestamps, reasons, and action names into unreadable slivers.
- **What to do instead:** Give the Audit Events table full container width; place smaller secondary modules above or in dedicated tabs.
- **Legitimate exception:** 70/30 master-detail split when inspecting a single selected row's details.

### 244. Bento Grid With Arbitrary Span-2 / Span-3 Puzzle Gaps
- **What it looks like:** Randomly spanning cards across 2 rows just to look like an Apple keynote slide, leaving awkward whitespace holes.
- **Why it harms the design:** Confuses reading order and breaks responsive reflow.
- **What to do instead:** Use clean, predictable horizontal bands ordered by operational priority.
- **Legitimate exception:** Deliberate asymmetric overview where every span reflects real content volume.

### 245. Repeating the Exact Same 3-Card Row Twice on One Page
- **What it looks like:** Row 1 has 3 stat cards, Row 2 has 3 more stat cards, Row 3 has 3 more stat cards.
- **Why it harms the design:** Visual monotony with zero hierarchy—nothing looks more important than anything else.
- **What to do instead:** Show one concise 4-metric summary strip, then transition directly into rich tables and actionable lists.
- **Legitimate exception:** None.

### 246. Orphan Single Card Stretching Full-Width at the Bottom of a 3-Column Grid
- **What it looks like:** 4 items in a 3-column grid leaving item #4 awkwardly stretched or stranded alone on row 2.
- **Why it harms the design:** Looks accidental and unbalanced.
- **What to do instead:** Match column count to item count (e.g., 2×2 or 4×1 for 4 items).
- **Legitimate exception:** Dynamic user-created collections (e.g., variable number of agents) rendered in a clean auto-fill grid or table.

### 247. Centering an Entire Dashboard Narrowly at `max-width: 720px`
- **What it looks like:** A security console with wide data tables squeezed into a blog-post column.
- **Why it harms the design:** Wastes half the monitor and crushes multi-column tables.
- **What to do instead:** Use a comfortable enterprise container width (`max-width: 1280px` to `1440px`).
- **Legitimate exception:** Single-column prose documentation or initial placeholder shell.

### 248. Stretching Forms and Tables Edge-to-Edge on 2560px Ultrawide Monitors
- **What it looks like:** `request_id` on the far left and `Approve` button 2,200px away on the far right.
- **Why it harms the design:** Forces eye/mouse travel across the entire screen and breaks row-to-action visual pairing.
- **What to do instead:** Cap main workspace container at `1360–1440px` centered, or keep row actions reasonably grouped.
- **Legitimate exception:** Full-screen log tailing terminals or spreadsheets.

### 249. Nested Grids With Mismatched Gutter Sizes
- **What it looks like:** Outer grid with `24px` gap, inner grid with `11px` gap, adjacent panel with `18px` gap.
- **Why it harms the design:** Subtle alignment drift makes the layout feel cobbled together.
- **What to do instead:** Standardize grid gutters on the 8px scale (`16px` standard, `24px` section separation).
- **Legitimate exception:** Compact `8px` gaps inside dense button groups or tag clusters.

### 250. Grid Cells Without `minmax(0, 1fr)` Blowing Out Horizontal Width
- **What it looks like:** A long monospace JSON string inside a `1fr` CSS grid column pushing the entire page into horizontal scroll.
- **Why it harms the design:** Breaks layout cleanly on every screen size.
- **What to do instead:** Always use `minmax(0, 1fr)` and `min-width: 0` on grid/flex children containing text or code.
- **Legitimate exception:** None.

### 251. Identical Equal-Weight Grid Giving "Agents" Same Space as "Audit Events"
- **What it looks like:** 2 agents occupying 50% of the screen while 50 audit events are squeezed into a tiny scroll box.
- **Why it harms the design:** Misallocates space relative to data volume and operational importance.
- **What to do instead:** Allocate primary viewport area to high-volume, high-priority workflows (Approvals & Audit Events).
- **Legitimate exception:** Dedicated Agents tab.

### 252. Stacked Full-Width Banners Before Reaching Any Useful Data
- **What it looks like:** Page header + welcome banner + architecture summary card + status notice pushing actual data below 700px.
- **Why it harms the design:** Operators must scroll past static chrome every time they open the console.
- **What to do instead:** Put live operational KPIs and pending approvals above the fold immediately.
- **Legitimate exception:** Critical system-down error banner when the backend is unreachable.

### 253. Rigid Fixed-Pixel Grid Columns (`grid-template-columns: 300px 300px 300px`)
- **What it looks like:** Hardcoded pixel tracks that overflow on 1024px projectors and leave huge gaps on 1440px monitors.
- **Why it harms the design:** Fails responsive adaptation during live judging on varied displays.
- **What to do instead:** Use fluid `fr` units with responsive breakpoints (`@media`).
- **Legitimate exception:** Fixed-width navigation sidebar (`220px`) paired with fluid `minmax(0, 1fr)` main area.

### 254. Placing Unrelated Controls in a Grid Just to Fill Empty Slots
- **What it looks like:** Adding a fake "System Clock" or "Quick Links" box so a 2×2 grid doesn't have an empty 4th cell.
- **Why it harms the design:** Invents clutter solely to satisfy an arbitrary grid shape.
- **What to do instead:** Adjust the grid to match real content (3 real widgets = 3 columns, not 4 with filler).
- **Legitimate exception:** None.

### 255. Vertical Centering of Unequal-Height Grid Panels
- **What it looks like:** `align-items: center` making adjacent cards float at staggered vertical offsets.
- **Why it harms the design:** Destroys top-edge horizontal alignment across the row.
- **What to do instead:** Align grid panels to `start` or `stretch` consistently so top edges form a crisp horizontal line.
- **Legitimate exception:** Inline single-row toolbar controls (`align-items: center`).

### 256. Over-Segmented Sub-Grids Inside Detail Drawers
- **What it looks like:** Squeezing `request_id`, `task_id`, `agent_id`, and `employee_id` into a cramped 4-column grid inside a 420px drawer.
- **Why it harms the design:** Every ID wraps mid-string into unreadable fragments.
- **What to do instead:** Use a clean 2-column key-value definition list (or stacked rows) inside side drawers.
- **Legitimate exception:** Wide full-page detail views.

### 257. Hidden Horizontal Overflow Cutting Off Right-Side Grid Items
- **What it looks like:** `overflow-x: hidden` silently chopping off the `Reject` button on narrower viewports.
- **Why it harms the design:** Makes critical controls unreachable.
- **What to do instead:** Reflow grids gracefully via media queries and allow horizontal scroll specifically on wide data tables (`overflow-x: auto`).
- **Legitimate exception:** None.

### 258. Repetitive "Left Icon / Right Number" Layout Used for Non-Numeric Text
- **What it looks like:** Putting long blocked reason sentences inside narrow KPI tile grids.
- **Why it harms the design:** Text wraps into 6 cramped lines inside a small box.
- **What to do instead:** Render recent blocked reasons as a clean full-width list with breathing room.
- **Legitimate exception:** None.

### 259. Dual Stacked Top Navigation Bars + Left Sidebar Simultaneously
- **What it looks like:** 3 separate navigation chrome bars framing a tiny central content window.
- **Why it harms the design:** Consumes 35% of screen area with navigation for a 4-view app.
- **What to do instead:** Pick **one** clean navigation pattern (either a crisp 56px top bar OR a compact 216px left sidebar).
- **Legitimate exception:** Complex multi-tenant cloud consoles with org switcher + product nav + local sub-tabs.

### 260. Inconsistent Left/Right Page Margins Across Views
- **What it looks like:** Overview uses `24px` padding, Approvals uses `48px`, Audit Log uses `12px`.
- **Why it harms the design:** Page jumps horizontally when switching views.
- **What to do instead:** Wrap all views in a single shared `AppShell` layout component with consistent padding.
- **Legitimate exception:** Full-bleed canvas editors.

---

## Category 14: Typography Mistakes (261–280)

### 261. Proportional Sans-Serif Used for IDs, Timestamps, and JSON
- **What it looks like:** `evt_001`, `2026-12-04T11:01:12Z`, and `{"amount": 2500}` rendered in variable-width sans-serif.
- **Why it harms the design:** Columns of timestamps and IDs jitter horizontally and don't align vertically.
- **What to do instead:** Use monospace (`JetBrains Mono` / `ui-monospace`) for IDs, tool/action pairs, JSON payloads, and timestamps, plus `font-variant-numeric: tabular-nums` for KPI counters.
- **Legitimate exception:** Natural-language prose (`reason`, `objective`, `comment`).

### 262. Non-Tabular Numerals Jumping During Live Counter Updates
- **What it looks like:** KPI numbers shifting left/right whenever digits change from `1` to `8`.
- **Why it harms the design:** Visually jittery and unpolished in live telemetry.
- **What to do instead:** Apply `font-variant-numeric: tabular-nums` to all counters, tables, and amounts.
- **Legitimate exception:** None.

### 263. Low-Contrast Light Grey Text (`#94A3B8` / `#CBD5E1`) for Important Metadata
- **What it looks like:** Faint silver timestamps and policy reasons that disappear on conference projectors.
- **Why it harms the design:** Fails WCAG AA 4.5:1 contrast and hides crucial forensic details.
- **What to do instead:** Use `#172033` for primary text and `#64748B` (contrast ≥ 4.6:1 on `#FFFFFF`) for secondary metadata; never lighter for readable copy.
- **Legitimate exception:** Disabled button labels or decorative placeholders (still maintain reasonable legibility).

### 264. Using ALL CAPS for Long Policy Reason Sentences
- **What it looks like:** `ACCESS TO CONFIDENTIAL FILE API_KEYS.ENV IS OUTSIDE THE AUTHORISED TASK SCOPE` in 14px uppercase.
- **Why it harms the design:** Dramatically slows reading speed and feels like shouting.
- **What to do instead:** Reserve uppercase strictly for short micro-labels (`11–12px`, `letter-spacing: 0.04em`) like table headers and enum badges (`ALLOW`, `BLOCK`).
- **Legitimate exception:** Exact enum constants (`REQUIRE_APPROVAL`).

### 265. Thin `font-weight: 200` / `300` Headings and KPI Numbers
- **What it looks like:** Ultra-light hairline digits trying to look "minimalist."
- **Why it harms the design:** Washes out on non-Retina screens and weakens visual hierarchy.
- **What to do instead:** Use `600` (semibold) for headings and KPI numbers, `500` for labels/buttons, `400` for body copy.
- **Legitimate exception:** Editorial magazine display typography at 60px+.

### 266. Too Many Font Sizes (12 Distinct Sizes on One Screen)
- **What it looks like:** `10px`, `11px`, `12px`, `13px`, `14px`, `15px`, `16px`, `18px`, `20px`, `22px`, `28px`, `36px` all mixed together.
- **Why it harms the design:** Destroys typographic rhythm and hierarchy.
- **What to do instead:** Lock to a tight 5–6 step scale: `12px` (meta/headers), `13px` (table/code), `14px` (body/buttons), `16px` (section titles), `20–24px` (page title), `28px` (KPI numerals).
- **Legitimate exception:** None.

### 267. Tiny Sub-11px Text Inside Tables and Badges
- **What it looks like:** `9px` or `10px` timestamps and enum labels to cram more columns in.
- **Why it harms the design:** Unreadable from 3 feet away during live hackathon judging.
- **What to do instead:** Keep readable operational text at `12px` minimum (`13–14px` for primary table data).
- **Legitimate exception:** None.

### 268. Tight `line-height: 1.0` on Multi-Line Policy Reasons
- **What it looks like:** Wrapped explanation sentences colliding vertically between lines.
- **Why it harms the design:** Cramped and fatiguing to read.
- **What to do instead:** Use `line-height: 1.45–1.5` for body/reason prose and `1.2` only for single-line headings/KPIs.
- **Legitimate exception:** None.

### 269. Center-Aligning Multi-Line Paragraphs and Table Cells
- **What it looks like:** Centering policy reasons, objectives, and tool names inside table columns.
- **Why it harms the design:** Destroys the crisp left scanline that makes tables fast to read.
- **What to do instead:** Left-align text columns; right-align numeric/amount columns.
- **Legitimate exception:** Short empty-state messages centered inside an empty panel.

### 270. Uncontrolled Long Strings Overflowing Containers Without Word Wrap
- **What it looks like:** A long email address or filename punching out of a drawer or card boundary.
- **Why it harms the design:** Breaks layout cleanly on edge-case payloads.
- **What to do instead:** Apply `overflow-wrap: anywhere` or `word-break: break-word` on untrusted strings and JSON values.
- **Legitimate exception:** Intentionally scrollable `<pre>` code blocks (`overflow-x: auto`).

### 271. Loading 5 External Google Fonts Causing FOIT/Blank Text Offline
- **What it looks like:** Importing Inter, Plus Jakarta Sans, Space Grotesk, Fira Code, and Roboto simultaneously over CDN.
- **Why it harms the design:** Slows render, risks blank text on shaky hackathon Wi-Fi, and creates typographic inconsistency.
- **What to do instead:** Use at most 2 families (1 UI sans + 1 monospace) with rock-solid system font fallbacks (`system-ui`, `ui-monospace`).
- **Legitimate exception:** Self-hosted WOFF2 subset bundled locally in `frontend/`.

### 272. Negative Letter-Spacing Applied to Small 12–13px Body Text
- **What it looks like:** `letter-spacing: -0.04em` on table copy making letters touch.
- **Why it harms the design:** Degrades legibility dramatically.
- **What to do instead:** Reserve slight negative tracking (`-0.02em`) strictly for `20px+` headings; keep body at `0` and uppercase micro-labels at `+0.04em`.
- **Legitimate exception:** None.

### 273. Bold Weight (`700`) Applied to Every Cell in a Table Row
- **What it looks like:** Making timestamp, ID, employee, tool, action, and reason all bold.
- **Why it harms the design:** When everything is emphasized, nothing is emphasized.
- **What to do instead:** Use `400` for routine fields, `500–600` selectively for primary identifiers (`tool.action` or `decision`).
- **Legitimate exception:** Unread notification rows in an email client.

### 274. Overly Long Line Lengths (>100ch) for Policy Explanations
- **What it looks like:** A single sentence stretching 1,300px wide across a monitor.
- **Why it harms the design:** Hard for the eye to track back to the start of the next line.
- **What to do instead:** Cap prose width at `65–75ch` inside drawers and alert panels.
- **Legitimate exception:** Wide multi-column data tables.

### 275. Mixing Smart Quotes, Raw Snake_Case Enums, and Inconsistent Casing in UI Labels
- **What it looks like:** Column headers reading `request_id`, `Employee ID`, `TOOL`, and `audit event`.
- **Why it harms the design:** Looks rushed and unpolished.
- **What to do instead:** Use consistent Title Case for column headers (`Request ID`, `Employee`, `Tool`, `Action`, `Decision`) while preserving exact contract keys inside monospace code/JSON views.
- **Legitimate exception:** Raw API inspector panel showing exact JSON field names.

### 276. Decorative Script or Display Fonts in a Security Console
- **What it looks like:** Serif or futuristic sci-fi techno fonts for "LATCH" or section titles.
- **Why it harms the design:** Undermines crisp technical enterprise trust.
- **What to do instead:** Stick to clean neo-grotesque/humanist sans + technical monospace.
- **Legitimate exception:** None in LATCH.

### 277. Missing Hierarchy Between Section Title and Subsection Labels
- **What it looks like:** Page title, panel title, and form label all rendered in `14px semibold #172033`.
- **Why it harms the design:** Users cannot tell where one section ends and another starts.
- **What to do instead:** Differentiate clearly by size, weight, and colour (`20px #172033` page → `15px #172033` section → `12px #64748B` label).
- **Legitimate exception:** None.

### 278. Raw ISO-8601 Timestamps With Nanoseconds Crammed Into Narrow Cells
- **What it looks like:** `2026-12-04T11:01:12.482910+00:00` wrapping across 3 lines in a narrow column.
- **Why it harms the design:** Clutters the table while hiding the readable time.
- **What to do instead:** Format cleanly (e.g., `2026-12-04 11:01:12 UTC`) in monospace and show full exact ISO string in the detail drawer/tooltip.
- **Legitimate exception:** Raw JSON view.

### 279. Justified Text (`text-align: justify`) Creating Awkward Rivers of Whitespace
- **What it looks like:** Stretched spaces between words inside narrow policy reason cards.
- **Why it harms the design:** Ugly visual rivers that hurt readability.
- **What to do instead:** Always use `text-align: left` for UI copy.
- **Legitimate exception:** Print-formatted academic PDFs.

### 280. Underlining Non-Link Text for Emphasis
- **What it looks like:** Underlining section headings or blocked reasons that aren't clickable.
- **Why it harms the design:** Violates universal web link affordance.
- **What to do instead:** Use `font-weight: 600` or subtle background highlights for emphasis; reserve underlines strictly for links.
- **Legitimate exception:** None.

---

## Category 15: Spacing and Alignment Mistakes (281–300)

### 281. Random Spacing Values (`7px`, `13px`, `19px`, `27px`, `35px`)
- **What it looks like:** Arbitrary pixel margins guessed component by component.
- **Why it harms the design:** Creates subtle visual disharmony across the entire console.
- **What to do instead:** Stick strictly to a 4px/8px spacing scale (`4`, `8`, `12`, `16`, `20`, `24`, `32px`).
- **Legitimate exception:** 1px hairline borders or 2px focus ring offsets.

### 282. Equal Spacing Inside Groups and Between Separate Sections
- **What it looks like:** `16px` between a label and its input, `16px` between two inputs, and `16px` between two completely different sections.
- **Why it harms the design:** Violates Gestalt proximity — users cannot see what belongs together.
- **What to do instead:** Tight spacing inside a group (`4–6px` label-to-input), medium between sibling fields (`16px`), generous between distinct sections (`24–32px`).
- **Legitimate exception:** None.

### 283. Cramped Zero-Padding Table Cells (`padding: 4px`)
- **What it looks like:** Text touching vertical edges and neighbouring columns with barely any breathing room.
- **Why it harms the design:** Feels like an unstyled HTML 1.0 spreadsheet and causes misreads.
- **What to do instead:** Use comfortable cell padding (`10–12px` vertical, `14–16px` horizontal).
- **Legitimate exception:** Optional user-selected "Compact Density" toggle (still ≥6px vertical, ≥10px horizontal).

### 284. Bloated Excessive Padding (`48px`) Inside Small Cards
- **What it looks like:** Tiny 1-line KPI numbers swimming inside huge empty white rectangles.
- **Why it harms the design:** Wastes screen real estate and pushes real tables off screen.
- **What to do instead:** Use `16–20px` internal padding for cards and `20–24px` for major workspace panels.
- **Legitimate exception:** Focused standalone auth/login dialogs.

### 285. Misaligned Toolbar Controls of Different Heights
- **What it looks like:** A `32px` search input next to a `38px` dropdown next to a `42px` Refresh button.
- **Why it harms the design:** Jagged horizontal rhythm immediately signals sloppy CSS.
- **What to do instead:** Standardize all inline toolbar controls to the exact same height (e.g., `36px`).
- **Legitimate exception:** None.

### 286. Header Logo and Page Content Starting at Different Left X-Coordinates
- **What it looks like:** Top bar content padded at `16px` while main content below starts at `28px`.
- **Why it harms the design:** Breaks the primary vertical alignment axis of the page.
- **What to do instead:** Share one consistent container max-width and horizontal padding token across header and main workspace.
- **Legitimate exception:** Sidebar + main content split where the sidebar border defines its own clean vertical axis.

### 287. Right-Edge Jaggedness on Action Buttons
- **What it looks like:** `Approve` / `Reject` buttons floating mid-cell instead of aligned cleanly to the right column edge.
- **Why it harms the design:** Looks untidy across consecutive rows.
- **What to do instead:** Right-align action button groups cleanly inside the last column with consistent `8px` gap.
- **Legitimate exception:** Single-column stacked approval review drawers where buttons align left with form inputs.

### 288. Missing Vertical Gap When Flex Toolbars Wrap on Smaller Screens
- **What it looks like:** Wrapped filter buttons touching top-to-bottom (`margin-right` only, no `gap`).
- **Why it harms the design:** Controls collide when the viewport narrows.
- **What to do instead:** Always use CSS `gap` (`row-gap` and `column-gap`) on flex and grid containers.
- **Legitimate exception:** None.

### 289. Uneven Left/Right Padding Inside Buttons
- **What it looks like:** Icon + text button where the icon hugs the left border while huge empty space sits on the right.
- **Why it harms the design:** Looks visually lopsided.
- **What to do instead:** Use balanced horizontal padding (`12–14px`) with consistent `6–8px` icon-to-label gap.
- **Legitimate exception:** Slight optical adjustment (`10px` left / `14px` right) when a leading icon makes symmetric padding look off-balance.

### 290. Label Sitting Closer to the Previous Input Than Its Own Input
- **What it looks like:** `margin-bottom: 12px` below a label and `margin-bottom: 8px` below the previous field.
- **Why it harms the design:** Causes users to type into the wrong field.
- **What to do instead:** Place label `4–6px` above its own input, and `16px` below the previous field group.
- **Legitimate exception:** None.

### 291. Modal Footer Buttons Spread Opposite Corners Awkwardly Without Reason
- **What it looks like:** `Cancel` stranded on the far left and `Approve` on the far right of a wide 700px modal.
- **Why it harms the design:** Increases mouse travel for confirmation flows.
- **What to do instead:** Group primary and secondary modal actions neatly on the right (`gap: 8px`), placing destructive/secondary actions cleanly beside primary.
- **Legitimate exception:** Wizard steppers with `Back` on left and `Next` on right.

### 292. Baseline Drift Between KPI Number and Unit/Sublabel
- **What it looks like:** `2,500` and `USD` misaligned vertically inside a payment approval detail.
- **Why it harms the design:** Looks uncoordinated.
- **What to do instead:** Use `align-items: baseline` when pairing large numerals with inline units.
- **Legitimate exception:** Stacked label above numeral.

### 293. Table Column Headers Aligned Differently From Their Cell Data
- **What it looks like:** Centered `Amount` header over right-aligned `$2,500.00` values, or centered `Tool` over left-aligned `email`.
- **Why it harms the design:** Visually disconnects headers from columns.
- **What to do instead:** Always match header alignment to data alignment (left for text, right for numbers/amounts).
- **Legitimate exception:** None.

### 294. Zero Bottom Margin at End of Scrollable Page
- **What it looks like:** The last audit table row glued flush against the bottom browser frame.
- **Why it harms the design:** Feels clipped and makes users wonder if more rows are hidden.
- **What to do instead:** Add generous `32–48px` bottom padding to the main scrollable container.
- **Legitimate exception:** Full-height split-pane IDE layouts.

### 295. Badges Touching Adjacent Text With Zero Margin
- **What it looks like:** `emailALLOW` running together because no `gap` was set.
- **Why it harms the design:** Unreadable collision.
- **What to do instead:** Always separate sibling inline elements with explicit `gap: 8px`.
- **Legitimate exception:** None.

### 296. Inconsistent Icon Box Widths in Vertical Sidebar Menus
- **What it looks like:** Different icon widths shifting sidebar text labels left/right by 2–4px on each row.
- **Why it harms the design:** Text labels fail to form a crisp vertical column.
- **What to do instead:** Give every sidebar icon a fixed `20px × 20px` container.
- **Legitimate exception:** None.

### 297. Over-Indented Nested Key-Value Lists
- **What it looks like:** 48px left indentation on every nested property in a 360px drawer.
- **Why it harms the design:** Pushes nested values off the right edge.
- **What to do instead:** Use compact `12–16px` indentation per nesting level.
- **Legitimate exception:** None.

### 298. Unbalanced Padding Inside Alert Banners
- **What it looks like:** Thick 24px top padding and 8px bottom padding because of an unreset `<p>` default margin.
- **Why it harms the design:** Looks broken and lopsided.
- **What to do instead:** Reset default `<p>`/`<h3>` margins inside UI components and control spacing via parent flex/padding.
- **Legitimate exception:** None.

### 299. Scrollbar Appearance Shifting Centered Page Content by 15px
- **What it looks like:** Switching from a short tab (Agents) to a long tab (Audit Log) causes the whole header to jump left when the Windows scrollbar appears.
- **Why it harms the design:** Jarring layout shift on every navigation click.
- **What to do instead:** Apply `scrollbar-gutter: stable` on the root scroll container.
- **Legitimate exception:** None.

### 300. Mixing `align-items: center` With Multi-Line Table Rows
- **What it looks like:** Vertically centering a 1-line `ALLOW` badge against a 4-line reason column while IDs sit awkwardly in the middle.
- **Why it harms the design:** Makes scanning the start of multi-line rows harder.
- **What to do instead:** Use `vertical-align: top` on multi-line table cells (or keep rows cleanly single-line with click-to-expand details).
- **Legitimate exception:** Strictly single-line uniform-height table rows.

---

## Category 16: Generic Dashboard Layouts (301–320)

### 301. Cookie-Cutter "4 Stat Cards + 2 Fake Charts + 1 Tiny Table" Template
- **What it looks like:** Blindly copying an e-commerce revenue admin template and relabelling "Orders" to "Audit Events."
- **Why it harms the design:** Buries LATCH's actual differentiators (pending approvals, task-scope decisions, exact blocked reasons) under boilerplate widgets.
- **What to do instead:** Design around LATCH's real workflow: live summary strip → Pending Approvals queue → filterable Audit Event timeline with payload inspection.
- **Legitimate exception:** None.

### 302. Greeting Banner "Good Afternoon, Admin! 👋 Here's What's Happening"
- **What it looks like:** Chatty consumer greeting occupying 100px at the top of a security console.
- **Why it harms the design:** Wastes vertical space and softens the precise technical tone.
- **What to do instead:** Show a crisp operational header: `Security Overview` + live backend health status + refresh button.
- **Legitimate exception:** Consumer wellness or personal finance apps.

### 303. Putting "Pending Approvals" at the Very Bottom Below 3 Scroll Screens
- **What it looks like:** Hiding actionable human approvals beneath decorative charts and static agent lists.
- **Why it harms the design:** Reviewers miss time-sensitive blocked/pending payment decisions.
- **What to do instead:** Surface Pending Approvals prominently near the top (or as a primary badge-counted tab).
- **Legitimate exception:** When zero approvals are pending, collapse to a quiet compact row.

### 304. Splitting a Simple 4-View Console Across 12 Nested Sub-Menus
- **What it looks like:** `Security > Gateway > Policies > Logs > Events > View All` accordion menus.
- **Why it harms the design:** Forces deep clicking during a 3-minute hackathon demo.
- **What to do instead:** Keep navigation flat and immediate: `Overview`, `Approvals`, `Audit Log`, `Agents`.
- **Legitimate exception:** Large enterprise platforms with 40+ distinct administrative modules.

### 305. Duplicating the Same Audit Table on Two Different Tabs With Different Columns
- **What it looks like:** Showing slightly inconsistent event tables on Overview and Audit Log with conflicting column names.
- **Why it harms the design:** Confuses users and creates maintenance drift.
- **What to do instead:** Reuse one shared `AuditEventsTable` component with a clean `limit` prop for the overview preview.
- **Legitimate exception:** Intentionally distinct summary vs. forensic export views with clear labels.

### 306. "Recent Activity" Feed Showing Generic Uninformative Strings
- **What it looks like:** "Agent 1 did an action 2m ago" without showing `tool`, `action`, `decision`, or `reason`.
- **Why it harms the design:** Forces the operator to click every item just to know if something was blocked.
- **What to do instead:** Always surface `decision`, `tool.action`, `employee_id`, `executed`, and `reason` directly in the row.
- **Legitimate exception:** None.

### 307. Putting a Giant Non-Functional Calendar Widget on a Security Dashboard
- **What it looks like:** A full monthly wall calendar taking up 30% of the Overview page.
- **Why it harms the design:** Classic admin-template bloat with zero relevance to real-time tool mediation.
- **What to do instead:** Omit calendars completely; use simple timestamp sorting and filters.
- **Legitimate exception:** Scheduling/booking software.

### 308. Putting a Fake "Team Chat" or "Messages" Inbox Widget in the Console
- **What it looks like:** Mock Slack messages from "Sarah" and "Mike" in the bottom-right panel.
- **Why it harms the design:** Pure template filler that distracts from real LATCH security events.
- **What to do instead:** Never include unrelated collaboration widgets.
- **Legitimate exception:** None.

### 309. Hiding the Original `task_context.objective` From Event Inspection
- **What it looks like:** Showing `tool: files, action: read_file, decision: BLOCK` without showing *what the employee originally asked*.
- **Why it harms the design:** Hides the entire reason LATCH's task-scope validation is impressive.
- **What to do instead:** Display `task_context.objective` prominently alongside the proposed `tool.action` and `reason` in every inspection view.
- **Legitimate exception:** Compact table row where full objective opens immediately on click.

### 310. No Visual Connection Between `REQUIRE_APPROVAL` Event and Its Approval Decision
- **What it looks like:** Treating pending approvals and audit logs as totally unrelated silos.
- **Why it harms the design:** Judges cannot trace `req_003` → `apr_001` → `evt_003` → `evt_004`.
- **What to do instead:** Cross-link `request_id` and `approval_id` cleanly so operators can trace the full lifecycle.
- **Legitimate exception:** None.

### 311. Fixed Full-Viewport Height (`height: 100vh; overflow: hidden`) With Nested Micro-Scrollbars
- **What it looks like:** Three tiny 200px boxes each with their own clunky vertical scrollbar inside a locked screen.
- **Why it harms the design:** Scroll trapping frustrates mouse-wheel users on laptops.
- **What to do instead:** Let the main workspace scroll naturally as one clean document, reserving internal scroll strictly for wide tables or open side drawers.
- **Legitimate exception:** IDE / multi-pane log tailing workspaces designed specifically for split scrolling.

### 312. Putting "Settings" First or Equally Prominent to Security Operations
- **What it looks like:** Giving an empty Settings page a prominent hero button in the navbar.
- **Why it harms the design:** Wastes demo focus on non-core chrome.
- **What to do instead:** Keep focus squarely on live Gateway Decisions, Approvals, Audit Events, and Agents.
- **Legitimate exception:** Production deployment where configuration is a primary onboarding step.

### 313. Requiring Page Reloads to See New Gateway Events or Approval Updates
- **What it looks like:** Clicking `Approve` sends a POST but the pending badge stays `1` until the user hits F5.
- **Why it harms the design:** Looks broken during live demos.
- **What to do instead:** Re-fetch summary, approvals, and audit events immediately after any mutation, plus provide a clear manual Refresh control (and optional clean polling).
- **Legitimate exception:** None.

### 314. Hiding Backend Connection Status Until an Error Crashes the Page
- **What it looks like:** Blank white screen or uncaught console error when FastAPI isn't running.
- **Why it harms the design:** Panic-inducing during live setup.
- **What to do instead:** Poll/check `GET /health` cleanly and display a clear, actionable status indicator in the header.
- **Legitimate exception:** None.

### 315. Cramming Agent Prompt Input, Tool Sandboxes, Approvals, and Audit Log Onto One Unscrollable Wall
- **What it looks like:** Dumping 10 stacked panels on one route with no visual grouping or navigation.
- **Why it harms the design:** Overwhelms judges with visual chaos.
- **What to do instead:** Use clean top-level tabs or focused sections with clear visual hierarchy.
- **Legitimate exception:** Single-page overview that stays concise (summary + top pending approvals + latest events).

### 316. Displaying Raw Unformatted JSON Strings in Narrow Dashboard Cards
- **What it looks like:** `{"recipient":"Acme Vendor","amount":2500,"currency":"USD"}` jammed onto one wrapping line in a tiny tile.
- **Why it harms the design:** Hard for human reviewers to verify payment amounts and recipients safely.
- **What to do instead:** Render key arguments as clean formatted key-value pairs (plus pretty-printed JSON toggle/panel).
- **Legitimate exception:** Compact inline tooltip preview.

### 317. Missing Distinction Between `executed: true` and `executed: false`
- **What it looks like:** Showing `ALLOW` without showing whether the tool actually executed successfully.
- **Why it harms the design:** Violates LATCH's core principle that `ALLOW` ≠ verified execution success.
- **What to do instead:** Display an explicit `Executed` column/field (`Yes` / `No`) alongside `Decision`.
- **Legitimate exception:** None.

### 318. Giant Empty "Quick Actions" Panel With 2 Tiny Buttons
- **What it looks like:** A full-width 200px card containing only "Refresh" and "Export."
- **Why it harms the design:** Wastes prime screen height.
- **What to do instead:** Place compact action buttons directly in the page/section header toolbar.
- **Legitimate exception:** None.

### 319. Showing Developer Debug IDs (`UUIDv4` 36-char strings) Before Human-Readable Context
- **What it looks like:** Making `8f4e2a1b-9c3d-4e5f-a6b7-1c2d3e4f5a6b` the largest boldest text on an approval row.
- **Why it harms the design:** Forces reviewers to hunt for the actual action (`payment.initiate_payment · $2,500 USD`).
- **What to do instead:** Lead with what is being requested (`tool.action` + key summary) and place `approval_id` / `request_id` cleanly in monospace metadata.
- **Legitimate exception:** Forensic ID lookup tables where ID is the primary search key.

### 320. Unclear Context Switching Between Employee View and Security Admin View
- **What it looks like:** Mixing employee prompt submission and admin approval buttons together without labelling which role is acting.
- **Why it harms the design:** Blurs the security boundary during judging.
- **What to do instead:** Clearly label the Security Console / Reviewer context (`reviewer_id`) separately from any employee demo trigger panel.
- **Legitimate exception:** None.

---

## Category 17: Fake Metrics and Charts (321–340)

### 321. Hardcoded "99.8% Security Score" Gauge Ring
- **What it looks like:** A giant green radial donut chart displaying `99.8%` with no mathematical formula or backend field.
- **Why it harms the design:** Fabricated vanity metric that violates [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).
- **What to do instead:** Display exact verifiable counts from `GET /api/v1/dashboard/summary`.
- **Legitimate exception:** None — never invent scores.

### 322. Fake "+14.2% vs Last Week" Delta Arrows on Localhost Hackathon Data
- **What it looks like:** Green upward trend arrows next to `Blocked: 5` when the SQLite database was created 10 minutes ago.
- **Why it harms the design:** Obviously fake and undermines trust in every other number on the page.
- **What to do instead:** Show only current real totals (`5 blocked`, `2 pending`, `6 allowed`).
- **Legitimate exception:** Real computed period-over-period deltas backed by historical time-series data.

### 323. Smooth Sine-Wave Area Chart Fabricated From `Math.random()`
- **What it looks like:** A pretty 30-day "Threat Activity" curve generated on the client from random numbers.
- **Why it harms the design:** Direct hallucination of live telemetry; immediately caught if a judge inspects Network tab.
- **What to do instead:** Never generate random chart arrays; omit charts unless computed directly from real `audit_events` timestamps.
- **Legitimate exception:** None.

### 324. Pie Chart Displaying 1 Single Event as "100% Allowed"
- **What it looks like:** A massive 300px solid green circle taking up half the screen after running Scenario 1.
- **Why it harms the design:** Wasteful visual space for a trivial ratio.
- **What to do instead:** Use a compact summary strip (`Total: 1 · Allowed: 1 · Blocked: 0 · Pending: 0`).
- **Legitimate exception:** None.

### 325. Multi-Axis Dual-Y-Axis Chart Comparing Unrelated Units
- **What it looks like:** Overlaying "Latency (ms)" and "Blocked Count" on two conflicting Y-axes.
- **Why it harms the design:** Visually misleading and impossible to read accurately.
- **What to do instead:** Keep each metric distinct and clearly labelled with its true unit.
- **Legitimate exception:** Expert financial/observability tools with explicit colour-coded axes.

### 326. Radar / Spider Chart for "AI Risk Posture"
- **What it looks like:** A 6-sided polygon plotting fake scores for "Prompt Safety," "DLP," "IAM," "Compliance," "Zero Trust," "Governance."
- **Why it harms the design:** Pure buzzword theatre with zero real measurement behind the vertices.
- **What to do instead:** Show real counts of `ALLOW`, `BLOCK`, and `REQUIRE_APPROVAL` decisions and exact blocked reasons.
- **Legitimate exception:** Real multi-dimensional benchmark comparisons with verified numeric inputs.

### 327. Truncated Y-Axis Exaggerating Tiny Differences
- **What it looks like:** Starting a bar chart Y-axis at `4` so `5` looks 5× taller than `4.2`.
- **Why it harms the design:** Distorts factual proportions.
- **What to do instead:** Always start bar/column chart baselines at `0`.
- **Legitimate exception:** High-precision line charts (e.g., stock prices or temperature) with explicit axis break indicators.

### 328. Hardcoded "Avg Gateway Latency: 2.3ms" Without Measurement
- **What it looks like:** Static string `"2.3ms"` typed into a JSX component.
- **Why it harms the design:** Violates performance-hallucination rules.
- **What to do instead:** Only display latency if the backend actually measures and returns it per request; otherwise omit it.
- **Legitimate exception:** Real measured duration from backend response headers/payload.

### 329. Fake "Money Saved: $142,500" Counter
- **What it looks like:** Multiplying blocked events by an invented dollar figure.
- **Why it harms the design:** Unsubstantiated marketing fluff.
- **What to do instead:** Show exact simulated payment amounts actually held in `PENDING` approvals (e.g., `$2,500 USD pending approval`).
- **Legitimate exception:** None.

### 330. Decorative Animated Counter Roll-Up Taking 3 Seconds on Every Tab Switch
- **What it looks like:** Numbers spinning like a slot machine from `0` to `14` every time you return to Overview.
- **Why it harms the design:** Delays reading actual counts and feels theatrical.
- **What to do instead:** Render exact numbers immediately.
- **Legitimate exception:** None in operational dashboards.

### 331. Chart Legend Missing or Using Cryptic Internal Keys
- **What it looks like:** Legend showing `evt_blk_01` and `req_apr_cnt` instead of `Blocked` and `Require Approval`.
- **Why it harms the design:** Forces users to decode internal variable names.
- **What to do instead:** Use clear human labels matching the domain terms.
- **Legitimate exception:** None.

### 332. Heavy Charting Library (`chart.js` + `recharts` + `d3`) Installed for One Bar
- **What it looks like:** Adding megabytes of charting dependencies just to draw a 3-segment proportional bar.
- **Why it harms the design:** Violates minimal-dependency policy and bloats bundle size.
- **What to do instead:** Use clean semantic CSS flex bars for simple proportional breakdowns.
- **Legitimate exception:** Genuine complex interactive time-series charts when approved.

### 333. Unlabelled Sparklines With No Tooltip or Scale
- **What it looks like:** A tiny squiggly blue line inside a card with no dates, no numbers, and no hover inspection.
- **Why it harms the design:** Pure decoration masquerading as data.
- **What to do instead:** Omit unlabelled sparklines; present crisp exact figures.
- **Legitimate exception:** High-density financial tickers with real time-series data and hover readouts.

### 334. Showing "0.00%" Percentages With Excessive Decimal Precision
- **What it looks like:** `Blocked Rate: 35.7142857%` for 5 out of 14 requests.
- **Why it harms the design:** False precision cluttering the UI.
- **What to do instead:** Show clean integers (`5 / 14` or `36%`) when percentages are genuinely useful.
- **Legitimate exception:** Financial exchange rates or scientific measurements.

### 335. Populating Empty Database Views With "Sample Mode" Fake Rows Without Labelling
- **What it looks like:** Fallback `const events = apiEvents.length ? apiEvents : MOCK_EVENTS` silently showing fake rows when the DB is empty.
- **Why it harms the design:** Directly violates the rule against fake backend data represented as live information.
- **What to do instead:** Show an honest, clean empty state ("No audit events recorded yet") when `events.length === 0`.
- **Legitimate exception:** None — never silently substitute mock data for live API responses.

### 336. Misleading Stacked Bar Chart Mixing Mutually Inclusive Counts
- **What it looks like:** Stacking `Total Requests (14)` + `Allowed (6)` + `Blocked (5)` into a bar totalling `25`.
- **Why it harms the design:** Mathematically wrong.
- **What to do instead:** Only stack mutually exclusive partitions (`Allowed + Blocked + Pending = Total`).
- **Legitimate exception:** None.

### 337. Fake "Threat Level: ELEVATED" Speedometer Dial
- **What it looks like:** A car-dashboard semicircle gauge with a hardcoded needle.
- **Why it harms the design:** Theatrical and meaningless without a real scoring model.
- **What to do instead:** Show concrete counts of recent blocked attempts and pending approvals.
- **Legitimate exception:** Real thresholded system load gauges (CPU/RAM) in infrastructure monitors.

### 338. Heatmap Grid of 365 Empty Squares (GitHub Contribution Clone)
- **What it looks like:** A full-year calendar heatmap with 364 empty grey squares and 1 blue square for hackathon day.
- **Why it harms the design:** Highlights how little historical data exists and wastes huge horizontal space.
- **What to do instead:** Focus on real-time session events and recent chronological history.
- **Legitimate exception:** Long-running production systems with months of daily activity.

### 339. Colour-Blind-Hostile Red/Green Chart Series With Identical Patterns
- **What it looks like:** Overlapping red and green lines with no direct labels or markers.
- **Why it harms the design:** Indistinguishable for deuteranopia/protanopia users.
- **What to do instead:** Pair colour with explicit text labels, distinct positions, or shapes.
- **Legitimate exception:** None.

### 340. Presenting Simulated Tool Totals as Real Production Enterprise Volume
- **What it looks like:** Labelling local sandbox data "Global Enterprise Production Traffic."
- **Why it harms the design:** Violates truthfulness and misleads judges.
- **What to do instead:** Label accurately as `LATCH Gateway · Local Sandbox`.
- **Legitimate exception:** None.

---

## Category 18: Poor Data Tables (341–360)

### 341. No Way to Inspect Full Row Payload (`arguments` & `reason`)
- **What it looks like:** Audit table truncating `reason` to 30 characters with `...` and no click-to-expand or detail drawer.
- **Why it harms the design:** Hides the exact security evidence judges want to verify.
- **What to do instead:** Make every row clickable/expandable to inspect full `reason`, `task_context`, `arguments`, `execution_result`, and `audit_event_id`.
- **Legitimate exception:** None for security audit tables.

### 342. Missing Column Headers or Cryptic Abbreviated Headers (`REQ`, `AGT`, `DEC`, `EX`)
- **What it looks like:** Unreadable 3-letter codes forcing visitors to guess column meanings.
- **Why it harms the design:** High cognitive friction during a fast demo.
- **What to do instead:** Use clear, concise headers: `Time`, `Request ID`, `Employee / Agent`, `Tool & Action`, `Decision`, `Executed`, `Reason`.
- **Legitimate exception:** None.

### 343. Horizontal Overflow Breaking Entire Page Instead of Scrolling Only the Table
- **What it looks like:** Wide `<table>` pushing the navbar and KPI cards off the right edge of the viewport.
- **Why it harms the design:** Ruins responsive layout on 1280px/1024px projectors.
- **What to do instead:** Wrap every `<table>` in a dedicated `<div className="table-scroll">` with `overflow-x: auto; max-width: 100%;`.
- **Legitimate exception:** None.

### 344. No Sorting Order Clarity (Oldest Events First Burying Live Demo Actions)
- **What it looks like:** Showing `evt_001` from an hour ago at the top so the newest live blocked attack is off the bottom of the screen.
- **Why it harms the design:** Forces frantic scrolling during live judging.
- **What to do instead:** Sort audit events reverse-chronologically (newest first) by default and indicate sort order clearly.
- **Legitimate exception:** Explicit step-by-step trace view inside a single `task_id` timeline (chronological top-to-bottom).

### 345. Heavy Vertical Gridlines Between Every Column (`border: 1px solid #000`)
- **What it looks like:** Excel-style black cages around every single cell.
- **Why it harms the design:** Visual clutter that slows horizontal reading across a row.
- **What to do instead:** Use subtle horizontal row dividers only (`1px solid #E2E8F0`), zero vertical cell borders.
- **Legitimate exception:** Dense financial spreadsheets where users edit individual cells.

### 346. Harsh Alternating Zebra Stripes (`#FFFFFF` / `#CBD5E1`)
- **What it looks like:** Dark grey stripes fighting with text and status badges.
- **Why it harms the design:** Visually noisy and reduces badge contrast.
- **What to do instead:** Keep all rows `#FFFFFF` separated by crisp `1px solid #E2E8F0` dividers with a subtle `#F8FAFC` hover tint.
- **Legitimate exception:** Ultra-wide 15+ column tables using a barely perceptible `#FAFBFC` alternate tint.

### 347. Unstable Column Widths Jumping Whenever Filter Changes
- **What it looks like:** Filtering to `BLOCK` causes every column width to snap wildly left and right.
- **Why it harms the design:** Jarring layout shift that breaks muscle memory.
- **What to do instead:** Define explicit sensible `min-width` / `width` proportions for fixed-shape columns (`Time`, `Decision`, `Executed`, `Actions`).
- **Legitimate exception:** None.

### 348. Non-Semantic `<div>` Soup Instead of Accessible `<table>`, `<thead>`, `<tbody>`, `<th>`
- **What it looks like:** Building a data table out of nested flex `<div>`s with zero ARIA table semantics.
- **Why it harms the design:** Breaks screen readers, keyboard navigation, and natural column alignment.
- **What to do instead:** Use semantic HTML `<table>`, `<thead>`, `<th scope="col">`, `<tbody>`, `<tr>`, `<td>`.
- **Legitimate exception:** Virtualized 100,000-row grids with full ARIA `role="grid"` attributes.

### 349. Clickable Rows Without `cursor: pointer` or Visible Hover/Focus State
- **What it looks like:** Users don't realize clicking an audit row opens its forensic detail drawer.
- **Why it harms the design:** Hides detail inspection behind an invisible affordance.
- **What to do instead:** Apply `cursor: pointer`, subtle `#F8FAFC` row hover, clear focus-visible outline, and an explicit chevron or `Inspect` affordance.
- **Legitimate exception:** Read-only non-clickable rows (which must keep default cursor).

### 350. Inline `Approve` / `Reject` Buttons Triggering Row-Click Drawer Simultaneously
- **What it looks like:** Clicking `Approve` inside an approval row also opens/closes the row detail drawer due to missing `e.stopPropagation()`.
- **Why it harms the design:** Jarring UI bug during live demos.
- **What to do instead:** Stop event propagation cleanly on inline row action buttons.
- **Legitimate exception:** None.

### 351. Displaying `null` or `undefined` Literally as Text in Table Cells
- **What it looks like:** Approval ID column printing `null` or `undefined` on every non-approval row.
- **Why it harms the design:** Looks like an unhandled raw JSON dump.
- **What to do instead:** Render empty/null optional values cleanly as a muted em-dash (`—`).
- **Legitimate exception:** Raw JSON payload viewer where `null` is exact JSON syntax.

### 352. Missing Table Row Count / Filter Feedback
- **What it looks like:** Filtered table showing 3 rows with no indication whether 3 of 3 or 3 of 42 events match.
- **Why it harms the design:** Operator doesn't know a filter is hiding other events.
- **What to do instead:** Show clear count summary (`Showing 3 of 14 events`) and a `Clear filters` button when filtered.
- **Legitimate exception:** None.

### 353. Unwrapped `Boolean` Values Printed as Raw Lowercase `true` / `false`
- **What it looks like:** `executed` column printing plain unstyled `false` indistinguishable from surrounding text.
- **Why it harms the design:** Harder to scan quickly whether a tool actually executed.
- **What to do instead:** Format cleanly (`Executed` / `Not executed` or `Yes` / `No` with subtle semantic clarity).
- **Legitimate exception:** Raw JSON inspector panel.

### 354. Missing Sticky Header on Long Scrollable Tables
- **What it looks like:** Scrolling down 30 audit events and losing sight of which column is `agent_id` vs `employee_id`.
- **Why it harms the design:** Forces scrolling back up to check column titles.
- **What to do instead:** Keep `thead th { position: sticky; top: 0; background: #F8FAFC; }` inside bounded scrollable tables.
- **Legitimate exception:** Short preview tables capped at 5–8 rows.

### 355. Destructive `Reject` Button Styled Identically to Safe `Inspect` Button
- **What it looks like:** All three row actions (`Inspect`, `Approve`, `Reject`) rendered as identical grey buttons.
- **Why it harms the design:** Increases risk of misclicking `Reject` or `Approve`.
- **What to do instead:** Differentiate clearly: neutral outline for `Inspect`, solid `#16A34A` (or `#2563EB`) for `Approve`, subtle `#DC2626` outline/danger style for `Reject`.
- **Legitimate exception:** None.

### 356. Wrapping Short Single-Word Tokens Across Two Lines (`AL-LOW`, `BL-OCK`)
- **What it looks like:** Status badge wrapping onto two vertical lines because column width wasn't protected.
- **Why it harms the design:** Looks immediately broken.
- **What to do instead:** Apply `white-space: nowrap` on status badges, timestamps, and action button groups.
- **Legitimate exception:** Long free-text `reason` and `objective` columns, which *should* wrap cleanly.

### 357. No Copy-to-Clipboard Affordance on Forensic IDs in Detail View
- **What it looks like:** Making users carefully drag-select `evt_001` or `apr_001` inside a cramped badge.
- **Why it harms the design:** Slows debugging and cross-referencing.
- **What to do instead:** Make IDs selectable monospace text with a small working Copy button in the detail drawer.
- **Legitimate exception:** Compact summary table cells where clicking selects the row.

### 358. Unbounded Table Rendering 500 Rows Without Limit Control
- **What it looks like:** Requesting unlimited rows and freezing the DOM.
- **Why it harms the design:** Degrades UI responsiveness.
- **What to do instead:** Respect the API `limit` parameter (default `50`) and show clear count/load-more if needed.
- **Legitimate exception:** None.

### 359. Putting Tool Arguments Only in `title` Hover Tooltip
- **What it looks like:** Relying on native browser `title="..."` tooltip to view JSON arguments.
- **Why it harms the design:** Inaccessible on keyboard/touch, disappears after 5 seconds, and unformatted.
- **What to do instead:** Render formatted arguments directly in an expandable panel or inspection drawer.
- **Legitimate exception:** None.

### 360. Showing Empty Columns That Are Always Blank in V1
- **What it looks like:** Including "Region", "Latency", and "Policy Version" columns filled with `—` on every single row.
- **Why it harms the design:** Wastes horizontal space and highlights unimplemented metadata.
- **What to do instead:** Render only columns backed by real fields from [08-API-CONTRACT.md](./08-API-CONTRACT.md).
- **Legitimate exception:** None.

---

## Category 19: Badge and Status Misuse (361–380)

### 361. Using Red (`#DC2626`) for Non-Security Decorative Tags
- **What it looks like:** Colouring `payment` tool badge red even when a payment was `APPROVED`.
- **Why it harms the design:** Hijacks the danger colour reserved for `BLOCK` / `REJECTED` / errors.
- **What to do instead:** Keep non-status tags neutral (`#F1F5F9` / `#172033`); reserve `#DC2626` strictly for `BLOCK`, `REJECTED`, and failures.
- **Legitimate exception:** None.

### 362. Using Green (`#16A34A`) for `REQUIRE_APPROVAL` Because "It Didn't Block"
- **What it looks like:** Green badge for pending human approvals.
- **Why it harms the design:** Misleads reviewers into thinking the action is already authorised/safe.
- **What to do instead:** Strictly map `ALLOW` / `APPROVED` → `#16A34A`, `BLOCK` / `REJECTED` → `#DC2626`, `REQUIRE_APPROVAL` / `PENDING` → `#D97706`.
- **Legitimate exception:** None.

### 363. Badge Soup (5+ Badges Crammed Into One Row)
- **What it looks like:** `[email]` `[read_emails]` `[analyst]` `[ALLOW]` `[EXECUTED]` `[LOW RISK]` all as coloured pills in one row.
- **Why it harms the design:** Visual clutter where the primary security decision disappears in noise.
- **What to do instead:** Use **at most 1–2** visual badges per row (primarily `Decision`), rendering other fields as clean typography.
- **Legitimate exception:** Explicit multi-tool permission list on the Agents page (`allowed_tools`).

### 364. Saturated Solid Neon-Fill Badges With Poor Text Contrast
- **What it looks like:** Pure `#D97706` amber fill with thin `#FFFFFF` text (contrast ~3.1:1 — fails WCAG AA for small text).
- **Why it harms the design:** Hard to read at 12px.
- **What to do instead:** Use soft tinted backgrounds with deep high-contrast foreground text (e.g., `#FEF3C7` fill + `#92400E` text for warning; `#DCFCE7` + `#166534` for allow; `#FEE2E2` + `#991B1B` for block).
- **Legitimate exception:** High-contrast dark solid badge (`#172033` + `#FFFFFF`) when verified ≥ 4.5:1.

### 365. Inconsistent Enum Terminology Across Views
- **What it looks like:** Showing `DENIED` on Overview, `BLOCKED` on Audit Log, and `BLOCK` in detail drawer for the exact same decision.
- **Why it harms the design:** Confuses judges comparing API responses against UI labels.
- **What to do instead:** Stay consistent with the canonical contract decisions (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`, `PENDING`, `APPROVED`, `REJECTED`).
- **Legitimate exception:** None.

### 366. Clickable-Looking Badges That Don't Filter or Navigate
- **What it looks like:** Putting hover scale/pointer cursor on static status badges.
- **Why it harms the design:** Frustrates users expecting a filter action.
- **What to do instead:** Keep static status badges non-interactive (`cursor: default`), or wire them to genuinely apply a filter.
- **Legitimate exception:** Filter chips in a filter bar that actually toggle filters.

### 367. Showing Red `99+` Notification Badge When Zero Pending Approvals Exist
- **What it looks like:** Hardcoded notification dot on the Approvals tab.
- **Why it harms the design:** Fake urgency that erodes trust.
- **What to do instead:** Render the numeric badge **only** when `pending_approvals_count > 0`, bound to real backend data.
- **Legitimate exception:** None.

### 368. Oversized Badges Taller Than Row Text and Buttons
- **What it looks like:** `34px`-tall thick badges overpowering 14px table rows.
- **Why it harms the design:** Makes rows look bloated and clunky.
- **What to do instead:** Keep inline status badges compact (`22–24px` height, `11–12px` semibold text, `2px 8px` padding).
- **Legitimate exception:** Primary status banner inside a detail header.

### 369. Ambiguous Single-Word Badge "Active" Used for Both Agents and Pending Approvals
- **What it looks like:** Calling a `PENDING` approval "Active."
- **Why it harms the design:** Sounds like the payment is currently executing rather than halted awaiting review.
- **What to do instead:** Use exact unambiguous labels: `PENDING` (awaiting human decision), `APPROVED`, `REJECTED`.
- **Legitimate exception:** Agent status (`active` / `suspended`) in `GET /api/v1/agents`.

### 370. Missing Status Badge on Resolved Approvals
- **What it looks like:** Removing all status context once an approval is `APPROVED` or `REJECTED`.
- **Why it harms the design:** Reviewers can't quickly see the final outcome in history.
- **What to do instead:** Always display the resolved badge (`APPROVED` in green, `REJECTED` in red) with `reviewer_id` and `decided_at`.
- **Legitimate exception:** None.

### 371. Animated Bouncing "NEW!" Badge on Old Events
- **What it looks like:** Tagging every row in the top 5 with an animated `NEW` pill even if hours old.
- **Why it harms the design:** Visual distraction and inaccurate state.
- **What to do instead:** Sort newest first with exact UTC timestamps; skip noisy `NEW` pills.
- **Legitimate exception:** Subtle brief highlight (2s fade) when a genuinely new live event arrives during the current session.

### 372. Status Colour Applied to Entire Row Background in Saturated Tint
- **What it looks like:** Painting the entire `<tr>` bright pink/red for every `BLOCK` row.
- **Why it harms the design:** Overwhelms the table when multiple attacks are blocked in a row.
- **What to do instead:** Keep row background `#FFFFFF` and localize semantic colour to the crisp `BLOCK` badge.
- **Legitimate exception:** Extremely subtle tint (`#FEF2F2` at 40% opacity) only when the user explicitly selects/focuses a blocked row.

### 373. Mixing Filled Badges and Outline Badges Randomly for Same Hierarchy Level
- **What it looks like:** `ALLOW` as solid green fill, `BLOCK` as thin red outline, `REQUIRE_APPROVAL` as plain text.
- **Why it harms the design:** Looks inconsistent and unbalanced.
- **What to do instead:** Use one uniform badge anatomy (tinted fill + subtle 1px border + high-contrast text) across all three decisions.
- **Legitimate exception:** Distinct secondary metadata tags (neutral outline) vs. primary status badges (tinted fill).

### 374. Confusing "Blocked" With "Error"
- **What it looks like:** Showing an error triangle icon and "Failed" for a successful policy `BLOCK`.
- **Why it harms the design:** A policy `BLOCK` is a *successful security enforcement*, not a system crash!
- **What to do instead:** Clearly distinguish `BLOCK` (policy denied unauthorised action) from `Execution Failed` (authorised tool errored).
- **Legitimate exception:** None.

### 375. Status Badges Truncated With Ellipsis (`REQUIRE_AP...`)
- **What it looks like:** Narrow Decision column slicing `REQUIRE_APPROVAL` in half.
- **Why it harms the design:** Makes the most critical human-in-the-loop state unreadable.
- **What to do instead:** Size the Decision column generously (`min-width: 155px`) with `white-space: nowrap`.
- **Legitimate exception:** None.

### 376. Putting Marketing Adjectives Inside Badges (`SAFE ✓`, `DANGER ☠️`)
- **What it looks like:** Informal, dramatic wording instead of crisp security states.
- **Why it harms the design:** Unprofessional tone for enterprise security software.
- **What to do instead:** Use exact deterministic labels: `ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`.
- **Legitimate exception:** None.

### 377. Using Blue (`#2563EB`) for Blocked or Warning States
- **What it looks like:** Colouring `REQUIRE_APPROVAL` blue so it blends into interactive links/buttons.
- **Why it harms the design:** Breaks semantic colour separation (`#2563EB` = primary action/focus; `#D97706` = pending approval).
- **What to do instead:** Respect the exact semantic colour mapping defined in [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md).
- **Legitimate exception:** Informational neutral status tags like `Local Sandbox` (`#DBEAFE` / `#1D4ED8`).

### 378. Tiny 4px Status Indicator Dots Invisible From 2 Feet Away
- **What it looks like:** Microscopic dots replacing readable status indicators.
- **Why it harms the design:** Invisible on projector screens during hackathon judging.
- **What to do instead:** Use `6–8px` dots paired with crisp `12px` text inside a clean badge.
- **Legitimate exception:** None.

### 379. Overlapping Status Badge on Top of Text Labels
- **What it looks like:** Absolute-positioned badge colliding with an agent name on smaller screens.
- **Why it harms the design:** Broken responsive layout.
- **What to do instead:** Keep badges in normal flex flow with `flex-shrink: 0` and `gap`.
- **Legitimate exception:** None.

### 380. Displaying "Verified / Certified" Trust Seals Invented by Frontend
- **What it looks like:** "SOC2 Compliant · ISO 27001" badges in the dashboard header.
- **Why it harms the design:** Fabricated compliance claim violating [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).
- **What to do instead:** Never display fabricated certifications.
- **Legitimate exception:** None.

---

## Category 20: Unnecessary Animations (381–400)

### 381. Slow 800ms Page-Load Stagger Animations Delaying Data Visibility
- **What it looks like:** KPI cards fading and sliding up one by one over 2 seconds every time the view mounts.
- **Why it harms the design:** Wastes operator time and feels sluggish during live demos.
- **What to do instead:** Render operational data immediately (`0ms` entrance delay).
- **Legitimate exception:** Subtle 120–150ms drawer/modal open transitions.

### 382. Continuous Breathing / Pulsing Scale Animation on `Approve` Button
- **What it looks like:** Primary button constantly growing and shrinking (`scale(1.0)` → `scale(1.05)`).
- **Why it harms the design:** Aggressive sales-funnel trope that feels untrustworthy in a security workflow.
- **What to do instead:** Keep action buttons completely calm and stationary until hovered or focused.
- **Legitimate exception:** None.

### 383. Springy Elastic Bounce (`cubic-bezier(0.68, -0.55, 0.27, 1.55)`) on Modals and Drawers
- **What it looks like:** Approval drawer overshooting and wobbling like jelly when opened.
- **Why it harms the design:** Playful cartoon physics mismatched with deterministic security software.
- **What to do instead:** Use crisp ease-out (`150ms cubic-bezier(0.16, 1, 0.3, 1)`) with zero overshoot.
- **Legitimate exception:** Playful consumer mobile games.

### 384. Shake Animation on Every `BLOCK` Row in the Audit Table
- **What it looks like:** Blocked rows jittering horizontally on render.
- **Why it harms the design:** Distracting and causes motion discomfort.
- **What to do instead:** Present blocked events calmly and clearly with `#DC2626` semantic badges.
- **Legitimate exception:** Very brief subtle shake strictly on an invalid form submit (respecting `prefers-reduced-motion`).

### 385. Scroll-Triggered Fade-In (`IntersectionObserver`) Hiding Below-the-Fold Tables
- **What it looks like:** Content staying invisible (`opacity: 0`) until you scroll past a threshold.
- **Why it harms the design:** Makes rapid scanning feel broken and risks invisible sections in screenshots/PDFs.
- **What to do instead:** Keep 100% of dashboard content visible immediately without scroll-reveal gimmicks.
- **Legitimate exception:** Editorial storytelling microsites.

### 386. Ignoring `prefers-reduced-motion: reduce`
- **What it looks like:** Forcing slide, spin, and shimmer animations on users who requested reduced motion in OS settings.
- **Why it harms the design:** Accessibility failure (WCAG 2.3.3).
- **What to do instead:** Include a global `@media (prefers-reduced-motion: reduce)` rule disabling non-essential transitions and animations.
- **Legitimate exception:** Essential progress indication (rendered as static text or minimal non-vestibular cue).

### 387. Animating `width`, `height`, `top`, or `left` Causing Layout Thrashing
- **What it looks like:** Expanding table details by animating `height` from `0` to `300px` sluggishly.
- **Why it harms the design:** Triggers expensive browser reflows on every frame.
- **What to do instead:** Use instantaneous expand/collapse or GPU-composited `transform`/`opacity` only for short overlay transitions.
- **Legitimate exception:** None.

### 388. Infinite Marquee Ticker Scrolling Blocked Events Horizontally
- **What it looks like:** News-channel ticker sliding across the top bar at 60px/s.
- **Why it harms the design:** Impossible to read, click, or copy IDs.
- **What to do instead:** Use a static, scannable reverse-chronological Audit Events table.
- **Legitimate exception:** None.

### 389. Hover Scale Zoom (`transform: scale(1.04)`) on Table Rows
- **What it looks like:** Hovered table row swelling larger and overlapping neighbouring rows.
- **Why it harms the design:** Causes blurry subpixel text and jittery pointer hitboxes.
- **What to do instead:** Use a flat `#F8FAFC` background tint on row hover with zero transform.
- **Legitimate exception:** Photo thumbnail grids.

### 390. Rotating Icons 360° on Button Hover
- **What it looks like:** Refresh icon spinning wildly simply because the mouse passed over it.
- **Why it harms the design:** Confuses hover with an active loading state.
- **What to do instead:** Spin the refresh icon **only** while an actual API request is in flight.
- **Legitimate exception:** None.

### 391. Full-Screen Animated Splash Screen ("Initializing LATCH Quantum Shield...")
- **What it looks like:** Artificial 3-second fake loading animation on app startup.
- **Why it harms the design:** Wastes precious demo seconds and invents fake initialization theater.
- **What to do instead:** Render the real app shell immediately on load.
- **Legitimate exception:** None.

### 392. Ripple Wave Click Effects Spreading Across Entire Table Rows
- **What it looks like:** Heavy Material-style circular ink splashes flooding across 1,000px rows.
- **Why it harms the design:** Visually noisy in high-density enterprise tables.
- **What to do instead:** Use clean, instantaneous `#DBEAFE` selection state.
- **Legitimate exception:** Touch-first Android native apps.

### 393. Auto-Collapsing Alert Banners Before Users Can Read Error Details
- **What it looks like:** An error toast vanishing after 1.5 seconds before anyone can read the HTTP status or reason.
- **Why it harms the design:** Hides critical debugging/security feedback.
- **What to do instead:** Keep error banners persistent until dismissed or resolved; keep success notices visible ≥4–5 seconds with a close button.
- **Legitimate exception:** Tiny passive "Copied!" confirmation (2s).

### 394. Animated SVG Path Drawing (`stroke-dashoffset`) on Every Icon Mount
- **What it looks like:** Every icon sketching itself onto the screen for 1 second whenever a filter updates.
- **Why it harms the design:** Distracting visual flicker on routine state changes.
- **What to do instead:** Render icons instantaneously.
- **Legitimate exception:** None in operational consoles.

### 395. Parallax Scrolling Between Header and Table
- **What it looks like:** Background scrolling at 0.5× speed behind operational panels.
- **Why it harms the design:** Marketing-site gimmick that induces motion fatigue.
- **What to do instead:** Standard deterministic 1:1 scrolling.
- **Legitimate exception:** Editorial feature articles.

### 396. Flashing Background Colour on Entire Page When a `BLOCK` Event Arrives
- **What it looks like:** Strobe-flashing the viewport red when an attack is blocked.
- **Why it harms the design:** Accessibility hazard (seizure risk, WCAG 2.3.1) and theatrical panic.
- **What to do instead:** Calmly prepend the new `BLOCK` row to the audit table and update summary counters.
- **Legitimate exception:** None.

### 397. Slow 500ms Tooltip Fade-In/Fade-Out Lag
- **What it looks like:** Tooltips sluggishly lingering over adjacent controls after the mouse moves away.
- **Why it harms the design:** Feels unresponsive and obscures neighbouring buttons.
- **What to do instead:** Instant or crisp `80ms` hide, short `150ms` show delay.
- **Legitimate exception:** None.

### 398. Importing Heavy Animation Libraries (`framer-motion`, `gsap`, `lottie`) for Basic Transitions
- **What it looks like:** Adding 100KB+ animation dependencies for simple tab switching.
- **Why it harms the design:** Violates minimal-dependency rules and slows build/startup.
- **What to do instead:** Use lightweight native CSS transitions where genuinely helpful.
- **Legitimate exception:** Complex physics-driven interactive canvases (not needed in LATCH).

### 399. Animated Typing Dots (`...`) Pretending a Deterministic Rule Engine Is "Thinking"
- **What it looks like:** Adding an artificial 2-second "Evaluating Policy..." animation to a 1ms deterministic check.
- **Why it harms the design:** Misrepresents deterministic enforcement as slow/uncertain and wastes demo time.
- **What to do instead:** Display the real response immediately as soon as the backend returns it.
- **Legitimate exception:** Genuine in-flight LLM API call while waiting on real network latency.

### 400. Smooth-Scroll Hijacking Overriding Native Browser Wheel Physics
- **What it looks like:** JavaScript libraries intercepting wheel events to add sluggish inertia scrolling.
- **Why it harms the design:** Breaks trackpad feel and accessibility tools.
- **What to do instead:** Never hijack native scrolling.
- **Legitimate exception:** None.

---

## Category 21: Nonfunctional Interactions (401–420)

### 401. Dead `Approve` / `Reject` Buttons Only Updating Local React State
- **What it looks like:** Clicking `Approve` flips a local `useState` boolean without calling `POST /api/v1/approvals/{approval_id}/decision`.
- **Why it harms the design:** Fabricates approval state; reloading reveals nothing actually happened in SQLite or the payment sandbox.
- **What to do instead:** Wire every approval action to the real backend API and update state from the verified server response.
- **Legitimate exception:** None.

### 402. Unwired "Export CSV / PDF" Button That Only Logs to Console
- **What it looks like:** Prominent Export button in the toolbar whose `onClick` is `() => console.log("export")` or `alert("Coming soon")`.
- **Why it harms the design:** Guaranteed embarrassment if a judge clicks it.
- **What to do instead:** Never render a button that doesn't work; either implement genuine client-side CSV export of fetched events or omit the button.
- **Legitimate exception:** None.

### 403. Decorative Search Input That Accepts Typing But Filters Nothing
- **What it looks like:** Header search bar with `placeholder="Search events..."` and no `onChange` handler.
- **Why it harms the design:** Broken basic expectation.
- **What to do instead:** Connect search directly to real query parameters (`agent_id`, `employee_id`) or real client filtering on fetched rows.
- **Legitimate exception:** None.

### 404. Fake Bell Icon (`🔔`) Opening an Empty or Hardcoded Notification Dropdown
- **What it looks like:** Notification bell with a red dot showing 3 static fake alerts.
- **Why it harms the design:** Fabricated telemetry; duplicates the real Pending Approvals queue.
- **What to do instead:** Remove fake notification bells; surface real `pending_approvals_count` directly on the Approvals tab.
- **Legitimate exception:** Real notification feed wired directly to live pending approvals.

### 405. Non-Functional Sort Chevrons (`↕`) on Table Column Headers
- **What it looks like:** Displaying up/down arrows next to every column title when clicking them does nothing.
- **Why it harms the design:** False affordance.
- **What to do instead:** Only show sort arrows on columns that genuinely sort when clicked.
- **Legitimate exception:** None.

### 406. Fake "Edit Policy" or "Create Agent" Modal That Discards Submitted Data
- **What it looks like:** A sleek modal form with a `Save` button that closes silently without persisting anything.
- **Why it harms the design:** Misleads judges into thinking dynamic policy CRUD exists when it is out of V1 scope.
- **What to do instead:** Keep V1 views strictly aligned to real implemented endpoints in [08-API-CONTRACT.md](./08-API-CONTRACT.md).
- **Legitimate exception:** None.

### 407. Dead Pagination Controls (`< 1 2 3 4 >`) When Only 5 Rows Exist
- **What it looks like:** Hardcoded fake page numbers at the bottom of a 5-row table.
- **Why it harms the design:** Obviously copied from a static HTML template.
- **What to do instead:** Only show pagination or "Load more" when `total > events.length`.
- **Legitimate exception:** None.

### 408. Toggle Switches ("Strict Mode", "Auto-Block") Connected to Nothing
- **What it looks like:** Three shiny switches in the header that flip visually without changing backend policy evaluation.
- **Why it harms the design:** Deceptive security UI ("security theater").
- **What to do instead:** Never display fake security toggles; reflect real backend policy configuration read-only if shown.
- **Legitimate exception:** None.

### 409. Clickable KPI Cards With No Filtering Effect
- **What it looks like:** Hovering `Blocked: 5` shows `cursor: pointer`, but clicking it does nothing.
- **Why it harms the design:** Broken affordance.
- **What to do instead:** Either wire clicking `Blocked` to genuinely jump to Audit Log filtered by `decision=BLOCK`, or keep KPI tiles non-clickable (`cursor: default`).
- **Legitimate exception:** None.

### 410. Unwired "Sign Out" / "Profile Settings" Menu Items
- **What it looks like:** User dropdown with 5 links that all point to `#`.
- **Why it harms the design:** Dead boilerplate chrome.
- **What to do instead:** Display a clean, honest active reviewer badge/selector wired to `reviewer_id` without dead account links.
- **Legitimate exception:** Real authenticated multi-user sessions.

### 411. Double-Submit Vulnerability on `Approve` / `Reject` Buttons
- **What it looks like:** Clicking `Approve` twice quickly fires two `POST` requests simultaneously without disabling the button.
- **Why it harms the design:** Causes confusing `409 Conflict` error flashes even on a valid first click.
- **What to do instead:** Immediately disable both `Approve` and `Reject` buttons while the request is in flight (`submittingId === approval_id`) and show a clear loading label (`Approving...`).
- **Legitimate exception:** None.

### 412. Unclosable Modal Dialogs (Missing Escape Key & Backdrop Click)
- **What it looks like:** Opening an event detail modal where only a tiny `×` closes it, ignoring `Escape`.
- **Why it harms the design:** Frustrating keyboard ergonomics.
- **What to do instead:** Support `Escape`, explicit Close button, and backdrop click (unless an irreversible submit is currently in flight).
- **Legitimate exception:** Blocking confirmation dialog while an API request is actively submitting.

### 413. Fake "Download Audit Report" Button Serving a Blank File
- **What it looks like:** Clicking download produces an empty `.txt` or broken `.pdf`.
- **Why it harms the design:** Worse than having no button at all.
- **What to do instead:** Either generate a valid JSON/CSV export of actual fetched `audit_events` or omit the button.
- **Legitimate exception:** None.

### 414. Unwired "Refresh" Button With Fake 500ms `setTimeout` Spinner
- **What it looks like:** Refresh icon spins for half a second without actually calling `fetch()`.
- **Why it harms the design:** Lies to operators about data freshness.
- **What to do instead:** Trigger real parallel fetches to `/api/v1/dashboard/summary`, `/api/v1/audit/events`, and `/api/v1/agents`.
- **Legitimate exception:** None.

### 415. Drag-and-Drop Handles (`⋮⋮`) Rendered on Non-Reorderable Lists
- **What it looks like:** Grip dots next to audit rows or policy rules that cannot be dragged.
- **Why it harms the design:** Misleading interactive signifier.
- **What to do instead:** Omit drag handles unless real drag-and-drop reordering is implemented and persisted.
- **Legitimate exception:** None.

### 416. Copy Button That Doesn't Actually Write to Clipboard or Show Feedback
- **What it looks like:** Clicking Copy icon does nothing or fails silently without confirming "Copied."
- **Why it harms the design:** Leaves user unsure whether the ID was copied.
- **What to do instead:** Use `navigator.clipboard.writeText(value)` with a brief crisp `"Copied"` state and graceful fallback.
- **Legitimate exception:** None.

### 417. Broken Anchor Links (`href="#"`) Scrolling Page Unexpectedly to Top
- **What it looks like:** Using `<a href="#">` instead of `<button type="button">` for UI actions.
- **Why it harms the design:** Jumps scroll position and pollutes browser URL hash.
- **What to do instead:** Always use semantic `<button type="button">` for actions and real routes/links for navigation.
- **Legitimate exception:** None.

### 418. Optimistic UI Marking a Failed Approval as `APPROVED` Without Rollback
- **What it looks like:** Showing green `APPROVED` immediately even when the backend returned `409` or `500`.
- **Why it harms the design:** Directly violates approval-state truthfulness rules.
- **What to do instead:** Wait for verified `200 OK` from `POST /api/v1/approvals/{approval_id}/decision` before marking an approval `APPROVED` or `executed: true`.
- **Legitimate exception:** Never use optimistic updates for security or financial approval mutations.

### 419. Tabs That Reset Scroll or Lose Unsaved Approval Comment Silently
- **What it looks like:** Clicking an info toggle inside an approval panel wipes out the reviewer's typed comment.
- **Why it harms the design:** Frustrating state-management bug.
- **What to do instead:** Preserve draft comment state cleanly per `approval_id` until submitted or explicitly cancelled.
- **Legitimate exception:** None.

### 420. Unhandled Promise Rejections Leaving Buttons Permanently Stuck in "Loading..."
- **What it looks like:** Network error occurs during `Approve`, and `finally { setLoading(false) }` was forgotten.
- **Why it harms the design:** Locks the UI completely until manual browser refresh.
- **What to do instead:** Always clear loading states in `finally` blocks and surface a clear retryable error message.
- **Legitimate exception:** None.

---

## Category 22: Generic Navigation Patterns (421–440)

### 421. Mega-Menu Dropdowns in a 4-Page Hackathon Console
- **What it looks like:** Hovering "Security" opens a 3-column 800px mega-menu full of icons and descriptions.
- **Why it harms the design:** Comically overengineered for 4 views.
- **What to do instead:** Use 4 crisp top-level navigation items (`Overview`, `Approvals`, `Audit Log`, `Agents`).
- **Legitimate exception:** Huge enterprise sites with 50+ distinct products.

### 422. Ambiguous Active Navigation State
- **What it looks like:** All 4 nav links look nearly identical whether active or inactive.
- **Why it harms the design:** Operators lose orientation when glancing at the screen.
- **What to do instead:** Clearly highlight the active view using `#DBEAFE` background + `#2563EB` text/indicator and `aria-current="page"`.
- **Legitimate exception:** None.

### 423. Mixing Top-Level Route Tabs With In-Page Filter Tabs Visually
- **What it looks like:** Main navigation tabs and Audit Log filter tabs styled identically right on top of each other.
- **Why it harms the design:** Users can't tell which bar changes pages vs. which bar filters the table.
- **What to do instead:** Visually separate primary app navigation (in the top bar or sidebar) from local table filter controls (inside the table toolbar).
- **Legitimate exception:** None.

### 424. Hidden Hamburger Menu on Desktop Viewports (`1280px+`)
- **What it looks like:** Collapsing 4 short navigation links behind a `☰` icon on a wide laptop monitor.
- **Why it harms the design:** Hides core views behind an extra click for zero space savings.
- **What to do instead:** Display all 4 navigation items directly on desktop; collapse to a compact menu only on narrow mobile screens (`< 768px`).
- **Legitimate exception:** Full-screen drawing/canvas tools where every pixel is workspace.

### 425. Unpredictable Brand Logo Click Behaviour
- **What it looks like:** Clicking "LATCH" does nothing or reloads the entire browser window unnecessarily.
- **Why it harms the design:** Breaks standard web convention.
- **What to do instead:** Make the brand mark navigate cleanly to the Overview view without full-page reload.
- **Legitimate exception:** None.

### 426. Deep Breadcrumb Trails (`LATCH / Console / Security / Gateway / Audit / Events`)
- **What it looks like:** 6-level synthetic breadcrumbs where 4 levels aren't even real pages.
- **Why it harms the design:** Visual clutter and dead intermediate links.
- **What to do instead:** Use a direct, clear page heading (`Audit Log`); only use breadcrumbs when navigating into a genuine nested sub-route.
- **Legitimate exception:** Multi-level nested detail pages where every parent breadcrumb is clickable.

### 427. Hover-Triggered Navigation Dropdowns That Close Accidentally
- **What it looks like:** Moving the cursor 2px diagonally closes the menu before you reach the item.
- **Why it harms the design:** Frustrating pointer-precision trap and inaccessible to touch/keyboard users.
- **What to do instead:** Use click-triggered menus or flat direct links.
- **Legitimate exception:** None.

### 428. Generic Unhelpful Nav Labels ("Dashboard", "Data", "Items", "Tools")
- **What it looks like:** Vague template nouns that don't reflect LATCH's domain.
- **Why it harms the design:** Fails to communicate LATCH's security model at a glance.
- **What to do instead:** Use crisp domain terms: `Overview`, `Approvals`, `Audit Log`, `Agents`.
- **Legitimate exception:** None.

### 429. Navigation Links Changing Width When Bolded on Active State
- **What it looks like:** Switching from `font-weight: 400` to `700` shifts adjacent horizontal nav tabs by 3–5px.
- **Why it harms the design:** Noticeable jitter on every tab click.
- **What to do instead:** Keep nav items consistent weight (`500`) and signify active state with colour (`#2563EB`), `#DBEAFE` pill/background, or bottom border.
- **Legitimate exception:** Vertical sidebar links where width change doesn't push siblings.

### 430. Missing Pending Count Indicator on the Approvals Nav Item
- **What it looks like:** Having to click into Approvals just to check if a payment is waiting for human review.
- **Why it harms the design:** Slows response time during live Scenario 4 demos.
- **What to do instead:** Display a real compact amber (`#D97706`) count pill next to `Approvals` whenever `pending_approvals_count > 0`.
- **Legitimate exception:** None.

### 431. Sticky Header Taking Up 120px of Vertical Space
- **What it looks like:** Double-height navbar with oversized logo, giant search bar, and tall padding staying pinned while scrolling.
- **Why it harms the design:** Leaves barely 500px of viewport on 768px projectors.
- **What to do instead:** Keep sticky top bar lean (`56px` height max).
- **Legitimate exception:** None.

### 432. URL/State Desync Breaking Browser Back Button
- **What it looks like:** Navigating through tabs and drawers works only via opaque React state without clean state restoration.
- **Why it harms the design:** Pressing browser Back exits the entire app instead of returning to the previous view.
- **What to do instead:** Sync active tab/view cleanly with URL hash or lightweight route state (if routing is used).
- **Legitimate exception:** Simple modal overlays where `Escape` closes the overlay.

### 433. Placing "Logout" or "Reset Demo" Right Next to Primary Nav Tabs
- **What it looks like:** Destructive reset button sitting 8px from `Audit Log`.
- **Why it harms the design:** Accidental clicks wipe demo state mid-presentation.
- **What to do instead:** Separate any utility actions to the far right and guard destructive actions with explicit confirmation.
- **Legitimate exception:** None.

### 434. Duplicate Navigation in Both Top Bar AND Left Sidebar
- **What it looks like:** `Overview | Approvals | Audit Log | Agents` repeated identically across both top bar and sidebar.
- **Why it harms the design:** Redundant chrome wasting space and confusing users.
- **What to do instead:** Put primary navigation in **one** place only.
- **Legitimate exception:** Top bar holding global context (brand + health) and sidebar holding view links (zero duplication).

### 435. Collapsible Sidebar That Forgets Tooltips When Collapsed to Icon-Only
- **What it looks like:** Mini icon rail with zero tooltips or accessible names.
- **Why it harms the design:** Mystery meat navigation.
- **What to do instead:** Keep sidebar expanded with text labels on desktop (or use a clean horizontal top nav bar so collapse isn't even needed).
- **Legitimate exception:** Expanded-by-default icon rail with proper tooltips and `aria-label`s.

### 436. Opening Internal App Views in New Browser Tabs (`target="_blank"`)
- **What it looks like:** Clicking `Audit Log` spawns a second browser tab.
- **Why it harms the design:** Clutters the browser and breaks single-app flow.
- **What to do instead:** Keep all internal navigation within the same tab; use `target="_blank" rel="noopener noreferrer"` strictly for external links.
- **Legitimate exception:** External documentation or GitHub repository links.

### 437. Unclear Drawer Navigation Hierarchy (Drawer Opening a Second Drawer on Top)
- **What it looks like:** Stacked overlapping slide-over panels hiding each other.
- **Why it harms the design:** Disorienting z-index stack.
- **What to do instead:** Allow at most one open inspection drawer at a time; selecting another row smoothly updates the drawer content.
- **Legitimate exception:** None.

### 438. Tab Labels Wrapping Onto Two Lines Inside Horizontal Nav
- **What it looks like:** `Audit` / `Log` splitting vertically inside a cramped navbar.
- **Why it harms the design:** Breaks navbar height and alignment.
- **What to do instead:** Apply `white-space: nowrap` and concise 1–2 word labels.
- **Legitimate exception:** None.

### 439. Missing Keyboard Tab Order Through Navigation Controls
- **What it looks like:** Using clickable `<div>`s for nav items so `Tab` skips the entire navigation bar.
- **Why it harms the design:** Fails keyboard accessibility.
- **What to do instead:** Use semantic `<nav>`, `<button>`, or `<a>` elements with clear `:focus-visible` outlines.
- **Legitimate exception:** None.

### 440. Putting Static Marketing Links ("Pricing", "Blog", "Careers") in the App Header
- **What it looks like:** Template SaaS links sitting inside the LATCH security console navbar.
- **Why it harms the design:** Completely irrelevant and non-functional.
- **What to do instead:** Include strictly operational LATCH views and live status indicators.
- **Legitimate exception:** Public marketing landing page separate from the console.

---

## Category 23: Poor Forms and Filters (441–460)

### 441. Placeholder Text Used as the Only Input Label
- **What it looks like:** `<input placeholder="Reviewer comment" />` with no visible `<label>`.
- **Why it harms the design:** As soon as the user starts typing, the label disappears; fails accessibility.
- **What to do instead:** Always render an explicit `<label htmlFor="...">` above or beside every input and select.
- **Legitimate exception:** Compact search input with visible magnifying glass icon and `aria-label="Search audit events"`.

### 442. Missing Filter Reset ("Clear Filters") When Zero Results Match
- **What it looks like:** User filters `decision=BLOCK` + `agent_id=agent_999`, sees an empty table, and has to manually clear 3 controls.
- **Why it harms the design:** Unnecessary friction.
- **What to do instead:** Display an explicit `Clear filters` button both in the toolbar (when any filter is active) and inside the filtered empty state.
- **Legitimate exception:** None.

### 443. Requiring a Manual "Apply" Click for Every Single Dropdown Filter
- **What it looks like:** Picking `BLOCK` in a dropdown does nothing until you hunt for a separate `Apply` button.
- **Why it harms the design:** Feels sluggish for fast local queries.
- **What to do instead:** Apply dropdown decision/agent filters immediately on change (with clean debouncing for text search inputs).
- **Legitimate exception:** Heavy multi-parameter SQL analytics queries that take several seconds to execute.

### 444. Allowing Empty or Whitespace-Only `reviewer_id` on Approval Submission
- **What it looks like:** Submitting `reviewer_id: "   "` and letting the backend reject with raw `422`.
- **Why it harms the design:** Poor form validation ergonomics.
- **What to do instead:** Trim input, validate required fields client-side with clear inline guidance, and still handle backend `422` responses gracefully.
- **Legitimate exception:** None.

### 445. Vague Validation Errors ("Invalid Input") Without Naming the Field
- **What it looks like:** Generic red banner saying "Error 422" at the top of the page.
- **Why it harms the design:** Operator has no idea which field failed validation.
- **What to do instead:** Highlight the exact field and display the human-readable validation message directly below it.
- **Legitimate exception:** None.

### 446. Unlabelled Native `<select>` Dropdowns Styling Differently Across Browsers
- **What it looks like:** Raw unstyled Windows dropdown box next to sleek styled inputs.
- **Why it harms the design:** Breaks visual cohesion in the filter bar.
- **What to do instead:** Style `<select>` consistently with the same height (`36px`), `6px` radius, `#FFFFFF` background, `#CBD5E1` border, and `#172033` text.
- **Legitimate exception:** None.

### 447. Destructive `Reject` Action Without Optional Reason/Comment Context
- **What it looks like:** Immediate 1-click reject with no place to enter a `comment` for the audit trail.
- **Why it harms the design:** Loses valuable forensic rationale in `POST /api/v1/approvals/{approval_id}/decision`.
- **What to do instead:** Provide a clean optional `Comment` input in the approval review panel so reviewers can document why they approved or rejected.
- **Legitimate exception:** Quick triage where comment is optional (not blocking), as long as the comment input is easily accessible.

### 448. Form Controls Resetting Unexpectedly During Background Auto-Refresh
- **What it looks like:** Polling every 5 seconds wipes out the reviewer's half-typed approval comment or resets the filter dropdown.
- **Why it harms the design:** Infuriating UX bug during live demos.
- **What to do instead:** Keep filter state and draft form inputs decoupled from background data re-fetches.
- **Legitimate exception:** None.

### 449. Overcrowded Filter Bar With 10 Unused Inputs
- **What it looks like:** Date range pickers, IP filters, region filters, severity sliders when the API only supports `decision`, `agent_id`, `employee_id`, and `limit`.
- **Why it harms the design:** Creates dead controls that contradict [08-API-CONTRACT.md](./08-API-CONTRACT.md).
- **What to do instead:** Build filters strictly matching the real supported contract parameters (`Decision`, `Agent`, `Employee`, `Limit`).
- **Legitimate exception:** Client-side keyword search clearly filtering fetched event reasons/actions.

### 450. Tiny Click Targets (`20px × 20px`) on Checkboxes and Filter Chips
- **What it looks like:** Narrow 20px-tall filter pills that require surgical mouse precision.
- **Why it harms the design:** Slows interaction and fails touch/accessibility target sizing.
- **What to do instead:** Keep interactive buttons and inputs at least `34–36px` tall (`44px` on touch devices).
- **Legitimate exception:** Compact inline `Copy` icon inside a dense metadata row (at least `28px × 28px` hitbox).

### 451. Missing `Enter` Key Submission Inside Forms
- **What it looks like:** Pressing `Enter` inside a filter or comment input does nothing because `<form onSubmit>` wasn't used.
- **Why it harms the design:** Breaks standard keyboard workflow.
- **What to do instead:** Wrap form inputs in semantic `<form>` elements with proper `onSubmit` prevention and handling.
- **Legitimate exception:** Multi-line `<textarea>` where `Enter` inserts a newline (support `Ctrl+Enter` / `Cmd+Enter` optionally).

### 452. Showing Raw Technical Regex Patterns in Validation Messages
- **What it looks like:** `"Value must match ^[a-z0-9_]{3,32}$"` shown to an operator.
- **Why it harms the design:** Hostile, jargon-heavy error copy.
- **What to do instead:** Write plain actionable guidance: `"Enter a valid reviewer ID (e.g., security_admin_001)."`
- **Legitimate exception:** Developer regex-tester tools.

### 453. Unstyled Browser Autofill Turning Inputs Bright Yellow/Blue
- **What it looks like:** Chrome autofill painting harsh yellow over white inputs.
- **Why it harms the design:** Clashes with light-theme surface tokens.
- **What to do instead:** Add clean `autocomplete="off"` on non-credential filter inputs or style `:-webkit-autofill` cleanly.
- **Legitimate exception:** Real password/login fields where browser password managers should remain enabled.

### 454. Missing Active Filter Summary Pills
- **What it looks like:** Filter dropdown collapsed or scrolled away so user forgets `decision=BLOCK` is active.
- **Why it harms the design:** Users think all `ALLOW` events vanished.
- **What to do instead:** Keep active filters visibly highlighted in the toolbar (`#DBEAFE` / `#2563EB`) with a clear `Clear` control.
- **Legitimate exception:** None.

### 455. Disabled Buttons With Zero Explanation of Why They Are Disabled
- **What it looks like:** Greyed-out `Approve` button with no tooltip or helper text explaining what is missing.
- **Why it harms the design:** Leaves users guessing how to proceed.
- **What to do instead:** Clearly indicate why an action is unavailable (e.g., `"Already resolved: APPROVED"` or `"Enter reviewer ID to decide"`).
- **Legitimate exception:** Brief in-flight submission state where button text itself updates to `"Approving..."`.

### 456. Confusing Button Order (`[Approve] [Cancel]` vs `[Cancel] [Approve]` Inconsistently)
- **What it looks like:** One modal puts primary action on the left, another puts it on the right.
- **Why it harms the design:** Causes accidental clicks under time pressure.
- **What to do instead:** Standardize button ordering across the entire app (secondary/cancel left, primary action right).
- **Legitimate exception:** None.

### 457. Allowing Negative or Non-Numeric Values in Numeric Filter Limits
- **What it looks like:** Typing `-10` or `abc` into `limit` causing a `422` backend error.
- **Why it harms the design:** Unnecessary broken state.
- **What to do instead:** Use a clean preset select (`25`, `50`, `100`) or constrained `type="number" min="1" max="200"`.
- **Legitimate exception:** None.

### 458. Overly Sensitive Instant Search Firing 15 Uncancelled Requests Per Second
- **What it looks like:** Typing `employee_001` fires 12 uncancelled `fetch` calls where stale responses overwrite newer ones.
- **Why it harms the design:** Race conditions show wrong table results.
- **What to do instead:** Debounce text filter queries (`250–300ms`) and cancel superseded requests via `AbortController`.
- **Legitimate exception:** Pure client-side filtering on already-fetched small arrays.

### 459. Missing Focus Ring on Custom Styled Inputs (`outline: none` With No Replacement)
- **What it looks like:** Stripping browser focus outlines for "cleanliness."
- **Why it harms the design:** Completely breaks keyboard navigation (WCAG 2.4.7).
- **What to do instead:** Always render a crisp visible `:focus-visible` ring (`2px solid #2563EB` or `0 0 0 3px #DBEAFE`).
- **Legitimate exception:** None — never remove focus visibility.

### 460. Forcing Users to Type Exact Long IDs Without Dropdown/Select Assistance
- **What it looks like:** Making operators memorize and type `agent_001` into a blank text box when `/api/v1/agents` already lists all agents.
- **Why it harms the design:** High typo friction during demos.
- **What to do instead:** Populate the Agent filter dropdown dynamically from `GET /api/v1/agents`.
- **Legitimate exception:** Free-text search across thousands of unpredictable IDs.

---

## Category 24: Weak Loading, Error and Empty States (461–480)

### 461. Blank White Screen While Initial Data Fetches
- **What it looks like:** `if (loading) return null;` causing a jarring blank flash on load.
- **Why it harms the design:** Makes the app feel broken or slow.
- **What to do instead:** Render the persistent `AppShell` header/navigation immediately with clean structural skeletons inside content panels.
- **Legitimate exception:** None.

### 462. Full-Page Giant Spinner Blocking Already-Loaded Sections
- **What it looks like:** Replacing the entire screen with a centered spinner when refreshing only the Audit table.
- **Why it harms the design:** Destroys visual continuity and hides summary counters and approvals.
- **What to do instead:** Scope loading states locally to the specific panel/table being fetched.
- **Legitimate exception:** Initial bootstrap before app shell configuration loads.

### 463. Uncaught Error Crashing the Entire React Tree to a White Screen
- **What it looks like:** Backend returns `500` or unexpected shape, and `events.map(...)` throws an uncaught runtime exception.
- **Why it harms the design:** Worst possible failure during a live hackathon demo.
- **What to do instead:** Guard array/field accesses safely, wrap the app in a clean React Error Boundary, and handle non-2xx responses explicitly.
- **Legitimate exception:** None.

### 464. Cryptic Raw Error Message (`"TypeError: Failed to fetch"`) Shown Verbatim
- **What it looks like:** Dumping JavaScript exception strings directly into a red box.
- **Why it harms the design:** Unhelpful to operators and looks unfinished.
- **What to do instead:** Translate network errors into clear actionable copy: `"Unable to reach LATCH backend (http://127.0.0.1:8000). Ensure FastAPI is running."` with a `Retry` button.
- **Legitimate exception:** Collapsible technical details toggle for developer debugging.

### 465. Error Banner With No Recovery Action ("Something went wrong.")
- **What it looks like:** Dead-end error box forcing the user to reload the browser tab.
- **Why it harms the design:** Poor resilience during live demos.
- **What to do instead:** Always include a working `Retry` button right inside the error state.
- **Legitimate exception:** Permanent `409 Conflict` state where the right action is `"Refresh Approvals"` to see the resolved status.

### 466. Empty Table Showing Only Column Headers and a Hanging Blank Void
- **What it looks like:** `<thead>` sitting above 0px of empty space with no message.
- **Why it harms the design:** Looks like a rendering bug rather than an empty database.
- **What to do instead:** Render a clear centered empty-state row explaining *why* it's empty (`"No audit events recorded yet"` or `"No events match the current filters"`).
- **Legitimate exception:** None.

### 467. Treating "No Pending Approvals" as an Error or Empty Void
- **What it looks like:** Warning icon or blank card when `pending_approvals_count === 0`.
- **Why it harms the design:** Zero pending approvals is a *healthy, normal* operational state!
- **What to do instead:** Display a calm, clear message: `"No pending approvals — all sensitive requests have been resolved."`
- **Legitimate exception:** None.

### 468. Displaying `0` as Loading Placeholder Before Data Arrives
- **What it looks like:** Showing `Blocked: 0`, `Allowed: 0` for 300ms before jumping to `Blocked: 5`, `Allowed: 6`.
- **Why it harms the design:** Briefly lies about actual counts before data loads.
- **What to do instead:** Show a compact neutral skeleton bar (`—` or subtle pulse block) until the first API response resolves.
- **Legitimate exception:** None.

### 469. Skeleton Loaders Whose Shapes Don't Match Real Content
- **What it looks like:** 5 huge circular avatar skeletons flashing before a text-only audit table renders.
- **Why it harms the design:** Severe layout shift (CLS) when real rows mount.
- **What to do instead:** Match skeleton heights and column structure closely to the actual KPI tiles and table rows.
- **Legitimate exception:** None.

### 470. Silent Failure When `POST /api/v1/approvals/{approval_id}/decision` Fails
- **What it looks like:** Clicking `Approve` fails with `409` or `500`, spinner stops, and nothing tells the user it failed.
- **Why it harms the design:** Reviewer may walk away assuming the payment was approved.
- **What to do instead:** Always surface an explicit, persistent inline error banner with the backend's detail message.
- **Legitimate exception:** None.

### 471. Infinite Spinner When Backend Is Offline (No Timeout / Error Handling)
- **What it looks like:** `fetch()` hangs indefinitely without timeout or error state.
- **Why it harms the design:** Looks frozen during demos.
- **What to do instead:** Use `AbortController` with a sensible request timeout (e.g., 10s) and transition cleanly to a retryable error state.
- **Legitimate exception:** Long-running LLM agent execution endpoints (use longer timeout + explicit `"Waiting for agent response..."` label).

### 472. Blaming the User in Error Copy ("You entered invalid data!")
- **What it looks like:** Accusatory or robotic error phrasing.
- **Why it harms the design:** Erodes calm enterprise tone.
- **What to do instead:** Use neutral, constructive phrasing: `"Approval apr_001 was already resolved by security_admin_001."`
- **Legitimate exception:** None.

### 473. Losing Scroll Position or Open Detail Drawer When Polling Refreshes Data
- **What it looks like:** Every 5s refresh closes the open audit inspection drawer.
- **Why it harms the design:** Makes it impossible to read JSON payloads while live refresh is active.
- **What to do instead:** Key selected drawer state by stable `audit_event_id` / `approval_id` so background refreshes preserve selection cleanly.
- **Legitimate exception:** None.

### 474. Hiding Partial Success When One Endpoint Succeeds and Another Fails
- **What it looks like:** `/api/v1/agents` fails, so the whole dashboard refuses to display working `/api/v1/audit/events`.
- **Why it harms the design:** Fragile all-or-nothing UI.
- **What to do instead:** Isolate data fetching per section (`Promise.allSettled` or independent hooks) so unaffected views remain usable.
- **Legitimate exception:** None.

### 475. Showing `NaN` or `Invalid Date` When Optional Fields Are Null
- **What it looks like:** `decided_at: null` formatted through `new Date(null)` rendering `1970-01-01` or `Invalid Date`.
- **Why it harms the design:** Classic JavaScript bug that looks sloppy.
- **What to do instead:** Explicitly guard `if (!isoString) return "—";` before formatting dates.
- **Legitimate exception:** None.

### 476. Overly Cheerful Empty-State Copy ("Woohoo! Everything looks awesome! 🎉")
- **What it looks like:** Consumer-app banter in a cybersecurity gateway.
- **Why it harms the design:** Undercuts enterprise precision and gravitas.
- **What to do instead:** Use calm, factual copy: `"No audit events recorded yet."`
- **Legitimate exception:** None.

### 477. Missing Confirmation Feedback After Approving or Rejecting a Request
- **What it looks like:** Clicking `Approve` makes the row disappear with zero confirmation of `executed: true` or `audit_event_id`.
- **Why it harms the design:** Leaves reviewer unsure whether the payment actually executed or simply vanished.
- **What to do instead:** Show a crisp confirmation banner with the outcome (`Approved · Executed · evt_004`) and move the item to resolved history.
- **Legitimate exception:** None.

### 478. Stale Error Banner Staying Visible After a Subsequent Retry Succeeds
- **What it looks like:** Red "Connection failed" banner remains stuck at the top even after data loads cleanly.
- **Why it harms the design:** Contradicts the live loaded table below it.
- **What to do instead:** Always clear `error` state at the start of a new fetch or upon successful response.
- **Legitimate exception:** None.

### 479. Showing Raw Stack Traces or Internal File Paths in Production UI Errors
- **What it looks like:** Rendering Python tracebacks (`File "D:\Hackathon\..."`) directly in the dashboard banner.
- **Why it harms the design:** Information disclosure bad practice and visually messy.
- **What to do instead:** Display clean structured API error messages (`detail`) and keep tracebacks in server logs.
- **Legitimate exception:** Local developer console logs.

### 480. Missing Distinction Between "Never Loaded" and "Loaded With Zero Results"
- **What it looks like:** Showing `"No events found"` before the first API call has even returned.
- **Why it harms the design:** Confusing flicker on every page load.
- **What to do instead:** Track explicit state machine: `idle | loading | success | error`; only show empty state in `success` with `items.length === 0`.
- **Legitimate exception:** None.

---

## Category 25: Responsive and Accessibility Failures (481–500)

### 481. Broken Layout on 1280×720 or 1024×768 Hackathon Projectors
- **What it looks like:** UI designed only for a 1920px external monitor overflows horribly when plugged into a venue projector.
- **Why it harms the design:** Destroys demo legibility in front of judges.
- **What to do instead:** Test explicitly at `1024px`, `1280px`, `1440px`, and `375px` viewports; ensure fluid grids and scrollable table wrappers.
- **Legitimate exception:** None.

### 482. Failing WCAG AA Colour Contrast (< 4.5:1 Normal Text, < 3:1 Large Text/UI)
- **What it looks like:** Light blue text on white, pale grey labels on `#F5F7FA`, or amber white-on-yellow badges.
- **Why it harms the design:** Unreadable for low-vision users and washes out on bright rooms/projectors.
- **What to do instead:** Verify every foreground/background pair meets WCAG AA (`#172033` on `#FFFFFF` is >15:1; `#64748B` on `#FFFFFF` is ~4.7:1).
- **Legitimate exception:** Disabled controls (still keep clearly legible).

### 483. Clickable `<div>` and `<span>` Elements Instead of `<button>` and `<a>`
- **What it looks like:** `<div onClick={handleApprove}>Approve</div>` with no keyboard support or button role.
- **Why it harms the design:** Completely inaccessible via `Tab`, `Enter`, `Space`, or screen readers.
- **What to do instead:** Use native `<button type="button">` for actions and `<a href>` for links.
- **Legitimate exception:** None.

### 484. Missing `aria-label` on Icon-Only Utility Buttons
- **What it looks like:** `<button><CloseIcon /></button>` announced by screen readers simply as `"button"`.
- **Why it harms the design:** Fails basic WCAG 4.1.2 Name, Role, Value.
- **What to do instead:** Add explicit `aria-label="Close inspection panel"` and `aria-hidden="true"` on decorative SVGs.
- **Legitimate exception:** None.

### 485. No Keyboard Focus Trap or Return Focus on Open Modals/Drawers
- **What it looks like:** Opening an approval confirmation modal while `Tab` continues tabbing invisibly through background table rows.
- **Why it harms the design:** Disorienting for keyboard-only users.
- **What to do instead:** Move focus into the dialog on open (`role="dialog" aria-modal="true"`), trap/manage focus while open, and restore focus to the trigger button on close.
- **Legitimate exception:** Non-modal inline expandable table rows.

### 486. Colour Alone Conveying Security Decisions (`ALLOW` / `BLOCK` / `REQUIRE_APPROVAL`)
- **What it looks like:** Colour-coded dots or row borders without explicit text labels.
- **Why it harms the design:** Fails WCAG 1.4.1 (Use of Color) for colour-blind operators.
- **What to do instead:** Always pair colour with explicit text (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`).
- **Legitimate exception:** None.

### 487. Skipped Heading Levels (`<h1>` Directly to `<h4>`)
- **What it looks like:** Choosing heading tags by default browser font size instead of document outline hierarchy.
- **Why it harms the design:** Breaks screen-reader landmark navigation.
- **What to do instead:** Use sequential semantic headings (`<h1>` page title → `<h2>` major sections → `<h3>` subsections) styled via CSS classes.
- **Legitimate exception:** None.

### 488. Missing Landmarks (`<header>`, `<nav>`, `<main>`)
- **What it looks like:** Entire app wrapped in nested anonymous `<div>`s.
- **Why it harms the design:** Prevents assistive tech from jumping directly to `<main>` content.
- **What to do instead:** Structure the shell with semantic `<header>`, `<nav aria-label="Primary">`, and `<main>`.
- **Legitimate exception:** None.

### 489. Missing `aria-live="polite"` on Dynamic Status/Error Announcements
- **What it looks like:** Approval confirmation or error banner appears visually without notifying screen readers.
- **Why it harms the design:** Blind/low-vision operators don't know if their `Approve` action succeeded.
- **What to do instead:** Apply `role="status" aria-live="polite"` to confirmation banners and `role="alert"` to error banners.
- **Legitimate exception:** None.

### 490. Fixed Pixel Font Sizes Blocking User Browser Zoom (`px` Locking Line-Height)
- **What it looks like:** Fixed `height: 36px; overflow: hidden;` containers clipping text when zoomed to 200%.
- **Why it harms the design:** Fails WCAG 1.4.4 (Resize Text).
- **What to do instead:** Use `min-height` instead of fixed `height` on cards/rows and allow containers to grow smoothly with `rem` typography.
- **Legitimate exception:** Fixed-size icons (`16px`, `20px`).

### 491. Disabling Pinch-to-Zoom (`user-scalable=no` in `<meta name="viewport">`)
- **What it looks like:** `<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no" />`.
- **Why it harms the design:** Directly violates WCAG accessibility guidelines for low-vision mobile/tablet users.
- **What to do instead:** Keep standard `<meta name="viewport" content="width=device-width, initial-scale=1.0" />` (verified in `frontend/index.html`).
- **Legitimate exception:** None.

### 492. Hover-Only Actions Completely Inaccessible on Touch or Keyboard
- **What it looks like:** Hiding the `Inspect` or `Approve` button via `opacity: 0` until `:hover`.
- **Why it harms the design:** Invisible and unreachable for keyboard `Tab` users and tablet/touchscreen reviewers.
- **What to do instead:** Keep primary row actions visibly rendered (or reveal on both `:hover` AND `:focus-within`).
- **Legitimate exception:** Secondary convenience copy icons that also appear on `:focus-within`.

### 493. Unassociated Form Error Messages Missing `aria-describedby` / `aria-invalid`
- **What it looks like:** Red error text below an input that screen readers don't link to the focused field.
- **Why it harms the design:** Screen-reader users don't hear why the field failed.
- **What to do instead:** Connect error text IDs via `aria-describedby` and set `aria-invalid="true"` when invalid.
- **Legitimate exception:** None.

### 494. Table Missing `<th scope="col">` and Accessible Caption/Label
- **What it looks like:** Using `<td>` for headers or omitting `aria-label` / `<caption>` on tables.
- **Why it harms the design:** Screen readers cannot announce column headers while traversing cells.
- **What to do instead:** Always use `<th scope="col">` inside `<thead>` and label each table cleanly via `aria-labelledby` pointing to its section `<h2>`.
- **Legitimate exception:** None.

### 495. Tiny Touch/Click Targets Packed 2px Apart on Mobile
- **What it looks like:** `Approve` and `Reject` buttons touching at `24px` height on narrow screens.
- **Why it harms the design:** High risk of accidentally approving a payment when trying to reject it.
- **What to do instead:** Maintain ≥`8px` gap and ≥`36px` height (`44px` on touch media queries) between opposing actions.
- **Legitimate exception:** None.

### 496. Side Drawer Occupying 480px Fixed Width Overflowing 375px Mobile Screens
- **What it looks like:** `width: 480px` without `max-width: 100vw` pushing the close button off-screen on phones.
- **Why it harms the design:** Traps mobile users inside an unclosable drawer.
- **What to do instead:** Always set `width: min(480px, 100vw)` on slide-over drawers and modals.
- **Legitimate exception:** None.

### 497. Missing `lang="en"` Attribute or Generic `"Vite + React + TS"` Document `<title>`
- **What it looks like:** Browser tab still saying `Vite + React + TS` during hackathon judging.
- **Why it harms the design:** Looks unfinished and harms screen-reader language pronunciation.
- **What to do instead:** Keep `<html lang="en">` and descriptive `<title>LATCH — AI Security Gateway</title>` (verified in `frontend/index.html`).
- **Legitimate exception:** None.

### 498. Decorative Icons Announced as Garbage by Screen Readers
- **What it looks like:** Inline SVGs without `aria-hidden="true"` next to text labels causing redundant announcements.
- **Why it harms the design:** Creates verbose screen-reader noise.
- **What to do instead:** Set `aria-hidden="true" focusable="false"` on every decorative SVG paired with visible text.
- **Legitimate exception:** Standalone meaningful SVGs (like the LATCH logo) given an explicit `role="img" aria-label="LATCH"`.

### 499. Positive `tabIndex` Values (`tabIndex={3}`) Breaking Natural DOM Focus Order
- **What it looks like:** Manually juggling `tabIndex="1"`, `tabIndex="2"` across buttons.
- **Why it harms the design:** Creates chaotic keyboard jump order whenever components re-render.
- **What to do instead:** Rely strictly on natural DOM order (`tabIndex={0}` only for custom focusable widgets, `-1` for programmatic focus targets).
- **Legitimate exception:** None.

### 500. Relying Exclusively on Mouse Tooltips for Critical Security Explanations
- **What it looks like:** Putting the full policy block reason (`Access to confidential file 'api_keys.env'...`) only inside a mouse-hover tooltip.
- **Why it harms the design:** Unreadable on touch devices, keyboard navigation, and static projector demos.
- **What to do instead:** Display the full policy `reason` visibly in the table/detail drawer so every user and judge can read it without hovering.
- **Legitimate exception:** Optional supplementary abbreviation hints (e.g., full UTC ISO timestamp on hover when readable UTC time is already visible).
