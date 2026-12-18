#!/usr/bin/env python3
"""Write the eight Vā pages with relative asset paths."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://socialhealthsystems.com/"
NAV = [
    ("what-is-va/", "What Vā Is", "what"),
    ("foundations/", "Five Foundations", "foundations"),
    ("certification/", "Certification", "certification"),
    ("how-we-start/", "How We Start", "start"),
    ("schools-and-healthcare/", "Schools & Healthcare", "schools"),
    ("about/", "About", "about"),
]


def link(prefix, slug):
    if slug == "":
        return f"{prefix}index.html"
    return f"{prefix}{slug}"


def chrome(prefix, current):
    items = []
    for slug, label, key in NAV:
        current_attr = ' aria-current="page"' if key == current else ""
        items.append(f'<a class="nav-link" href="{link(prefix, slug)}"{current_attr}>{label}</a>')
    links = "\n      ".join(items)
    book = link(prefix, "book/")
    home = link(prefix, "")
    badge = f"{prefix}assets/settled-badge.png"
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-accent" aria-hidden="true"></div>
  <div class="header-inner wrap">
    <a class="brand" href="{home}">
      <img class="brand-badge" src="{badge}" width="800" height="800" alt="">
      <span class="brand-text">
        <span class="brand-va">Vā</span>
        <span class="brand-by">by Social Health Systems</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
      <span></span><span></span><span></span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      {links}
      <a class="btn btn-primary nav-cta" href="{book}">Book a Free Discovery Call</a>
    </nav>
  </div>
</header>"""


def footer(prefix):
    home = link(prefix, "")
    badge = f"{prefix}assets/settled-badge.png"
    links = "\n        ".join(
        f'<a href="{link(prefix, slug)}">{label}</a>' for slug, label, _key in NAV
    )
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="footer-brand" href="{home}">
          <img class="brand-badge" src="{badge}" width="800" height="800" alt="" loading="lazy">
          <span class="brand-text">
            <span class="brand-va">Vā</span>
            <span class="brand-by">by Social Health Systems</span>
          </span>
        </a>
        <p>Connection creates innovation.</p>
        <p><a href="mailto:info@socialhealthsystems.com">info@socialhealthsystems.com</a></p>
      </div>
      <nav class="footer-links" aria-label="Footer">
        {links}
      </nav>
      <div class="footer-links">
        <a class="btn btn-primary" href="{link(prefix, "book/")}">Book a Free Discovery Call</a>
        <a href="{link(prefix, "schools-and-healthcare/")}">Schools &amp; Healthcare</a>
      </div>
    </div>
    <p class="footer-meta">© 2026 Social Health Systems. Connection Before Concern™, Statements Before Questions™, Permission to Come Aboard™, Social Cardio™, Relational and Emotional Safety + Fluency™, and Connection Currency™ are trademarks of Social Health Systems.</p>
  </div>
</footer>
<script src="{prefix}assets/analytics-config.js"></script>
<script src="{prefix}assets/ai-agent-config.js"></script>
<script src="{prefix}assets/booking-config.js"></script>
<script src="{prefix}assets/va-site.js"></script>"""


def head(prefix, title, description, canonical, json_ld=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#FFFFFF">
<meta name="color-scheme" content="light">
<meta name="robots" content="index, follow">
<meta name="apple-mobile-web-app-title" content="Vā">
<link rel="icon" href="{prefix}assets/va-navy-square-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}assets/va-navy-square-180.png" sizes="180x180">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vā by Social Health Systems">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://socialhealthsystems.com/assets/va-navy-circle-512.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="512">
<meta property="og:image:height" content="512">
<meta property="og:image:alt" content="Vā by Social Health Systems">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="https://socialhealthsystems.com/assets/va-navy-circle-512.png">
<meta name="twitter:image:alt" content="Vā by Social Health Systems">
<meta name="shs-booking-webhook" content="">
{json_ld}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/brand-tokens.css">
<link rel="stylesheet" href="{prefix}assets/va-site.css">
</head>
<body>"""


