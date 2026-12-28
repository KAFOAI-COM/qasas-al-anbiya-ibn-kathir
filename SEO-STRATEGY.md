# Qasas al-Anbiya — SEO Strategy
### قصص الأنبياء لابن كثير — أول تسجيل صوتي كامل بترتيب ابن كثير نفسه

Built 27 Dec 2026. One episode index (`qasas-episode-index-2026-12-27.json`) drives all three layers: the YouTube SEO pack, the GitHub Pages episode page, and the podcast feed entry. Nothing in this strategy is published unverified — the series citation rule stands above every SEO gain: verse text verbatim from Tanzil, English translation verbatim from a named edition and credited, book edition + page from the actual source file used.

---

## 1. The three-layer model

| Layer | Home | Job |
|---|---|---|
| **YouTube SEO** | Agentic AI channel (@LearnAgenticAI-Baz), playlist «قصص الأنبياء — ابن كثير» (PLOC596sQp_I0) | Where listeners actually are. Search + suggested traffic; watch hours toward monetisation. |
| **GitHub Pages site** | https://kafoai-com.github.io/qasas-al-anbiya-ibn-kathir/ (repo: KAFOAI-COM/qasas-al-anbiya-ibn-kathir) | The citable web home Google can index: one Arabic RTL page per story, ayat + source citation + embedded player. Owns the long-tail web queries YouTube descriptions can't. |
| **Podcast feed** | Spotify / Apple Podcasts, from the same audio masters | Captures "audiobook" listening habits and app search; show notes carry the same titles and links. |

### How the backlinks flow

