# Hackathon playbook — build *your* app (like ثلاجتي did)

A short guide for a friend entering the same hackathon (**نمكين**).  
You do **not** need to clone ثلاجتي’s idea. Copy the **process**, not the fridge recipes.

This repo is one example: Arabic RTL web app, fridge → recipes, random dinner, add-your-recipe, brand hub, wireframes. Use it as a reference for structure and speed — invent your own problem.

---

## 0. What you’re aiming for

| Deliverable | What “done” looks like |
|-------------|------------------------|
| **Idea** | One problem, one user, one sentence solution |
| **MVP wireframes** | Black/white screens of the main flows only |
| **Brand + product** | Simple identity guide + a working app that matches it |
| **Demo** | Something a judge can click in under 2 minutes |

Thalajati’s task notes (Arabic, for this specific product): [`docs/hackathon-tasks.md`](docs/hackathon-tasks.md)  
Full product spec (only if you want to study this app): [`README.md`](README.md)

---

## 1. Pick an idea (not ثلاجتي)

Answer these before you open an editor:

1. **Who** is stuck or annoyed every week?
2. **What** do they do today that wastes time or money?
3. **What one decision** can an app make faster for them?
4. **Why now?** (daily pain > “cool tech”)

**Good shape:** *“For [person], when [situation], the app [one clear action], so they get [result].”*

Examples of *different* ideas that fit the same hackathon shape:

- Closet → outfit from what you already own  
- Pantry/medicine cabinet → “what expires this week”  
- Student notes → study plan for tomorrow’s quiz  
- Family chores → fair weekly board  
- Local errands → one-stop checklist by neighborhood  

Rule: **one core loop**. Secondary features wait until the loop works.

---

## 2. Cut an MVP you can finish

Steal this pattern from ثلاجتي (rename the screens for your idea):

| Screen | Job |
|--------|-----|
| **Home** | Brand + 1–2 clear CTAs (decision first) |
| **Input** | Short wizard / form (2–3 steps max) |
| **Result** | Show the answer + next action (list, tip, share) |
| **Optional path** | One “surprise me” or secondary flow |
| **Contribute** (optional) | User adds content that feeds the same engine |

Out of scope for a hackathon (unless you finish early): accounts, payments, native apps, heavy AI models, admin panels.

Wireframes first in **black & white only** — see [`docs/wireframes/`](docs/wireframes/index.html) as a template for layout density, not for copying fridge UI.

---

## 3. Stack that ships in a weekend

What this project used — good default if you’re not already locked into React/Flutter:

| Layer | Choice | Why |
|-------|--------|-----|
| UI | Plain **HTML / CSS / JS** | No build step; open in browser |
| Language | Arabic **RTL** (`lang="ar" dir="rtl"`) if your users are Arabic |
| Data | JS arrays / JSON in the repo | Fast to edit with AI |
| Persistence | `localStorage` for session / prefs | No backend for v1 |
| Cloud (optional) | **Supabase** free tier + one table | Shared user-submitted rows without login |
| Host | GitHub Pages / Netlify / any static host | Drag folder or push |

You can use React/Vue/Flutter if you already know them — just **don’t learn a new framework mid-hackathon**.

---

## 4. Code with AI — use **Cursor**