JSON_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "name": "Social Health Systems",
      "alternateName": "SHs",
      "url": "https://socialhealthsystems.com/",
      "logo": "https://socialhealthsystems.com/assets/va-navy-circle-512.png",
      "image": "https://socialhealthsystems.com/assets/settled-badge.png",
      "email": "info@socialhealthsystems.com",
      "description": "Social Health Systems is an IP company delivering Vā, the behavioral layer that turns organizational change into lasting trust, alignment, and innovation.",
      "brand": { "@type": "Brand", "name": "Vā", "slogan": "Connection creates innovation" }
    },
    {
      "@type": "WebSite",
      "name": "Vā by Social Health Systems",
      "url": "https://socialhealthsystems.com/",
      "publisher": { "@type": "Organization", "name": "Social Health Systems" }
    }
  ]
}
</script>
"""

FORM = """<div class="form-card">
  <form id="discovery-form" novalidate>
    <div class="hp" aria-hidden="true">
      <label for="company-fax">Fax</label>
      <input id="company-fax" name="company_fax" type="text" tabindex="-1" autocomplete="off">
    </div>
    <p class="form-alert" id="form-alert" hidden></p>
    <div class="form-grid">
      <div class="field"><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name" required maxlength="120" aria-describedby="name-error"><p class="field-error" id="name-error" hidden></p></div>
      <div class="field"><label for="work-email">Work Email</label><input id="work-email" name="workEmail" type="email" autocomplete="email" inputmode="email" required maxlength="160" spellcheck="false" aria-describedby="work-email-error"><p class="field-error" id="work-email-error" hidden></p></div>
      <div class="field"><label for="organization">Organization</label><input id="organization" name="organization" type="text" autocomplete="organization" required maxlength="160" aria-describedby="organization-error"><p class="field-error" id="organization-error" hidden></p></div>
      <div class="field"><label for="sector">Sector</label><select id="sector" name="sector" required aria-describedby="sector-error"><option value="">Select a sector</option><option>Corporate</option><option>School</option><option>Healthcare</option><option>Other</option></select><p class="field-error" id="sector-error" hidden></p></div>
      <div class="field"><label for="team-size">Team Size</label><select id="team-size" name="teamSize" required aria-describedby="team-size-error"><option value="">Select a team size</option><option>1–15</option><option>16–50</option><option>51–200</option><option>201–1,000</option><option>1,000+</option></select><p class="field-error" id="team-size-error" hidden></p></div>
      <div class="field"><label for="preferred-times">Preferred Days/Times</label><input id="preferred-times" name="preferredDaysTimes" type="text" required maxlength="200" placeholder="Tuesday mornings, Thursday after 2" aria-describedby="preferred-times-error"><p class="field-error" id="preferred-times-error" hidden></p></div>
      <div class="field field-full"><label for="message">Message</label><textarea id="message" name="message" maxlength="2000" aria-describedby="message-error"></textarea><p class="field-error" id="message-error" hidden></p></div>
    </div>
    <div class="form-actions">
      <button class="btn btn-primary" type="submit">Book a Free 30-Minute Discovery Call</button>
      <a class="btn btn-secondary" id="form-fallback" hidden href="mailto:info@socialhealthsystems.com">Email this request</a>
    </div>
    <p class="form-note">We reply by email to set a time for the free 30-minute discovery call. You can also write <a href="mailto:info@socialhealthsystems.com">info@socialhealthsystems.com</a>.</p>
  </form>
  <div class="confirmation" id="form-confirmation" tabindex="-1" hidden>
    <h3 id="confirmation-title">Your free discovery call request is in.</h3>
    <p id="confirmation-copy"></p>
    <dl class="summary">
      <div><dt>Name</dt><dd id="summary-name"></dd></div>
      <div><dt>Work Email</dt><dd id="summary-email"></dd></div>
      <div><dt>Organization</dt><dd id="summary-organization"></dd></div>
      <div><dt>Sector</dt><dd id="summary-sector"></dd></div>
      <div><dt>Team Size</dt><dd id="summary-team"></dd></div>
      <div><dt>Preferred Days/Times</dt><dd id="summary-times"></dd></div>
      <div><dt>Message</dt><dd id="summary-message"></dd></div>
    </dl>
    <p id="confirmation-next"></p>
    <div class="form-actions">
      <a class="btn btn-primary" id="confirmation-email" href="mailto:info@socialhealthsystems.com">Email this request</a>
      <button class="btn btn-secondary" id="confirmation-reset" type="button">Submit another request</button>
    </div>
  </div>
  <noscript><p>Email <a href="mailto:info@socialhealthsystems.com">info@socialhealthsystems.com</a> to book a free 30-minute discovery call.</p></noscript>
