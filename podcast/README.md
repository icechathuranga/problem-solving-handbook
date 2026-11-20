# The Podcast (audio version of the course)

This folder holds the **narration scripts** (`*.txt`) — the lessons rewritten for the ear: plain
spoken sentences, numbers and symbols spelled out in words, no tables, so a voice reads them smoothly.
Each script becomes one MP3 episode.

- `intro-script.txt` → `00-intro.mp3` (welcome)
- `episode-01-script.txt` → `episode-01.mp3` … through `episode-17.mp3`

## Regenerating the audio

The MP3s are produced from the scripts with [`edge-tts`](https://pypi.org/project/edge-tts/)
(Microsoft Edge's neural voices) and `ffmpeg`:

```bash
python3 scripts/gen_audio.py            # generate any missing/invalid episodes
python3 scripts/gen_audio.py --force    # regenerate all of them
python3 scripts/gen_audio.py --voice en-US-AndrewNeural   # try a different voice
```

The default voice is **`en-GB-SoniaNeural`** (same as the Lean Six Sigma course). To change the voice
for good, edit the `VOICE` default in `scripts/gen_audio.py`. To hear other options:
`edge-tts --list-voices`.

## Listening without regenerating

Prefer not to install anything? Any of these will read a script aloud:
- Your phone's built-in read-aloud (iPhone: Spoken Content; Android: Select-to-Speak).
- A free text-to-speech website — paste a script, pick a voice, download the MP3.
- Microsoft Edge's "Read aloud".
