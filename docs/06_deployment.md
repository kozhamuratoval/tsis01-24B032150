# Deployment and launch

## Hosting platforms (all must use HTTPS)
- InfinityFree (free hosting, free subdomain) — HTTPS via free SSL certificate.
- GitHub (source repository) — https://github.com/kozhamuratoval/tsis01-24B032150

## Public URL
https://24b032150.gt.tc/ (InfinityFree free subdomain)

## Release tag
`v1.0` (GitHub release). The full 40-character commit SHA of v1.0 is given in the submission form — a commit cannot contain its own hash.

## Launch date
2026-12-06

## Screenshots
- Desktop, deployed site: `docs/evidence/deployed_kk.png`, `deployed_ru.png`, `deployed_en.png` (2026-12-06, macOS browser)
- Mobile, deployed site: `docs/evidence/deployed_mobile_en.png`, `deployed_mobile_ru.png` (2026-12-06, iPhone)

## Checks on hosted site
- 2026-12-06: deployed site opened and switched KK / RU / EN on desktop — text, header and navigation change correctly (test T-15, PASS).
- Automated script could not be run against the hosted site from the AI's cloud workspace (outbound network blocked there, and InfinityFree serves a JavaScript browser check to bots), so hosted checks were done manually in a real browser.
- 2026-12-06: mobile check on iPhone (T-16, PASS), test with another person on iPhone 15 Pro (T-17, PASS), HTTPS without warnings (T-18, PASS). Menu links and LinkedIn link checked by hand.
- Site re-uploaded after fixes: faculty name (D-02), cache-busting (D-03), refactoring (exchange-05, assets `?v=3`).

## Hosting limitations
- InfinityFree free plan: limited daily hits / CPU, possible short downtime; new SSL certificate can take time to activate.
- InfinityFree serves a JavaScript browser check to automated clients; simple bots/fetchers cannot read the site (observed 2026-12-06).