</div>"""


def cause_cards():
    return """<div class="cause-grid">
        <article class="cause-card">
          <h3>When relationships go untended (Cause → Effect)</h3>
          <p>Neglect, broken trust, disrespect, or unresolved conflict bruise or break the Vā—creating <strong>real danger and harm</strong> as safety, alignment, and performance erode and change initiatives stall.</p>
        </article>
        <article class="cause-card">
          <h3>When the Vā is actively tended and repaired (Cause → Effect)</h3>
          <p>Daily care through Vā's behavioral tools—and active repair and reconciliation when trust is strained—restores balance, builds Connection Currency™, and unlocks <strong>trust, alignment, and innovation</strong>.</p>
        </article>
      </div>"""


def practices():
    return """<div class="tend-grid">
        <article><h3>Respect and humility</h3></article>
        <article><h3>Reciprocity and duty</h3></article>
        <article><h3>Harmony and balance</h3><p>In how you speak, act, and carry yourself.</p></article>
      </div>"""


def home(prefix):
    badge = f"{prefix}assets/settled-badge.png"
    return f"""<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <p class="kicker">Vā by Social Health Systems · Behavioral Layer for Change Management</p>
        <h1 id="hero-title">We help companies get better at being human together.</h1>
        <p class="lede">Social Health Systems is an IP company delivering <strong>Vā</strong>—the behavioral layer that turns organizational change into lasting trust, alignment, and innovation. <strong>Connection creates innovation.</strong></p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{link(prefix, "book/")}">Book a Free 30-Minute Discovery Call</a>
          <a class="btn btn-secondary" href="{link(prefix, "foundations/")}">Explore the Five Foundations</a>
        </div>
      </div>
      <aside class="hero-panel" aria-label="Vā Certified voyage preview">
        <img class="hero-badge" src="{badge}" width="800" height="800" alt="Vā Certified emblem: a Polynesian outrigger canoe." fetchpriority="high">
        <ol class="tier-preview">
          <li><span class="swatch swatch-crew" aria-hidden="true"></span><span><strong>Crew</strong><span class="tier-role">Frontline &amp; team baseline</span></span></li>
          <li><span class="swatch swatch-voyager" aria-hidden="true"></span><span><strong>Voyager</strong><span class="tier-role">Applied team practice &amp; peer leadership</span></span></li>
          <li><span class="swatch swatch-navigator" aria-hidden="true"></span><span><strong>Navigator</strong><span class="tier-role">Cross-team alignment &amp; department leadership</span></span></li>
          <li><span class="swatch swatch-wayfinder" aria-hidden="true"></span><span><strong>Wayfinder</strong><span class="tier-role">Internal facilitator licensed to scale Vā</span></span></li>
          <li><span class="swatch swatch-master" aria-hidden="true"></span><span><strong>Master Wayfinder</strong><span class="tier-role">Executive &amp; enterprise mastery</span><span class="invite">Invitation Only</span></span></li>
        </ol>
      </aside>
    </div>
  </section>
  <section class="section centerpiece" id="what-va-is">
    <div class="wrap">
      <div class="centerpiece-top">
        <div>
          <p class="kicker">Behavioral layer</p>
          <h2>What Vā Is</h2>
        </div>
        <p class="definition">Vā is a Polynesian concept: the living relational space between people. Rather than lines drawn between two people, Vā treats that space as a living thing that must be actively maintained. <a href="{link(prefix, "what-is-va/")}">Read the full account of Vā</a>.</p>
      </div>
      {practices()}
      {cause_cards()}
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <p class="kicker">Umbrella principle</p>
      <h2>Connection Currency™</h2>
      <p class="section-intro">Every interaction either deposits into or withdraws from trust and relational capacity. The five foundations are how a team makes those deposits on purpose.</p>
      <div class="preview-grid">
        <a class="preview-card" href="{link(prefix, "foundations/")}#connection-before-concern"><h3>Connection Before Concern™</h3><p>Warmth and trust before the hard conversation.</p></a>
        <a class="preview-card" href="{link(prefix, "foundations/")}#statements-before-questions"><h3>Statements Before Questions™</h3><p>Lead with a statement before any question.</p></a>
        <a class="preview-card" href="{link(prefix, "foundations/")}#permission-to-come-aboard"><h3>Permission to Come Aboard™</h3><p>Ask permission, then make the Control Flip.</p></a>
        <a class="preview-card" href="{link(prefix, "foundations/")}#social-cardio"><h3>Social Cardio™</h3><p>Small daily reps before the stakes rise.</p></a>
        <a class="preview-card" href="{link(prefix, "foundations/")}#resf"><h3>RESF</h3><p>Relational and Emotional Safety + Fluency™.</p></a>
        <a class="preview-card" href="{link(prefix, "foundations/")}"><h3>All five foundations</h3><p>The behavioral layer teams learn and repeat.</p></a>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <p class="kicker">Certification</p>
      <h2>Vā Certified</h2>
      <p class="section-intro">A 5-tier voyage. Master Wayfinder is invitation only.</p>
      <div class="tiers">
        <article class="tier-card crew"><p class="tier-level">01 · White</p><h3>Crew</h3><p>Frontline &amp; team baseline.</p></article>
        <article class="tier-card voyager"><p class="tier-level">02 · Blue</p><h3>Voyager</h3><p>Applied team practice &amp; peer leadership.</p></article>
        <article class="tier-card navigator"><p class="tier-level">03 · Purple</p><h3>Navigator</h3><p>Cross-team alignment &amp; department leadership.</p></article>
        <article class="tier-card wayfinder"><p class="tier-level">04 · Brown</p><h3>Wayfinder</h3><p>Licensed internal facilitator.</p></article>
        <article class="tier-card master"><p class="tier-level">05 · Black</p><h3>Master Wayfinder</h3><p>Executive &amp; enterprise mastery.</p><span class="invite">Invitation Only</span></article>
      </div>
      <p class="section-intro"><a href="{link(prefix, "certification/")}">See the full Vā Certified ladder</a></p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <p class="kicker">Four steps</p>
      <h2>How We Start</h2>
      <ol class="steps">
        <li class="step step-free"><span class="step-no">Step 1</span><h3>Free 30-Minute Discovery Call</h3><p>Assess goals, team context, and fit.</p></li>
        <li class="step"><span class="step-no">Step 2</span><h3>Paid Live Crew Pilot</h3><p>20–30 people, 3–4 hours, baseline + 30-day check-in.</p></li>
        <li class="step"><span class="step-no">Step 3</span><h3>Expand to Voyager &amp; Navigator</h3><p>Build momentum across leaders and departments.</p></li>
        <li class="step"><span class="step-no">Step 4</span><h3>License Internal Wayfinders</h3><p>Embed lasting internal capability.</p></li>
      </ol>
      <p class="section-intro"><a href="{link(prefix, "how-we-start/")}">Read the full entry path</a></p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <p class="kicker">Where Vā Works</p>
      <h2>Schools &amp; Healthcare</h2>
      <p class="section-intro">The same behavioral layer serves corporate teams, schools, districts, and healthcare organizations. It starts with a free 30-minute discovery call.</p>
      <p><a class="btn btn-secondary" href="{link(prefix, "schools-and-healthcare/")}">Schools &amp; Healthcare</a></p>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <h2>Book a Free 30-Minute Discovery Call</h2>
      <p class="section-intro">Tell us about your team. We use the call to assess goals, context, and fit.</p>
      <p><a class="btn btn-primary" href="{link(prefix, "book/")}">Book a Free Discovery Call</a></p>
    </div>
  </section>
