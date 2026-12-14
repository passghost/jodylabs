# 🚨 CRITICAL: Directory Structure Rules

## ONLY SERVE `new_site/` TO GITHUB PAGES

**GitHub Pages MUST serve ONLY from the `new_site/` folder, NOT the root directory.**

### What Lives Where:

```
JodyLabsWebsite/
├── new_site/              ← THIS IS THE WEBSITE (served by GitHub Pages)
│   ├── index.html
│   ├── assets/
│   ├── BackBGone/
│   ├── BattleTits2/
│   ├── Playground/
│   └── [all website files]
│
├── OldWebsite/            ← Archive only (NOT served)
├── Dia1/                  ← Archive only (NOT served)
├── EmoteViper/            ← Archive only (NOT served)
├── Home/                  ← Archive only (NOT served)
├── IGGM/                  ← Archive only (NOT served)
├── Iconbackslap/          ← Archive only (NOT served)
├── Images/                ← Archive only (NOT served)
├── TankNutz/              ← Archive only (NOT served)
│
└── .github/workflows/     ← Deployment workflow (serves ONLY new_site/)
    └── pages.yml
```

## ⚠️ NEVER DO THIS:

1. ❌ **DO NOT create duplicate directories in root** that also exist in `new_site/`
2. ❌ **DO NOT put website files in root** - they belong in `new_site/`
3. ❌ **DO NOT create nested `.git` directories** inside `new_site/`
4. ❌ **DO NOT commit files to root** that should be in `new_site/`

## ✅ ALWAYS DO THIS:

1. ✅ **All website files go in `new_site/`** - not root
2. ✅ **Check for duplicates before adding files** to root
3. ✅ **Use `.gitignore` to prevent root pollution**
4. ✅ **Verify GitHub Actions workflow is active** (`.github/workflows/pages.yml`)

## 🔄 Before Committing:

```bash
# Check what's in root vs new_site
ls -la | grep -E "^d"
ls -la new_site/ | grep -E "^d"

# Make sure root only has:
# - .git/
# - .github/
# - new_site/
# - Archive directories (OldWebsite/, Dia1/, etc.)
# - .gitignore
# - This documentation file
```

## 🚀 Deployment:

The GitHub Actions workflow (`.github/workflows/pages.yml`) ensures:
- Only `new_site/` contents are deployed to GitHub Pages
- Root directory files are ignored
- Site is available at: `https://passghost.github.io/jodylabs/`

## 📋 Common Mistakes:

| Mistake | Consequence | Fix |
|---------|-------------|-----|
| Creating files in root | Whole repo gets served | Move to `new_site/` |
| Nested `.git` in `new_site/` | Git confusion | Delete `new_site/.git/` |
| Duplicate directories | Confusion about which is served | Keep only in `new_site/` |
| Not using workflow | GitHub Pages serves root | Verify `.github/workflows/pages.yml` exists |

---

**Last Updated:** December 13, 2026  
**Status:** Active - Monitor for directory structure violations