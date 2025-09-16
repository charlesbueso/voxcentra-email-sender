# Voxcentra Images Directory

This directory contains the Voxcentra logo files for email templates.

## Required Files:
- `logotype-no-bg.png` - Voxcentra logotype without background (for email header embedding)
- `logo-final.jpg` - Voxcentra final logo (for email footer embedding)
- `ai-banner.jpg` - AI visual storytelling banner (for email content section)

## Usage:
The Python script automatically embeds:
- Header logo using Content-ID 'logotype' (logotype-no-bg.png)
- Footer logo using Content-ID 'footer_logo' (logo-final.jpg)
- AI banner using Content-ID 'ai_banner' (ai-banner.jpg)

## Image Requirements:
- logotype-no-bg.png: Transparent background, optimized for email header (recommended: 250px max width)
- logo-final.jpg: Company logo in JPEG format for footer (recommended: 150px max width)
- ai-banner.jpg: AI banner image in JPEG format for content section (recommended: 600px max width)

## Note:
Currently using placeholder references. Please add your actual Voxcentra image files to this directory.