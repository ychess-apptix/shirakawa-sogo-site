# 白川総合企画 corporate site

Status on 2026-12-21. Target launch: **Wednesday 2026-12-30**.

## How to see the site

**Live review copy: https://ychess-apptix.github.io/shirakawa-sogo-site/**

It is hidden from search engines until launch. To update it after a change: `python site-src/build.py`, then `sh site-src/publish-review.sh`.
Grey boxes and dotted 「確認中」 labels mark content we are still waiting for (listed below).

To look at it offline: **Code → Download ZIP**, unzip, and open `site/index.html` in Chrome.

## What has been done

**Decisions**
- Logo 19 approved by Ando at the decision board (2026-12-17). Files are in `logo-19/`.
- Wireframe C (「住まいの一生」) confirmed as the site direction at the weekly meeting (2026-12-18).

**Site (15 pages, ready to review)**
- Front page: the 3D house with the five life stages (調べる・建てる・彩る・揃える・支える), linked to every service.
- サービス一覧 and five service pages: 建築・土木, 造園・外構, 測量・地質調査, 資材・住宅関連商品, 保険.
- 企業情報, 事業部, トップメッセージ, 会社概要, 採用情報, お問合せ (with a sent page), プライバシーポリシー.
- All copy is from the client's v2 manuscript (2026-12-10). Changes made for legal or accuracy reasons are listed in `site-src/README.md`.
- Works on phones (checked at 360 px wide), keyboard and screen readers. Logo 19 is used for the header, favicon and app icons.

**Images**
- 27 illustrations in the front page's line-drawing style: service leads, policies, flows and example projects.
- 9 stand-in photos (staff at work, office, team, recruiting), each labelled 写真はイメージ. No faces are shown. They are to be replaced by real photos when available.
- Image list, reuse map and shoot list: `site-src/images.md`.

## What is needed for the 12/30 launch

### From the client: corporate data (needed by Wed 12/23)

| Item | Where it appears | Now shows |
|---|---|---|
| Phone number | Header, footer, every contact band | 00-0000-0000 |
| Office hours | Same | 平日 9:00–18:00 (please confirm) |
| 建設業許可 number and type | 会社概要, licence block on every page | 確認中 |
| 建築士事務所登録 number | Same | 確認中 |
| Insurance agency: registration number, insurers handled, 乗合 or 専属 | 保険 page, 会社概要 | 確認中 |
| 勧誘方針 (sales policy) text | 保険 page, privacy policy | 確認中 |
| Contact point for personal-data requests | プライバシーポリシー | 確認中 |
| Job terms: salary range, holidays, trial period, social insurance, 変更の範囲, smoking policy | 採用情報 | 確認中 |
| Email address that receives enquiries | お問合せ form | not set |

### From the client: approvals (by Thu 12/24)

- Insurance premium figures: approved by the insurers, or left off the site.
- 医療機器 vs 健康関連商品: depends on their 届出/許可 status. The site says 健康関連商品 until confirmed.
- Example projects (CASE 01–03): real (with facts and photos) or kept as 事例イメージ.
- Staff comments: written consent from each person, or they stay anonymous.
- Representative's portrait (関根 弘貴) for トップメッセージ. This cannot be generated.

### Decisions for launch (by Thu 12/24)

- Domain name, and hosting with WordPress admin access.
- Whether 12/30 launches the WordPress version, or the finished static site first with WordPress in January (see the plan).

## Plan

| Date | Step | Who |
|---|---|---|
| Mon 12/21 | Site and repo shared for review | Chess |
| Wed 12/23 | Review comments in and corporate data received | Ando, Chikuma, client |
| Thu 12/24 | Domain, hosting and WordPress access decided | Ando |
| 12/24 – 12/28 | WordPress theme built on staging with the real data | Chess |
| Mon 12/28 | Final review on staging | Ando, Chikuma |
| Tue 12/29 | Fixes, form test, search-engine setup | Chess |
| **Wed 12/30** | **Launch** | |

If the corporate data arrives after 12/23, WordPress cannot be finished by 12/30. The fallback is to launch this static site on 12/30 with the data filled in (it runs on any host) and move to WordPress in January.

## Repository layout

| Path | What it is |
|---|---|
| `site/` | The built site: open `site/index.html` |
| `site-src/` | Source: copy (`content.py`), templates (`build.py`), styles, images. Rebuild with `python site-src/build.py` |
| `website/c-3d/` | The 3D front page source |
| `logo-19/` | Approved logo files and icons |
| `BRAND.md`, `website/DESIGN.md` | Brand and design rules |
| `site-plan.html`, `wireframes/` | Site plan and the A/B/C wireframes |