- **Every video description** links: its own episode page on the site, the previous and next episode videos, and the series playlist. The completeness claim sits in the first two lines.
- **Every episode page** embeds its YouTube video, links previous / next episode pages, links back to the series index page and the playlist, and carries the ayat block + source citation (edition + page).
- **The series index page** links every published episode page (ItemList JSON-LD in Ibn Kathir's order) — it is the hub all spokes point to and from.
- **Channel About + pinned comments** point to the playlist and the site.
- **Hala's Shorts** (catch layer) point to the playlist and the full episode; both channels are collaborators on every shared upload, per the standing rule.
- **The repo README** links the playlist, the site, the channel and every published episode — GitHub itself is a high-authority domain, so the README is a real backlink surface, not decoration.
- **Podcast show notes** mirror the video description links (episode page + playlist).

Rule: links only ever point between properties we own or have earned. No link exchanges, no directories-for-hire, no schemes.

---

## 2. Keyword map

### Series-level terms (site home page, playlist title/description, channel keywords)

- قصص الأنبياء
- قصص الأنبياء كاملة
- قصص الأنبياء ابن كثير
- قصص الأنبياء بالترتيب
- كتاب مسموع عربي
- قصص قرآني
- قصص الأنبياء صوت
- قصص الأنبياء ابن كثير صوت

Differentiator in every title block and first description lines: **«أول تسجيل صوتي كامل لقصص الأنبياء بترتيب ابن كثير نفسه»** — completeness + the author's own order is the claim no competitor recording can make.

### Per-episode primary query

Formula: **قصة سيدنا {name} عليه السلام كاملة** — one per episode, taken from the episode index:

| Seq | Episode | Primary query |
|---|---|---|
| 0 | بدء الخلق | قصة بدء الخلق عند ابن كثير كاملة |
| 1 | آدم | قصة سيدنا آدم عليه السلام كاملة |
| 2 | شيث | قصة سيدنا شيث عليه السلام كاملة |
| 3 | إدريس | قصة سيدنا إدريس عليه السلام كاملة ✅ published |
| 4 | نوح | قصة سيدنا نوح عليه السلام كاملة |
| 5 | هود | قصة سيدنا هود عليه السلام كاملة |
| 6 | صالح | قصة سيدنا صالح عليه السلام كاملة |
| 7 | إبراهيم | قصة سيدنا إبراهيم عليه السلام كاملة |
| 8 | إسماعيل وإسحاق ولوط | قصة سيدنا إسماعيل عليه السلام كاملة |
| 9 | يعقوب | قصة سيدنا يعقوب عليه السلام كاملة |
| 10 | يوسف | قصة سيدنا يوسف عليه السلام كاملة |
| 11 | أيوب | قصة سيدنا أيوب عليه السلام كاملة |
| 12 | شعيب | قصة سيدنا شعيب عليه السلام كاملة |
| 13 | موسى وهارون والخضر | قصة سيدنا موسى عليه السلام كاملة |
| 14 | إلياس واليسع | قصة سيدنا إلياس عليه السلام كاملة |
| 15 | داود | قصة سيدنا داود عليه السلام كاملة |
| 16 | سليمان | قصة سيدنا سليمان عليه السلام كاملة |
| 17 | يونس | قصة سيدنا يونس عليه السلام كاملة |
| 18 | زكريا ويحيى | قصة سيدنا زكريا عليه السلام كاملة |
| 19 | عيسى | قصة سيدنا عيسى عليه السلام كاملة |
| 20 | أصحاب الكهف | قصة أصحاب الكهف كاملة |
| 21 | أصحاب الأخدود | قصة أصحاب الأخدود كاملة |
| 22 | محمد ﷺ | قصة سيدنا محمد ﷺ كاملة |

Each episode also carries: the fixed tag core (قصص الأنبياء، قصص الأنبياء ابن كثير، قصص الأنبياء كاملة، قصص قرآني، كتاب مسموع عربي، قصص الأنبياء بالترتيب، ابن كثير) plus 2–4 episode-specific tags (the prophet's name variants, the surah name where relevant).

---

## 3. Episode page template rules (GitHub Pages)

Every new episode page is generated from the episode index entry and must carry:

1. **Title formula:** `قصة سيدنا {name} عليه السلام كاملة | قصص الأنبياء لابن كثير` (adapted for non-prophet stories: أصحاب الكهف / أصحاب الأخدود / بدء الخلق).
2. **Meta description:** the story + the completeness claim + the reciter, in one or two lines.
3. **Canonical URL + og:url** pointing at the page's own Pages URL; og:title and og:description matching the title/description.
4. **Embedded YouTube player** (the Arabic episode) near the top, with a text link to the English version where one exists.
5. **Ayat block:** Tanzil Uthmani text verbatim, in ﴿ ﴾ ornaments, with the reference line «سورة {name}: الآيتان {أ} و {ب}» (colon, never an em-dash) and the credit line «نص الآيات: Tanzil — tanzil.net» (CC BY 3.0 requirement). Verse audio in the video is Husary Murattal only — the narrator never recites.
6. **Source citation:** book, editor, publisher, edition and the page the passage starts on — taken from the actual source file used (OpenITI / Shamela 4445 markers), never from another edition's pagination.
7. **JSON-LD AudioObject:** name, description, inLanguage, duration, position in the series, isPartOf the Book «قصص الأنبياء» by ابن كثير.
8. **Prev / next navigation** in Ibn Kathir's sequence + a link to the series index page.
9. **Series section:** the completeness claim and the funnel line to the playlist.
10. Add the page to **sitemap.xml** and link it from **index.html** the same day it goes live.

## 4. YouTube rules per episode (summary of the SEO pack)

- Title formula as above; the claim in the first two description lines; chapter markers; Arabic subtitles (SRT) uploaded with the episode; thumbnail = dark art + prophet name in very large gold Arabic + «كاملة», no faces, no depictions of prophets.
- Playlist in sequence order; both channels (Agentic AI + Hala) as collaborators on every upload.
- Pinned comment: the episode's place in the sequence + links to prev/next + playlist.
- Full copy-ready templates live in `packs/qasas-seo-pack-template-2026-12-27.md`.

## 5. Publishing checklist (per episode, same day)

1. ☐ Episode index entry complete (ayat verified, citation verified, page from source file).
2. ☐ Arabic video published on Agentic AI with the full SEO pack; English version where produced.
3. ☐ Episode page live on the site (template rules above) + index.html link + sitemap.xml updated.
4. ☐ Video description updated with the live episode-page URL.
5. ☐ Podcast feed entry published from the same master, show notes mirroring the links.
6. ☐ Hala Short cut from the episode, pointing to the full episode + playlist (collaborator rule applies).
7. ☐ Pinned comment live on the video.

## 6. Measurement

- **YouTube Analytics → Traffic source: YouTube search** — impressions and CTR per episode against its primary query (Section 2). The query an episode was built for is the query it is judged on.
- **Site referrals:** YouTube → site clicks (UTM not needed; watch referrer in any simple analytics) and site → YouTube click-throughs from embeds and links.
- **Watch hours:** the channel stood at **235 of 4,000** Partner Program hours on 22 Dec 2026 (5,019 subscribers, threshold met). Long-form episodes are the watch-hours engine; the Qasas series + Foundations flagship are the two pillars. Review monthly against the 4,000 gate.
- **Playlist growth:** episodes published vs planned (23 in sequence + أصحاب الكهف launch special re-slotting at seq 20), playlist adds/saves per episode.

## 7. Honest limits

- Backlinks between owned properties support discovery and help search engines connect the series into one entity — they **do not guarantee ranking** on YouTube or Google. Ranking follows watch time, retention and real demand for the queries.
- No bought links, no link exchanges, no comment spam, no keyword stuffing. Every link in this system is owned or earned.
- The completeness claim is only an asset while it stays true: the series must actually proceed in Ibn Kathir's order, episode by episode, with verified citations. One wrong citation damages the whole series' credibility — the citation rule outranks every deadline.
- Expect Content ID claims on the Husary verse segments. They do not block episodes; the series launches as free dawah / audience-building, with money expected from the funnel, not verse ad revenue. The channel is not yet in the Partner Program (watch hours are the gate).
