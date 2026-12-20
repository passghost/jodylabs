# JodyLabs Website Project - Upload & Workflow Information

## Project Overview
- **Project Path**: C:\Users\passg\Desktop\JodyLabsWebsite
- **Current Date**: Sunday, December 13, 2026
- **Status**: In Progress - Fixing GitHub Pages serving issue

## Current Issue
**Problem**: GitHub Pages is serving from the root directory instead of the `new_site` subdirectory.
- **Expected**: Files should be served from `/new_site/` directory
- **Actual**: Files are being served from root directory
- **Impact**: BattleTits2 game files at `new_site/BattleTits2/` are not accessible via expected URL

## Repository Information
- **GitHub Repository**: passghost.github.io/jodylabs
- **Current Branch**: master (with origin/main and origin/master)
- **Files Tracked**: 140+ files including BattleTits2 game files

## Directory Structure
```
C:\Users\passg\Desktop\JodyLabsWebsite\
├── .git/
├── .gitignore
├── __pycache__/
├── assets/
├── BackBGone/
├── Dia1/
├── EmoteViper/
├── Home/
├── Iconbackslap/
├── IGGM/
├── Images/
├── new_site/                 # ← This should be the served directory
│   ├── .git/
│   ├── animated_gifs/
│   ├── assets/
│   ├── BackBGone/
│   ├── BattleTits2/          # ← Game files location
│   ├── Playground/
│   ├── index.html
│   └── JL1.png
├── OldWebsite/
├── Playground/
└── TankNutz/
```

## BattleTits2 Game Files
- **Location**: new_site/BattleTits2/BatteTits2.html
- **Voicebox Lines**: new_site/BattleTits2/VoiceboxLines/
- **Total Files**: 140+ tracked files including .wav audio files

## Workflow Track
1. **Initial Setup**: Files were committed and pushed to GitHub
2. **GitHub Pages Configuration**: Currently serving from root instead of new_site subdirectory
3. **Current Status**: Need to configure GitHub Pages to serve from new_site directory

## Token Usage & API Calls
- **Web Search Calls**: Multiple searches for GitHub Pages subdirectory configuration
- **Web Extract Calls**: Several attempts to extract GitHub Pages documentation
- **Terminal Calls**: Multiple git commands and directory checks
- **File Operations**: Various file listing and content checks

## Solutions Being Explored
1. **GitHub Pages Configuration**: Set up _config.yml with baseurl
2. **Directory Structure**: Consider moving new_site contents to root or /docs
3. **Jekyll Configuration**: Configure baseurl for subdirectory serving

## Key Files to Monitor
- `new_site/BatteTits2/BatteTits2.html` - Main game file
- `new_site/index.html` - Main site index
- `.gitignore` - Git ignore configuration
- `new_site/.git/` - Nested git repository (potential issue)

## Surge.sh Deployment Information
- **Original Domain**: jdwall.surge.sh (status: lost/unknown)
- **Surge.sh Features**: 
  - Keeps last 100 revisions per domain
  - Rollback capability with `surge <domain> rollback`
  - No server-side recovery for lost domains
- **Recovery Options**: 
  - Check if domain still exists with `surge list`
  - Redeploy original files if available
  - Create new domain if original is lost

## Next Steps
1. Configure GitHub Pages to serve from new_site directory
2. Update any relative paths in HTML/CSS/JS files
3. Test accessibility of BattleTits2 game
4. Verify all assets load correctly

## Notes
- The nested .git directory in new_site/ may be causing issues
- GitHub Pages serves from root by default, not subdirectories
- Need to either restructure or configure GitHub Pages properly