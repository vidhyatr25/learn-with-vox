# Deploy to GitHub Pages (vidhyatr25)

Your site is a static folder, so GitHub Pages hosts it for free. Two ways —
pick **A** (web, no terminal) or **B** (git commands).

Final URL will be: **https://vidhyatr25.github.io/learn-with-vox/**

---

## Option A — GitHub website (easiest, no terminal)

1. Go to https://github.com/new
   - Repository name: **learn-with-vox**
   - Public · **Create repository**
2. On the new repo page, click **uploading an existing file**.
3. Open the `vox` folder on your computer, select **everything inside it**
   (index.html, assets/, systemdesign/, .nojekyll, etc.) and drag it into the
   upload box. Wait for it to finish, then **Commit changes**.
   ⚠️ Upload the *contents* of `vox`, not the `vox` folder itself — `index.html`
   must sit at the repo root.
4. Go to **Settings → Pages** (left sidebar).
5. Under *Build and deployment* → *Source*, choose **Deploy from a branch**.
   Branch = **main**, folder = **/ (root)** → **Save**.
6. Wait ~1 minute, refresh. The URL appears at the top of that Pages screen:
   **https://vidhyatr25.github.io/learn-with-vox/**

---

## Option B — Terminal (git)

From inside the `vox` folder:

```bash
cd vox
git init
git add .
git commit -m "Learn with Vox — initial site"
git branch -M main
git remote add origin https://github.com/vidhyatr25/learn-with-vox.git
git push -u origin main
```

Then create the repo first at https://github.com/new (name it `learn-with-vox`,
public), and after pushing, enable **Settings → Pages → Deploy from branch →
main → /(root)**.

---

## Notes
- `.nojekyll` is already included — it stops GitHub from mangling folders that
  start with `_` and makes everything serve as-is. Don't delete it.
- All links in the site are **relative** (`assets/...`, `../assets/...`,
  `diagrams/...`), so they work under the `/learn-with-vox/` subpath with no
  changes.
- To update later: change files locally and re-upload (A) or
  `git add . && git commit -m "update" && git push` (B). Pages redeploys
  automatically in ~1 min.
- Want a custom domain (e.g. learnwithvox.com)? Add it under Settings → Pages →
  Custom domain, then point a CNAME at `vidhyatr25.github.io`.
