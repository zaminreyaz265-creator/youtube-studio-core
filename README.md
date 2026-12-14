# YouTube Studio Core — TownVerse Stories

A lightweight, free-first production workspace for improving **TownVerse Stories** (@townversestories-o2v), a Roblox Brookhaven storytelling Shorts channel.

## What this repository is for

- Plan original Roblox story Shorts with a strong opening, clear escalation and satisfying twist.
- Package each upload with a distinct title, concise description and relevant tags.
- Run repeatable pre-upload quality checks.
- Use open-source editing and analytics tools without depending on paid creator SaaS.

## Channel focus

- **Niche:** Roblox Brookhaven roleplay stories
- **Formats:** 30–60 second vertical Shorts
- **Story pillars:** mystery, emotional drama, betrayal, impossible choices and plot twists
- **Audience promise:** every town has a secret; every story has a twist.

## Start here

1. Read [the TownVerse Shorts playbook](docs/TOWNVERSE_SHORTS_PLAYBOOK.md).
2. Review [the open-source toolchain](docs/OPEN_SOURCE_TOOLCHAIN.md).
3. Run the metadata checker before preparing an upload:

   `python scripts/shorts_package_lint.py --title "The Town Had One Rule..." --description "A new family moves into Brookhaven..." --tags "Roblox,Brookhaven,Roblox Stories"`

The checker reports practical issues; it does **not** predict virality or guarantee views.

## Publishing safety

This repository prepares and checks content. It does not automatically publish, delete, or schedule videos. Review every final video and metadata package before publishing.

## Cost and hardware

The workflow is designed to avoid paid APIs where possible. Local video rendering still requires a capable computer and storage; cloud workspaces may have usage limits. No tool here is advertised as unlimited or guaranteed free forever.
