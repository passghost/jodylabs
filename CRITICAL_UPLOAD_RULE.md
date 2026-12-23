# JodyLabs Website Project - Upload & Workflow Information

## 🚨 CRITICAL RULE - READ BEFORE EVERYTHING 🚨
**ONLY PUSH CONTENT FROM `new_site/` FOLDER TO GITHUB!**

Everything outside `new_site/` stays LOCAL ONLY—this is intentional!

## Project Overview
- **Project Path**: C:\Users\passg\Desktop\JodyLabsWebsite  
- **Public Repository**: passghost.github.io/jodylabs
- **Deployment Source**: Only uploads `new_site/` folder to GitHub Pages

## What Happens When You Push
The `.github/workflows/pages.yml` extracts ONLY from `new_site/`:
```yaml
uses: actions/upload-pages-artifact@v3
with:
  path: new_site           # ← Exclusive deployment directory
```

### Files That Become Publicly Visible Online
All content in `new_site/` gets served at passghost.github.io/jodylabs/:
- `index.html` → Homepage
- `JL1.png`, `assets/` → Media assets  
- Game folders (`BattleTits2/`, `Playground/`, etc.) → Accessible game URLs

### Files That Stay Local Forever (Not Tracked/Pushed)
These folders exist ONLY on your hard drive—they're development archives/backups:
- `BackBGone/` (outside new_site) - Backup/original structure
- `OldWebsite/` - Historical legacy code
- Root level stray folders like `BattleTits2/` outside `new_site` 
- Any other duplicate structures not under `new_site/`

## Common Mistake Pattern That Caused Confusion
Previous issues occurred because:
1. Content existed BOTH inside and outside `new_site/` creating duplication confusion
2. Staging happened carelessly pulling unintended files
3. Folder naming overlap between dev archives vs production content

## Safe Working Procedure
To avoid mixing things up going forward:

1. **Always work within `new_site/` for deployable content**
2. **Stage selectively:** `git add new_site/`
3. **Never stage root-level duplicate folders**—keep them purely local
4. **Review status carefully**: `git status` before committing ensures clarity

Example workflow:
```bash
cd '/c/Users/passg/Desktop/JodyLabsWebsite'

# Add only new_site changes:
git add new_site/

# Review what will be pushed:
git status

# Commit with descriptive message:
git commit -m "Add updated game files"

# Deploy to GitHub Pages:
git push
```

## Current State Assessment Needed
Based on previous notes, potential cleanup required:
- Duplicate game folders appearing both inside and outside `new_site/`
- Untracked/staged inconsistencies
- Ensure consistency going forward

## Why This Matters
Understanding the separation prevents:
- Accidentally exposing outdated/experimental code online
- Maintaining clear distinction between production vs archive materials  
- Keeping GitHub history clean and focused on deployed content

---

**Remember: Production lives in `new_site/`. Archives remain local. Keep them separate mentally and structurally.**