</main>"""


def what(prefix):
    return f"""<main id="main">
  <section class="page-hero"><div class="wrap">
    <p class="kicker">Behavioral layer</p>
    <h1>What Vā Is</h1>
    <p class="lede">Vā is a Polynesian concept: the living relational space between people—the space that connects us, holds trust, and determines whether teams move forward together or pull apart.</p>
  </div></section>
  <section class="section">
    <div class="wrap">
      <p class="definition-follow">Rather than thinking of relationships as lines drawn between two people, Vā treats the space between them as a living thing that must be actively maintained. Social Health Systems delivers Vā as a behavioral layer. It plugs into the change-management frameworks an organization already uses. Vā is an add-on, not a replacement. Connection creates innovation.</p>
      {practices()}
      <div class="stack">
        <article><h2>Respect and humility</h2><p>The space between people stays intact when each person is met without being diminished. Humility keeps the conversation from becoming a contest.</p></article>
        <article><h2>Reciprocity and duty</h2><p>Vā is kept by what people give back to one another. Duty here is relational: you tend the space because the work depends on it.</p></article>
        <article><h2>Harmony and balance</h2><p>Harmony and balance show up in how you speak, act, and carry yourself. The tone of a meeting is part of the space, not a side note.</p></article>
      </div>
      <h2 style="margin-top:48px">Cause → Effect</h2>
      {cause_cards()}
      <aside class="currency" id="connection-currency">
        <p class="kicker">Umbrella principle</p>
        <h2>Connection Currency™</h2>
        <p>Every interaction either deposits into or withdraws from trust and relational capacity. Connection Currency™ is the principle underneath Vā: the running balance of how people treat one another, before any tool or transformation plan. Active repair and reconciliation are how a bruised Vā is restored. The five foundations are how a team makes deposits on purpose, before and during high-stakes change.</p>
      </aside>
    </div>
  </section>
