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

`name.html` in Arabic and `en/name.html` in English. Add a page only when the video is public. Each page has:

1. A title that starts with the phrase people type: «قصة سيدنا ... عليه السلام» or "The Story of Prophet ...", then Ibn Kathir's name.
2. A description of about 150 characters that says what the page answers.
3. The video, then two to four real questions as headings, each answered in the first sentence and followed by its source.
4. The verses with surah and ayah, the source of the episode, the translation credit and the AI-voice line.
5. Canonical, `hreflang` links to the other language, and `VideoObject` data that matches the video.
6. A link from both index pages, an entry in `sitemap.xml` and a row in the README, on the same day.

## What people type

| Arabic | English |
|---|---|
| قصص الأنبياء ابن كثير | stories of the prophets |
| البداية والنهاية لابن كثير مسموع | ibn kathir stories of the prophets |
| قصة سيدنا ادريس | prophet idris story |
| قصة اصحاب الكهف | people of the cave story |

These come from search suggestions read on 28 December 2026. They are not search volumes. Do not target «ابن كثير» alone: many of those searches are about the reciter Ibn Kathir al-Makki.

## What we leave out

- `llms.txt` and special AI markup. [Google says](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) its search does not use them.
- Many near-identical pages for variations of one question.
- Bought links and link exchanges.

## Limits

- `robots.txt` in this folder has no effect on GitHub Pages project sites, because crawlers read it only at the root of the domain. Submit `sitemap.xml` in Search Console instead.
- On 28 December 2026 the site address returned "404 not found", so nothing here can be found until GitHub Pages serves it.
- None of this guarantees a ranking.
