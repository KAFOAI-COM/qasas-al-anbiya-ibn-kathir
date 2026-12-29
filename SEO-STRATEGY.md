# Search rules for this site

How the pages here are written so that search engines and AI assistants can find and quote them correctly.

## Accuracy comes first

- No "first", "only" or "complete" claims. Other Arabic audiobooks of Ibn Kathir exist.
- Do not say the list follows the book's own order. It does not: in the book, for example, Shu'ayb comes before Joseph and Jonah before Moses.
- Name the publisher the episode's text was actually taken from, with volume and pages. Never mix page numbers from two editions.
- Quran text is copied from [Tanzil](https://tanzil.net) without change, credited and linked. Never type a verse from memory.
- Every answer names who said it and how sure Ibn Kathir is. If he calls a report Isra'iliyyat or weak, say that first.
- Answers waiting for a scholar's check stay off the site. For Idris: how he died, and whether he lived before Noah. For the People of the Cave: how many they were, and when they lived.
- Do not publish the Dar Hijr digital text, the Saheeh International translation, full transcripts or recitation audio here without permission. Credit and link instead.

## Every episode has two pages

`name.html` in Arabic and `en/name.html` in English. Add a page only when the video is public. If only one language is public, publish that page alone, without `hreflang`, and add the link when the other language comes out. Each page has:

1. A title that starts with the phrase people type: «قصة سيدنا ... عليه السلام» or "The Story of Prophet ...", then Ibn Kathir's name.
2. A description of about 150 characters that says what the page answers.
3. The video, then two to four real questions as headings, each answered in the first sentence and followed by its source.
4. The verses with surah and ayah, the source of the episode, the translation credit and the AI-voice line.
5. Canonical, `hreflang` links to the other language, and `VideoObject` data that matches the video.
6. A link from both index pages, an entry in `sitemap.xml` and a row in the README, on the same day.

## What people type

Average monthly Google searches, rounded, read from DataForSEO Labs on 28 December 2026. Arabic is Saudi Arabia, Egypt and the UAE together. English is the US and the UK together.

| Arabic | Searches | English | Searches |
|---|---|---|---|
| قصص الانبياء | 41,100 | stories of the prophets | 2,900 |
| البداية والنهاية | 7,200 | stories of the prophets ibn kathir | 800 |
| قصة سيدنا نوح | 4,200 | noah in islam | 650 |
| قصة سيدنا ادريس | 1,150 | people of the cave | 240 |
| قصة اصحاب الكهف | 3,370 | | |
| اول من خط بالقلم | 1,060 | | |

Lead with the story phrase. Use «مسموع» only as a description: «كتاب مسموع» has about 250 searches a month, and there is no figure for «البداية والنهاية لابن كثير مسموع». Do not target «ابن كثير» alone: many of those searches are about the reciter Ibn Kathir al-Makki.

## What we leave out

- `llms.txt` and special AI markup. [Google says](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) its search does not use them.
- Many near-identical pages for variations of one question.
- Bought links and link exchanges.

## Limits

- `robots.txt` in this folder has no effect on GitHub Pages project sites, because crawlers read it only at the root of the domain. Submit `sitemap.xml` in Search Console instead.
- Keep `google917200b5af8c47d2.html` and the verification tag in `index.html`. Google Search Console needs them to stay.
- None of this guarantees a ranking.