</main>"""


def foundations(prefix):
    return f"""<main id="main">
  <section class="page-hero"><div class="wrap">
    <p class="kicker">Five practices</p>
    <h1>The Five Foundations</h1>
    <p class="lede">These are the behaviors inside Vā. Teams learn them, repeat them, and carry them into the work they already run. Connection creates innovation when the practices become ordinary.</p>
  </div></section>
  <section class="section"><div class="wrap stack">
    <article id="connection-before-concern">
      <p class="foundation-index">01</p>
      <h2>Connection Before Concern™</h2>
      <p>Build relational warmth and trust before raising concerns, feedback, or hard conversations.</p>
    </article>
    <article id="statements-before-questions">
      <p class="foundation-index">02</p>
      <h2>Statements Before Questions™</h2>
      <p>Lead every tool and conversation with a statement—an observation, an appreciation, or an acknowledgment—before asking a question. Never open with only a question.</p>
    </article>
    <article id="permission-to-come-aboard">
      <p class="foundation-index">03</p>
      <h2>Permission to Come Aboard™</h2>
      <p>Permission to Come Aboard™ follows right after Statements Before Questions™. Once statements warm the person up and establish you as an ally, ask "Hey, would you mind if I ask you a question?" Add reassurance of intent, and acknowledge the elephant in the room, when trust is frayed or the person is triggered.</p>
      <div class="control-flip">
        <h3>The Control Flip</h3>
        <p>Most brains are wired from childhood, home, and work to hear questions as traps, criticism, or control. Asking permission hands agency back, lowers defensiveness, builds Connection Currency™, and creates trust and better innovation.</p>
      </div>
    </article>
    <article id="social-cardio">
      <p class="foundation-index">04</p>
      <h2>Social Cardio™</h2>
      <p>Small, repeatable daily relational reps that build trust and communication stamina before high-stakes moments arrive.</p>
    </article>
    <article id="resf">
      <p class="foundation-index">05</p>
      <h2>Relational and Emotional Safety + Fluency™ (RESF)</h2>
      <p>RESF is practical fluency in reading relational tension, keeping teams psychologically safe, and communicating clearly under pressure.</p>
    </article>
  </div></section>
