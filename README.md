# Vā by Social Health Systems

Launch site for **Vā**, the behavioral layer from Social Health Systems (SHs).

Eight static pages share `assets/va-site.css` and `assets/va-site.js`. GitHub Pages publishes the `main` branch to [socialhealthsystems.com](https://socialhealthsystems.com). Review changes on a pull request. Do not merge until that review is finished.

- `/` executive home
- `/what-is-va/`
- `/foundations/`
- `/certification/`
- `/how-we-start/`
- `/schools-and-healthcare/`
- `/about/`
- `/book/`

## Local preview

```bash
python3 -m http.server 8765
```

Open `http://127.0.0.1:8765/`.

## Booking webhook

The discovery-call form posts JSON when a webhook URL is present. No secret is stored in the repo.

Set one of these:

- `configured` in `assets/booking-config.js` (this assigns `window.SHS_BOOKING_WEBHOOK_URL`)
- `window.VITE_BOOKING_WEBHOOK_URL` before the form script loads
- `window.NEXT_PUBLIC_BOOKING_WEBHOOK_URL` before the form script loads
- the `shs-booking-webhook` meta tag in `index.html`

Use an `https` URL. The endpoint must allow this site's origin, or the browser will block the response and the form will offer an email fallback to `info@socialhealthsystems.com`.

If no URL is set, the form still validates and shows a confirmation with that email fallback.

```json
{
  "source": "va-discovery-call",
  "name": "",
  "workEmail": "",
  "organization": "",
  "sector": "Corporate | School | Healthcare | Other",
  "teamSize": "",
  "preferredDaysTimes": "",
  "message": "",
  "submittedAt": "",
  "page": ""
}
```

## Brand

- Headings: Plus Jakarta Sans (600, 700, 800)
- Body and UI: Inter (400, 500, 600, 700)
- Write **Vā** with an uppercase V and a lowercase ā (U+0101), including in headings and buttons
- Tokens: `assets/brand-tokens.css` and `assets/brand-tokens.json`
- Company logo (header and footer): `assets/shs-va-logo-lockup.png`
- Certification badge (hero, certification page, tier cards): `assets/va-canoe-certification-badge.png`, canoe badge with the new Vā in white letters and a green swoosh
- Circular Vā symbol (not the certification badge): `assets/va-circle-badge-onecolor.png`
- Icons (white background): `assets/va-favicon-32.png`, `assets/va-apple-touch-180.png`, `favicon.ico`; link preview: `assets/shs-va-og-image.png`

## Check

```bash
python3 scripts/check_launch.py
node --check assets/site.js
node --check assets/booking-config.js
```

© 2026 Social Health Systems
