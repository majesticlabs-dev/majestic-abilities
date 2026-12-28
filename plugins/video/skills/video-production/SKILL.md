---
name: video-production
description: Make or revise short films, AI-generated video, product shots and seamless website background loops. Use for shot planning with real visual references, image-to-video generation, motion and continuity repairs, frame-level review, editing, posters and web-ready exports.
---

# Video production

Deliver the requested artifact at the current review stage. A source photograph, a generated keyframe, a moving take, a finished edit and a live webpage answer different questions.

## Start from the brief or the defect

- For new work, recover the target audience, placement, runtime, delivery sizes, audio, motion, text-safe area and exclusions. Use the supplied brief and existing page. Resolve routine gaps yourself. Ask only about decisions that change the result, cost or permission.
- For a revision, find the exact version the viewer saw. Record the file hash or live asset URL, time, crop and symptom. Compare the previous cut before assigning a cause. Locate the editable takes, render code, timeline and approved master. Preserve them in place and write a new revision.
- If the request is to review a script or show references or frames first, stay at that stage. Show only the requested material, in playback order. If asked for the video, lead with the playable clip. Keep QA sheets, prompts and logs separate unless requested.

## Plan each shot around what can move

Write one line per shot with its time, frame size, one primary action, camera move, fixed features, contacts, continuity cues, start and end states, and a visible failure condition. For a background, evaluate the actual headline, search box, responsive crops and quiet space.

1. Ground specialized props, hand positions and relative scale in identifiable source images. Prefer a user example, field footage or manufacturer photography. Record what each source supports. Label generated interpretations accurately and keep reference permission separate from reuse permission.
2. Inspect the still at full size before animation. Trace the body to the contact point and each moving part to its support. Remove unnecessary visual complexity by framing. Carry the location, material, light direction and distinctive hardware between angles.
3. [Check rights and provenance](references/production.md#check-rights-and-provenance) before generation or editing. Generate or film separate takes with extra frames for the edit. Test the riskiest movement early. For engine choices, prompts, shot handles and a continuous loop, use [Production and editing](references/production.md).
4. Watch at speed, then inspect the entire risky action frame by frame. Check attachment, apparent weight, the direction of material movement and occlusion. Use [Motion review and repair](references/motion.md) to choose a measurement, test the bad take and verify the correction.
5. Repair the smallest responsible layer. Reuse approved footage. Compare the lossless edits outside the permitted time and region. Then watch the adjacent dissolves, the whole story and the loop in the actual delivery files.
6. For a homepage, use [Web delivery](references/web.md) for poster-first loading, silent encodes, failure recovery and live verification. Preserve the requested format and audio for other uses.

## Hand off the work

Show a short synchronized comparison when it clarifies a fix, then the full cut. Briefly identify material compromises or unverified claims. Keep a reproducible source package with the shot decisions, references, rights notes, prompts, seeds, takes, compositing code, timeline, tool versions and output checksums. Test a clean rebuild where practical. Preserve an accepted take even when its seed is known.

A request to preview stops at preview. Honor the latest approval and project rules separately for sending files, spending money, publishing or deploying. Confirm the actual live asset and playback after an authorized release.

## Tools and worked example

Use your own local footage. Run the tool examples from this skill directory with absolute paths to project files unless a guide specifies another working directory. `scripts/assemble_loop.py` and `scripts/verify_video.py` use Python 3.10+ with FFmpeg and ffprobe on PATH. `scripts/check_motion.py` also uses NumPy and headless OpenCV. Use an existing environment or its inline dependency declaration with `uv run`. New AI footage requires separate access to a video generator. Check the installed tool's help before adapting a version-specific recipe.

[Ground to glass](references/ground-to-glass.md) explains how to diagnose and repair vehicle drift, a broken grip and a stationary texture in a homepage loop.