</main>"""


def certification(prefix):
    badge = f"{prefix}assets/settled-badge.png"
    return f"""<main id="main">
  <section class="page-hero"><div class="wrap cert-head">
    <img class="cert-badge" src="{badge}" width="800" height="800" alt="Vā Certified emblem.">
    <div>
      <p class="kicker">Certification</p>
      <h1>Vā Certified</h1>
      <p class="lede">A 5-tier voyage certification ladder. People move from a shared baseline to internal facilitators who can scale Vā inside the organization. Master Wayfinder is invitation only.</p>
    </div>
  </div></section>
  <section class="section"><div class="wrap">
    <div class="tiers">
      <article class="tier-card crew"><img class="tier-mini" src="{badge}" width="800" height="800" alt="" loading="lazy"><p class="tier-level">01 · White</p><h2>Crew</h2><p>Frontline &amp; team baseline. The shared starting practice for the people who do the work together.</p></article>
      <article class="tier-card voyager"><img class="tier-mini" src="{badge}" width="800" height="800" alt="" loading="lazy"><p class="tier-level">02 · Blue</p><h2>Voyager</h2><p>Applied team practice &amp; peer leadership. The behaviors move from a session into daily work.</p></article>
      <article class="tier-card navigator"><img class="tier-mini" src="{badge}" width="800" height="800" alt="" loading="lazy"><p class="tier-level">03 · Purple</p><h2>Navigator</h2><p>Cross-team alignment &amp; department leadership. Vā holds across the groups that have to move together.</p></article>
      <article class="tier-card wayfinder"><img class="tier-mini" src="{badge}" width="800" height="800" alt="" loading="lazy"><p class="tier-level">04 · Brown</p><h2>Wayfinder</h2><p>Internal certified facilitator licensed to scale Vā inside the organization.</p></article>
      <article class="tier-card master"><img class="tier-mini" src="{badge}" width="800" height="800" alt="" loading="lazy"><p class="tier-level">05 · Black</p><h2>Master Wayfinder</h2><p>Executive &amp; enterprise mastery.</p><span class="invite">Invitation Only</span></article>
    </div>
    <div class="stack">
      <article>
        <h2>How teams progress</h2>
        <p>Teams enter through a free 30-minute discovery call, then a Live Crew Pilot that sets the baseline. Practice expands to Voyager and Navigator as leaders and departments take it up. Wayfinder facilitators are licensed so the organization can keep the work inside. Master Wayfinder stays invitation only.</p>
      </article>
    </div>
  </div></section>
</main>"""


def start(prefix):
    return f"""<main id="main">
  <section class="page-hero"><div class="wrap">
    <p class="kicker">Four steps</p>
    <h1>How We Start</h1>
    <p class="lede">A clear corporate entry path. The only step described as free is the 30-minute discovery call.</p>
  </div></section>
  <section class="section"><div class="wrap">
    <ol class="steps">
      <li class="step step-free"><span class="step-no">Step 1</span><h2>Free 30-Minute Discovery Call</h2><p>Assess goals, team context, and fit. <a href="{link(prefix, "book/")}">Book a Free Discovery Call</a>.</p></li>
      <li class="step"><span class="step-no">Step 2</span><h2>Paid Live Crew Pilot</h2><p>20–30 people, 3–4 hours live, baseline assessment + 30-day check-in.</p></li>
      <li class="step"><span class="step-no">Step 3</span><h2>Expand to Voyager &amp; Navigator</h2><p>Build momentum across leaders and departments.</p></li>
      <li class="step"><span class="step-no">Step 4</span><h2>License Internal Wayfinders</h2><p>Embed lasting internal capability. Wayfinder facilitators are licensed to scale Vā inside the organization.</p></li>
    </ol>
  </div></section>
</main>"""


def schools(prefix):
    return f"""<main id="main">
  <section class="page-hero"><div class="wrap">
    <p class="kicker">Schools &amp; Healthcare</p>
    <h1>Where Vā Works</h1>
    <p class="lede">Social Health Systems brings Vā to schools, districts, and healthcare organizations as a behavioral layer. It starts with the same free 30-minute discovery call used with corporate teams.</p>
  </div></section>
  <section class="section"><div class="wrap stack">
    <article>
      <h2>Schools and districts</h2>
      <p>Vā strengthens relational safety among the adults who lead a school through change. It supports clearer communication under pressure and a shared way to carry a change past the kickoff. Vā sits alongside the frameworks a school already uses. It is an add-on, not a replacement.</p>
    </article>
    <article>
      <h2>Healthcare organizations</h2>
      <p>Clinical and operational teams use Vā when the work is already under pressure. The practice is communication that stays clear, repair when trust is strained, and change execution that does not depend on a single meeting. Retention follows when people can stay in the work together.</p>
    </article>
    <article>
      <h2>The same first step</h2>
      <p>Schools, districts, and healthcare organizations begin with a Free 30-Minute Discovery Call to assess goals, context, and fit. <a href="{link(prefix, "book/")}">Book a Free Discovery Call</a>.</p>
    </article>
  </div></section>
