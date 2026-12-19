# Pactivate Learning Hub 撰寫指南

文章是靜態 HTML，由 `build.py` 產生（只用 Python 標準函式庫）。`_src/` 以底線開頭，GitHub Pages 預設不發布。

## 1. 新增一篇文章
1. 在 `_src/posts/` 新增 `<slug>.html`，檔名就是網址：`/pactivate/blog/<slug>/`。slug 用小寫英文與連字號，發布後不要改。
2. 開頭放 meta，下面直接寫內文（從 `<p>` 或 `<h2>` 開始，不要寫 H1）：

```html
<!--meta
{"title":"H1 標題","seo_title":"<title> 用的標題","description":"meta description",
 "summary":"卡片與文章開頭摘要","category":"學習習慣","date":"2027-01-05","order":1,
 "image":"assets/xxx.webp","alt":"圖片內容描述",
 "related":["slug-a","slug-b"],"draft":true}
-->
<p>內文…</p>
```
- 選填 `"youtube": "https://youtu.be/…"` 和 `"youtube_title"`：文章末尾出現影片區塊，沒填就不顯示。只嵌自己有權使用或官方公開的影片。
- 核取清單用 `<ul class="checklist">`，項目開頭放 ☐。

3. 查證完成後拿掉 `"draft": true`。草稿不會產生頁面、不進列表與 sitemap。
4. 執行 `python3 pactivate/blog/_src/build.py`。

不要手改 `blog/index.html`、`blog/<slug>/index.html`，以及首頁和 sitemap 中 `:start` / `:end` 之間的內容，下次 build 會覆蓋。
下架文章時，改成草稿或刪除來源後，另外刪掉 `blog/<slug>/` 資料夾。

## 2. 位置
| 內容 | 檔案 |
| --- | --- |
| 版型、CTA、分類 | `_src/build.py` |
| 樣式 | `blog.css` |
| 文章來源 | `_src/posts/` |

分類只有四個（`CATEGORIES`）：全民英檢與英文學習、親子教育、手機使用管理、學習習慣。
首頁顯示日期最新的 3 篇；同一天以 `order` 小的在前。

## 3. 封面圖
放在 `pactivate/assets/`，WebP，3:2（建議 960×640）。只用自己有權使用的圖片。`alt` 描述畫面內容。

## 4. 更新全站產品 CTA
改 `build.py` 最上方的 `CTA`，再 build。App 上架後把 `button`、`url` 換成經過驗證的 App Store 連結；
首頁的「即將推出」按鈕、meta description、JSON-LD 不由 build 產生，要另外改 `pactivate/index.html`。

## 5. 發布前檢查
- [ ] 事實有官方或可靠來源，附連結與查閱日期；查不到就不寫，或維持 draft
- [ ] 沒有虛構統計、見證、專家身分；不保證分數或成效
- [ ] 提到 Pactivate 時揭露自家產品，且功能描述與目前 App 一致（限制可能被繞過；自訂任務是自行打勾）
- [ ] 不暗示與 LTTC、ETS、Apple 有合作
- [ ] title、description 各篇不同；只有一個 H1；H2/H3 有層次
- [ ] `related` 2–3 篇且連結可開啟
- [ ] 寬表格包在 `<div class="table-wrap">`

## 6. 預覽與部署
```bash
cd ~/Developer/micavo
python3 -m http.server 8000      # 開 http://localhost:8000/pactivate/blog/
```
部署就是推上 GitHub（確認內容後才做）：
```bash
git status   # 只加入這次要發布的檔案
git add pactivate/blog pactivate/index.html sitemap.xml
git commit -m "pactivate: ..."
git push
```

## 7. 請 Claude Code 寫新文章
「依 pactivate/blog/_src/BLOG_GUIDE.md，寫一篇關於 ___ 的文章，先設為 draft。」

## 定期複查
考試日期、費用、規定（GEPT）與 iPhone 選單名稱（Apple）會變，改版時更新 `updated` 欄位。
