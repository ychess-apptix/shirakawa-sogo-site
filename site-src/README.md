# 白川総合企画 corporate site: source

Static site built from the decided top-page wireframe C (「住まいの一生」), `BRAND.md`,
`website/DESIGN.md`, the site plan and the v2 manuscript (2026-12-10).

```
python site-src/build.py     # writes site/ (15 pages)
```

- `content.py`: all copy, from the manuscript. Company facts (phone, hours, licence numbers) live in `CO`, so each is changed in one place. Manuscript edits made to answer the site-plan redline are marked `# REDLINE`.
- `build.py`: page templates A–F (home, index, service detail ×5, corporate content, form, legal text).
- `assets/site.css`, `assets/site.js`: shared styles and small enhancements (menu, stage tabs, Q&A accordions, in-page nav, form validation).

## Before launch

- Phone number (`CO['tel']`) and office hours: placeholders.
- 建設業許可, 建築士事務所登録, 保険代理店 registration, 取扱保険会社, 乗合/専属, 勧誘方針 text: shown as 「確認中」.
- Images: 27 illustrations are in (list, reuse and prompts in `site-src/images.md` and `images/prompts.py`; originals in `images/raw/`, made with ChatGPT). After changing one, run `python site-src/images/make.py`, then the build. The grey slots still left are the **real photos** (people, office, representative, map): shoot list in images.md. To fill one, add its id to `ALT` in build.py and pass `img=` to `ph()`.
- Cases are labelled 事例イメージ and staff quotes use illustrations until confirmed real and consented.
- Insurance premium figures are held back until the insurers approve them; 医療機器 is shown as 健康関連商品 until its 届出/許可 status is confirmed.
- Recruit: salary range, holidays, trial period, 変更の範囲 and smoking policy rows are 「確認中」.
- Contact form: set `data-endpoint` on `#contact-form` (contact page) to a form service or function; until then it validates and asks people to phone.
- Domain: add canonical URLs, absolute OGP/breadcrumb URLs, sitemap.xml and an OGP image once it is known.
- Fonts load from Google Fonts; the plan calls for self-hosted, subset fonts at launch.
