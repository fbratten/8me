# GitHub Public Release Checklist

Steps to prepare both repositories for public release.

## Repository: 8me (Private → Public)

### Settings to Disable

Go to: **Settings** → **General** → **Features**

- [ ] **Wikis** - Uncheck "Wikis"
- [ ] **Issues** - Uncheck "Issues"
- [ ] **Projects** - Uncheck "Projects"

### Danger Zone (Bottom of Settings)

- [ ] **Change repository visibility** - Change to "Public" (do last, after 8me-showcase)

### Branch Protection (Settings → Branches)

- [ ] Add rule for `main` branch:
  - Require pull request reviews before merging
  - Require CODEOWNER approval (if using CODEOWNERS file)

---

## Repository: 8me-showcase (Already Public or Private → Public)

### Settings to Disable

Go to: **Settings** → **General** → **Features**

- [ ] **Wikis** - Uncheck "Wikis"
- [ ] **Issues** - Uncheck "Issues" (or keep for educational feedback)
- [ ] **Projects** - Uncheck "Projects"

### GitHub Pages (Settings → Pages)

- [ ] **Source**: Deploy from branch `main` / `/ (root)`
- [ ] Verify site is live at: `https://fbratten.github.io/8me-showcase/`

---

## Pre-Release Verification

### Cross-Repository Links

After making both repos public, verify these links work:

**From 8me README:**
- [ ] Link to 8me-showcase labs
- [ ] Link to 8me-showcase tutorials

**From 8me-showcase:**
- [ ] "Get the code" links to 8me/src/tier*
- [ ] All lab code reference links

### Files to Review

- [ ] `8me/README.md` - No sensitive info
- [ ] `8me/CONTRIBUTING.md` - States "not accepting contributions"
- [ ] `8me-showcase/README.md` - Clear purpose statement
- [ ] Remove any `.env` files or credentials

---

## Release Order

1. **First**: Make `8me-showcase` public (if not already)
2. **Verify**: GitHub Pages is working
3. **Second**: Make `8me` public
4. **Verify**: All cross-links work
5. **Announce**: Share the showcase URL

---

## Quick Settings URLs

Replace `{owner}` with your GitHub username:

- 8me Settings: `https://github.com/{owner}/8me/settings`
- 8me-showcase Settings: `https://github.com/{owner}/8me-showcase/settings`

---

*Checklist created: 2026-01-19*
