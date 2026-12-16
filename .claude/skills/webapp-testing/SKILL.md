---
name: webapp-testing
description: Use when checking that the Novalyx, Aqualyx or Glykéa shop (React/Vite) actually works in a browser before or after a change or deploy: run the site locally with Playwright, click through home → product → cart → checkout, test forms, capture phone and desktop screenshots, collect console errors and broken links.
license: Apache-2.0. Adapted from anthropics/skills (skills/webapp-testing/SKILL.md), © Anthropic. Changes - helper script replaced by inline commands, examples inlined, shop QA checklist added, standalone.
---

# Web App Testing (shop QA)

Test local web apps by writing native **Python Playwright** scripts. Chromium and Playwright are pre-installed: do not run `playwright install`.

## Decision tree

```
Task → Is it a static HTML file?
  ├─ Yes → Read the HTML to find selectors → write the Playwright script (file:// URL)
  │         └─ Fails/incomplete → treat as dynamic
  └─ No (React/Vite app) → Is the dev server running?
        ├─ No → start it (below), then script
        └─ Yes → reconnaissance-then-action:
              1. goto + wait for networkidle
              2. screenshot / inspect DOM
              3. pick selectors from the rendered page
              4. act with those selectors
```

## Start the server (replaces the original helper script)

```bash
npm install            # once, if node_modules is missing
npm run dev -- --port 5173 > /tmp/dev.log 2>&1 &
DEV_PID=$!
for i in $(seq 1 60); do (echo > /dev/tcp/127.0.0.1/5173) 2>/dev/null && break; sleep 1; done
python3 your_test.py
kill $DEV_PID          # stop only the server you started
```

To test the production build (SSR/prerender), use `npm run build && npm run preview -- --port 4173` instead and point the script at port 4173.

## Script skeleton

```python
from playwright.sync_api import sync_playwright

URL = "http://localhost:5173"
logs, failed = [], []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)          # always headless
    for name, vp in {"phone": {"width": 390, "height": 844},
                     "desktop": {"width": 1440, "height": 900}}.items():
        page = browser.new_page(viewport=vp)
        page.on("console", lambda m: logs.append(f"[{m.type}] {m.text}"))
        page.on("pageerror", lambda e: logs.append(f"[pageerror] {e}"))
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.goto(URL)
        page.wait_for_load_state("networkidle")       # CRITICAL before inspecting
        page.screenshot(path=f"home-{name}.png", full_page=True)
        page.close()
    browser.close()

print("\n".join(logs) or "no console messages")
print("failed requests:", failed or "none")
```

## Element discovery (reconnaissance)

```python
buttons = page.locator("button").all()
for i, b in enumerate(buttons):
    print(i, b.inner_text() if b.is_visible() else "[hidden]")
for a in page.locator("a[href]").all()[:20]:
    print(a.inner_text().strip(), "->", a.get_attribute("href"))
for el in page.locator("input, textarea, select").all():
    print(el.get_attribute("name") or el.get_attribute("id") or "[unnamed]",
          el.get_attribute("type") or "text")
```

Prefer descriptive selectors: `page.get_by_role("button", name="Ajouter au panier")`, `text=`, ids, then CSS. Add waits with `page.wait_for_selector()`; use `wait_for_timeout()` only as a last resort.

## Shop QA checklist

Run what fits the change; report each as OK / problème with a screenshot.
1. Home loads on phone and desktop, no console errors, no failed requests (images, fonts, API).
2. Every nav and footer link resolves (no 404); legal pages present (CGV, mentions légales, confidentialité, retours).
3. Product page: real image loads, price and stock visible, variant/quantity works, "Ajouter au panier" updates the cart count.
4. Cart: change quantity, remove item, totals and shipping recalculate correctly.
5. Checkout: reach the payment step with test data only. **Never submit a real payment or a real order**; stop before the final pay button unless a test/sandbox mode is confirmed.
6. Forms (newsletter, contact): empty and invalid input show clear French errors; consent checkbox is unticked by default.
7. Mobile: no horizontal scroll, tap targets usable, sticky bars don't hide the CTA.
8. Brand rules visible where required (e.g. RUO notice on Novalyx product pages).

## Rules

- Test only local servers or the user's own sites; do not load-test or hammer production.
- Never type real customer data, card numbers or passwords into forms; use obvious test values.
- Close the browser and stop only the processes you started.
- Send screenshots the person must see; summarise results in plain French.
