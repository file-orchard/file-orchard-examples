# Make SRT subtitles from a video or a podcast in Python, and check them

An SRT file is plain text: a number, a time line and one or two lines of speech. Making one takes two steps that are easy to skip. The speech has to be cut into pieces people can read in time, and somebody has to check the names. This guide covers both.

## What readable subtitles look like

[Netflix](https://backlothelp.netflix.com/hc/en-us/articles/215758617) allows at most two lines and seven seconds for each subtitle, and [42 characters per line](https://backlothelp.netflix.com/hc/en-us/articles/219375728) for most Latin alphabets. Limits for reading speed differ by language; 17 to 20 characters per second is common.

[check_srt.py](../examples/check_srt.py) tests any SRT file against these limits. It is free, needs no packages and runs on your machine:

```bash
python examples/check_srt.py film.srt
# Subtitle 12: a line of 57 characters
# Subtitle 40: 31 characters per second
# 2 problems found
```

## From recording to SRT

[audio_to_srt.py](../examples/audio_to_srt.py) sends a link to [Audio & Video Transcriber](https://apify.com/fileorchard/transcribe-audio-video) and saves the subtitles. The speech model runs inside your own Apify run, so you need no OpenAI or Google key.

```bash
export APIFY_TOKEN=your_token
python examples/audio_to_srt.py https://example.com/interview.mp4
```

This is the result for a [15-second audiobook sample](https://raw.githubusercontent.com/librosa/data/main/audio/5703-47212-0000.ogg):

```text
1
00:00:00,240 --> 00:00:04,800
With her white paint and her
scarlet smokestack, the Inverashiel,

2
00:00:04,800 --> 00:00:08,160
one of the two small steamers that,
during the summer months,

3
00:00:08,160 --> 00:00:10,160
plied up and down the loch,

4
00:00:10,160 --> 00:00:14,800
and incidentally carried on communication
between Inverchiel and Cryonon,
```

`check_srt.py` finds no problems in it. A person will: the ship is *Inverashiel* in the first subtitle, and the place becomes *Inverchiel* in the last. Names are the most common mistake of every speech model, so read them before you publish.

## Podcasts and speakers

Paste the RSS link of a podcast instead of a file, and you get the newest episode. Two options help here:

```python
run_input = {
    "media": ["https://example.com/podcast/feed.xml"],
    "maxEpisodes": 3,   # the three newest episodes
    "speakers": True,   # Speaker 1, Speaker 2 in the text and the subtitles
}
```

## What to expect

- **Languages:** 24 European ones, found automatically. On clearly read test sentences, 3 to 7 words out of 100 came out wrong in English, Spanish, German, French, Italian, Portuguese, Dutch, Russian and Ukrainian. Some smaller languages are much weaker; the [tool page](https://apify.com/fileorchard/transcribe-audio-video) lists each one.
- **Price:** $0.485 for one hour on the free Apify plan, or $0.725 with speaker labels.
- **Time:** about 16 minutes for one hour of audio.
- **Links:** they must lead to a file or a podcast feed. YouTube and Spotify pages do not work.

If you have a fast computer and do not mind the setup, Whisper does this job on your own machine for free. A paid run makes sense when you have no such machine, or when the work should happen on a schedule without you.

Only transcribe recordings you have the right to use.

---

*File Orchard makes Audio & Video Transcriber. This guide was written with the help of AI, and its scripts were run on the sample shown.*
