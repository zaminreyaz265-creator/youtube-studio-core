# Open-source toolchain

These are focused tools, not promises of automatic growth. Use the smallest stack that solves the current bottleneck.

## Recommended for TownVerse

### 1. Cut/Storm — local Shorts editing and captions
Repository: https://github.com/vorniches/cutstorm

Useful for trimming footage, reframing to vertical, adding a separate audio track, removing silence, editing Whisper captions and exporting a finished MP4. It runs locally in a Docker container and uses FFmpeg. Best when a Short already has narration or spoken dialogue that can be transcribed.

**Fit:** good candidate for repeatable captions and final formatting. It does not choose the best story or write the script for you. Test it on a short sample before processing a full batch.

### 2. YouTube Analytics MCP — channel performance
Repository: https://github.com/gomcpgo/youtube_analytics

An open-source MCP server for a channel you own. Its documented reports include video performance, traffic sources, search terms and retention summaries through Google's official YouTube APIs.

**Fit:** useful for evidence-based decisions once Google OAuth and API quota are available. It cannot provide every Studio metric; Shorts' viewed-vs-swiped-away data and some very recent data are not available through the APIs described by the project. The current Composio connection has returned a YouTube API quota error, so analytics access must be restored before relying on it.

### 3. Creator Toolkit — quick packaging checks
Repository: https://github.com/devanasolver/youtube-creator-toolkit

Includes a thumbnail grabber, title/tag idea helper, transcript download and channel audit checklist.

**Fit:** a lightweight second opinion for packaging. Treat generated ideas as drafts and verify everything against the actual video.

## Supporting building blocks

- FFmpeg: https://github.com/FFmpeg/FFmpeg — video/audio conversion and rendering.
- faster-whisper: https://github.com/SYSTRAN/faster-whisper — local speech transcription for captions.
- Vedit: https://github.com/OpenOrbitLabs/Vedit — open-source editing automation; evaluate its workflow on sample footage before adopting it.

## Important limitations

- Open source does not automatically mean easy to run on a phone or free to host.
- Docker and Whisper can be resource-heavy. Prefer the laptop for editing; use the phone for review and publishing.
- GitHub Codespaces has usage limits and is not a reliable unlimited video-rendering server.
- YouTube API calls remain subject to Google's quota and permissions.
- Never give a third-party tool your Google password. Use official OAuth flows and review requested permissions.
- No tool can guarantee recommendations, views, subscribers or monetization.
