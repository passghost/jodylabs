# JodyLabs Website - Cleanup Summary

## Date: December 13, 2026

### Problem Identified
GitHub Pages was serving the entire root directory instead of just the `new_site/` folder. This was caused by:
1. Duplicate directories in root that also existed in `new_site/`
2. A nested `.git` directory inside `new_site/`
3. Website files committed to root instead of `new_site/`

### Actions Taken

#### 1. Removed Duplicate Directories from Root
- ❌ Deleted `BackBGone/` from root (exists in `new_site/`)
- ❌ Deleted `Playground/` from root (exists in `new_site/`)
- ❌ Deleted `assets/` from root (exists in `new_site/`)

#### 2. Removed Nested Git Repository
- ❌ Deleted `new_site/.git/` directory
- This was causing git confusion and potential deployment issues

#### 3. Updated .gitignore
Added rules to prevent root pollution:
```gitignore
# CRITICAL: Ignore all root-level website files
/*.html
/*.js
/*.css
/*.png
/*.jpg
/*.jpeg
/*.gif
/*.webp
/*.wav
/*.mp3
/*.svg
```

#### 4. Created Documentation
- **DO-NOT-PUT-FILES-HERE.md**: Clear rules about what goes where
- **CLEANUP_SUMMARY.md**: This file - records what was done

#### 5. GitHub Actions Workflow
- ✅ Created `.github/workflows/pages.yml`
- Workflow ensures only `new_site/` is deployed to GitHub Pages
- Triggers on pushes that modify `new_site/` files

### Current Directory Structure

```
JodyLabsWebsite/
├── .git/                          ← Main git repository
├── .github/workflows/pages.yml     ← Deployment workflow (serves ONLY new_site/)
├── .gitignore                      ← Updated to prevent root pollution
├── DO-NOT-PUT-FILES-HERE.md        ← Rules documentation
├── CLEANUP_SUMMARY.md              ← This file
│
├── new_site/                       ← ✅ THE WEBSITE (served by GitHub Pages)
│   ├── index.html
│   ├── assets/
│   ├── BackBGone/
│   ├── BattleTits2/
│   ├── Playground/
│   ├── animated_gifs/
│   └── [all website files]
│
├── OldWebsite/                      ← Archive (NOT served)
├── Dia1/                            ← Archive (NOT served)
├── EmoteViper/                      ← Archive (NOT served)
├── Home/                              ← Archive (NOT served)
├── IGGM/                                ← Archive (NOT served)
├── Iconbackslap/                    ← Archive (NOT served)
├── Images/                          ← Archive (NOT served)
└── TankNutz/                        ← Archive (NOT served)
```

### Rules Going Forward

#### ✅ DO:
- Put ALL website files in `new_site/`
- Check for duplicates before adding files to root
- Use the GitHub Actions workflow for deployment
- Keep archive directories separate (OldWebsite/, etc.)

#### ❌ DON'T:
- Create HTML/JS/CSS files in root directory
- Create duplicate directories in root
- Create nested `.git` directories inside `new_site/`
- Commit website files to root

### Next Steps

1. **Update GitHub Token** with `workflow` scope:
   - Go to https://github.com/settings/tokens
   - Generate new token or edit existing
   - Check the `workflow` scope checkbox
   - Update git remote: `git remote set-url origin https://passghost:NEW_TOKEN@github.com/passghost/jodylabs.git`

2. **Push Changes**:
   ```bash
   git push origin master
   ```

3. **Verify Deployment**:
   - Check GitHub Actions tab for workflow run
   - Visit https://passghost.github.io/jodylabs/
   - Verify only `new_site/` contents are served

### Verification Checklist

- [ ] Root directory contains only: `.git/`, `.github/`, `new_site/`, archive dirs, docs
- [ ] No duplicate directories between root and `new_site/`
- [ ] No nested `.git` in `new_site/`
- [ ] GitHub Actions workflow is active
- [ ] GitHub Pages serves from `new_site/` only
- [ ] All website files are in `new_site/`

---

**Status**: Cleanup complete, waiting for token update and push
**Last Updated**: December 13, 2026