</main>"""


def about(prefix):
    photo = f"{prefix}images/team/"
    return f"""<main id="main">
  <section class="page-hero"><div class="wrap">
    <p class="kicker">The company</p>
    <h1>About Social Health Systems</h1>
    <p class="lede">We help companies get better at being human together. Connection creates innovation.</p>
  </div></section>
  <section class="section"><div class="wrap">
    <p class="section-intro">Social Health Systems is the IP company behind Vā, the behavioral layer for change. These are the people who lead it.</p>
    <h2>Leadership</h2>
    <div class="people">
      <figure class="person"><div class="person-photo"><img src="{photo}team-david-kozlowski.jpg" width="440" height="440" alt="David Kozlowski" loading="lazy"></div><figcaption><span class="person-name">David Kozlowski, LMFT</span><span class="person-role">Chief Executive Officer</span></figcaption></figure>
      <figure class="person"><div class="person-photo"><img src="{photo}team-fred-siaosi.jpg" width="440" height="440" alt="Fred Siaosi" loading="lazy"></div><figcaption><span class="person-name">Fred Siaosi</span><span class="person-role">Chief Operations &amp; Strategy Officer</span></figcaption></figure>
      <figure class="person"><div class="person-photo"><img src="{photo}team-larry-tietjen.jpg" width="440" height="440" alt="Larry Tietjen" loading="lazy"></div><figcaption><span class="person-name">Larry Tietjen</span><span class="person-role">Chief Revenue Officer</span></figcaption></figure>
      <figure class="person"><div class="person-photo"><img src="{photo}team-tanya-hallman.jpg" width="440" height="440" alt="Tanya Hallman" loading="lazy"></div><figcaption><span class="person-name">Tanya Hallman</span><span class="person-role">VP of Marketing and Sales</span></figcaption></figure>
    </div>
  </div></section>
</main>"""


def book(prefix):
    return f"""<main id="main">
  <section class="section"><div class="wrap book-layout">
    <div>
      <p class="kicker">Free</p>
      <h1>Book a Free 30-Minute Discovery Call</h1>
      <p class="section-intro">Tell us about your team. We use the call to assess goals, context, and fit for corporate teams, schools, and healthcare organizations.</p>
      <p class="note">Prefer email? Write <a href="mailto:info@socialhealthsystems.com">info@socialhealthsystems.com</a>.</p>
    </div>
    {FORM}
  </div></section>
</main>"""


PAGES = [
    ("", "home", "Vā by Social Health Systems — We help companies get better at being human together.", "Social Health Systems delivers Vā, the behavioral layer that turns organizational change into lasting trust, alignment, and innovation. Connection creates innovation.", home, JSON_LD),
    ("what-is-va/", "what", "What Vā Is | Vā by Social Health Systems", "Vā is a Polynesian concept: the living relational space between people, maintained through respect, reciprocity, and balance.", what, ""),
    ("foundations/", "foundations", "The Five Foundations | Vā by Social Health Systems", "Connection Before Concern™, Statements Before Questions™, Permission to Come Aboard™, Social Cardio™, and RESF.", foundations, ""),
    ("certification/", "certification", "Vā Certified | Vā by Social Health Systems", "The Vā Certified voyage: Crew, Voyager, Navigator, Wayfinder, and Master Wayfinder.", certification, ""),
    ("how-we-start/", "start", "How We Start | Vā by Social Health Systems", "Start with a free 30-minute discovery call, then a Live Crew Pilot, Voyager and Navigator, and licensed Wayfinders.", start, ""),
    ("schools-and-healthcare/", "schools", "Schools & Healthcare | Vā by Social Health Systems", "Vā for schools, districts, and healthcare organizations. Begin with a free 30-minute discovery call.", schools, ""),
    ("about/", "about", "About | Vā by Social Health Systems", "Social Health Systems helps companies get better at being human together. Connection creates innovation.", about, ""),
    ("book/", "book", "Book a Free 30-Minute Discovery Call | Vā by Social Health Systems", "Book a free 30-minute discovery call with Social Health Systems to assess goals, context, and fit.", book, ""),
]


def main():
    for slug, key, title, description, body_fn, json_ld in PAGES:
        prefix = "" if slug == "" else "../"
        canonical = ORIGIN if slug == "" else ORIGIN + slug
        html = (
            head(prefix, title, description, canonical, json_ld)
            + chrome(prefix, key)
            + body_fn(prefix)
            + footer(prefix)
            + "\n</body>\n</html>\n"
        )
        path = ROOT / "index.html" if slug == "" else ROOT / slug / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