This project was built in **[Cursor](https://cursor.com)** (AI-first code editor). That’s the tool your friend should use.

### Setup
1. Install Cursor → open your empty project folder.
2. Create a short `NOTES.md` with your idea sentence, MVP screens, and “out of scope”.
3. Work in **Agent** (or Chat) with the files open / `@`-mentioned.

### Prompting that works
Be specific. Paste constraints. Ask for **small slices**.

**Day 1 — structure**
> Create a mobile-first Arabic RTL static site: `index.html`, `flow.html`, `results.html`, one `css/styles.css`. Home has brand name + two CTAs. No frameworks. Keep copy short and everyday Saudi/Gulf Arabic.

**Day 1 — logic**
> Add `js/data.js` with 15 sample items and `js/match.js` that scores by overlap with user choices. Save the session to `localStorage` under key `myapp.session`.

**Day 2 — polish**
> Match colors from our brand tokens in `css/styles.css`. One card layout reused on results and random. ~300ms fade when swapping items. No purple AI-default theme — use our palette.

**When stuck**
> Here’s the bug (paste console error). Don’t rewrite the whole app — fix only `results.js` and explain what changed in one sentence.

### Habits
- One feature per chat thread when possible  
- Ask AI to **read existing files** before inventing new patterns  
- After each working step: refresh the browser yourself  
- Never paste **secret** API keys (Supabase *anon/publishable* is OK in frontend; service role is not)  
- Commit / zip often so you don’t lose a good version  

Other AIs (ChatGPT, Claude web, Copilot) can help with copy or SQL — for **editing the real project files**, Cursor is the main driver.

---

## 5. Suggested timeline (3 days)

### Day 1 — Idea + skeleton
- [ ] Write the one-sentence idea + who it’s for  
- [ ] List 3–5 screens max  
- [ ] Black/white HTML wireframes (or paper → photos)  
- [ ] Empty working pages + navigation with Cursor  
- [ ] Fake data that looks real enough for a demo  

### Day 2 — Core loop + brand
- [ ] Make the main path work end-to-end  
- [ ] Pick 3–4 colors + 1–2 fonts; put them in CSS variables  
- [ ] Apply brand to the live app  
- [ ] Optional: Brand Hub page (`brand/index.html` style — see this repo)  
- [ ] Optional: one Supabase table if you need shared writes  

### Day 3 — Demo armor
- [ ] Empty states, one happy path with great sample data  
- [ ] Mobile check (phone or DevTools)  
- [ ] 90-second demo script: problem → tap → wow → optional  
- [ ] README for *your* product (what it does, how to open it)  
- [ ] Backup: screen recording if Wi‑Fi dies  

---

## 6. Brand without overthinking

From the نمكين flow (and this repo’s [`brand/`](brand/index.html)):

1. **Story** — calm helper tone, not corporate  
2. **Colors** — background, text, primary, one accent  
3. **Type** — readable Arabic web fonts (this app used Cairo + IBM Plex Sans Arabic)  
4. **Logo** — wordmark + one simple icon (SVG is enough)  
5. **UI kit** — primary button, chips, one card shape  
6. **Screens** — show B/W wireframes **then** colored product  

Avoid: random purple gradients, five fonts, emoji soup, dashboard clutter on the home page.

---

## 7. Demo checklist

- [ ] Home explains itself in 5 seconds  
- [ ] One path works without explaining code  
- [ ] Results feel “smart” even if rules are simple  
- [ ] Looks intentional on a phone  
- [ ] You can say the problem in one breath  
- [ ] Link or folder opens without `npm install` drama (if you stayed static)  

---

## 8. How to learn from *this* repo (optional)

If you open ثلاجتي to steal patterns (not the idea):

| Look at | Steal this |
|---------|------------|
| `index.html` | Decision-first home, not a dashboard |
| `fridge.html` + `js/fridge.js` | 3-step wizard + early “show results” |
| `js/recipes.js` | Local catalog + simple matching rules |
| `js/storage.js` | Session / prefs in `localStorage` |
| `add-recipe.html` + Supabase | Optional user content without accounts |
| `docs/wireframes/` | B/W MVP before color |
| `brand/` | Identity site + app sharing the same tokens |

Run it: open `index.html` in a browser. No install.

---

## 9. One-page reminder

```
Problem → one user → one decision loop
Wireframes B/W → tiny stack → Cursor in small prompts
Brand tokens → paint the working app
Demo path rehearsed → ship
```

Good luck — make *your* problem obvious, and let Cursor handle the boilerplate while you stay the product brain.
