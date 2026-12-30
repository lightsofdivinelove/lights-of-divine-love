# Making a video for Lights of Divine Love

English Shorts on Tasawwuf and spirituality in modern life.

**Purpose:** give people real guidance for their daily lives and bring their inner world to life.
**Audience:** native English speakers in the US, UK and Europe, most of them new to Islam and Sufism. Speak to a human problem first; assume no background.
**Feel:** gripping from the first second, then calm. Growth matters, but it comes from honest curiosity, never from fear, false claims or misleading titles.

## Hook and growth
- The first caption must land within two seconds: a surprising question, a tension, or something the viewer secretly feels. No greeting or introduction.
- Hold one open question until the last third. Short lines, strong pauses. The last line should make sense leading back into the first.
- Title: the human problem in plain English, under 60 characters before the "|". Avoid Arabic terms in the first half of a title.
- About one video in three ends with a soft invitation, such as "Follow for more light." Never beg for likes, and never offer to swap or buy subscribers.
- Every seventh day, if analytics are available through Windsor, see which topics held viewers best, and choose the next topics accordingly.

## Steps
1. Work on the `videos` branch. Run `bash setup.sh`.
2. Take the next unused topics from `topics.md`.
3. Write `episodes/epNNN.json` in the format of `episodes/ep001.json`: `slug` (new for every version), `voice` "am_michael", `speed` 0.92, `palette` (dawn, garden, dusk or ocean; not the one used last), and `segments`: [caption with line breaks, pause in seconds, optional spoken text or null, optional small source line].
4. `python3 make_video.py episodes/epNNN.json preview` draws `sheet.png`. Look at it. It needs at least 7 segments. Then run it without `preview`.
5. Move the mp4 to `videos/`, commit, push. Public link: `https://raw.githubusercontent.com/lightsofdivinelove/lights-of-divine-love/videos/videos/<slug>.mp4`
6. Add the date, slug and YouTube id to `log.md`; mark the topic used.

## Script
- 35 to 55 seconds, about 85 to 125 words, 10 to 15 short captions of at most two lines. Open with a real modern situation, turn to one idea from Tasawwuf, end with one small thing to do today.
- Vary the opening and shape. Do not reuse the structure of the last three episodes.
- Plain, warm English. Explain any Arabic or Persian word.

## Accuracy (most important)
- Check every Quran and hadith reference on the web before use, on a recognised source (quran.com; sunnah.com). Use only hadith graded sahih or hasan, and name the collection and number. For Sufi teachings name the book and author, confirmed in a reliable source. Paraphrase the meaning in our own words and label it "(meaning)". If it cannot be confirmed, leave it out.
- Never invent a saying, or credit one to a saint without a confirmed source.
- Only introduce what a Sufi order teaches. Never prescribe a wazifa, a count or a private lesson: those are given by a teacher.
- Never claim to treat depression, anxiety or any illness. Spiritual diseases are things like envy, pride and showing off.
- No sectarian argument, politics, or criticism of other groups. No images of prophets, companions or saints. 

## Music
Soft original music comes from `music.py`. Set `music` to hijaz, nahawand or bayati (or "" for none) and a new `music_seed` each time. Use no downloaded music or qawwali recordings: they bring copyright claims. Never play music under Quran recitation.

## Pronunciation
The channel owner approved "Tasawwuf" as in `LEX` in `make_video.py`. The Latin spelling of other Arabic words is often misread, so use few of them and list each one for the owner to check by ear.

## YouTube
Education category (27), not made for kids, always uploaded private. Tags: tasawwuf, sufism, islamic spirituality, and two or three for the topic. Description: one or two sentences, the reference, three hashtags including #Shorts.
