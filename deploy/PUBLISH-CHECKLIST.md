# PetFinder 公開部署包（2026-12-24 備妥，待 Rosana 確認連結定稿）

## 選定路徑（免費、不需信用卡）
1. **Live demo 首選：Hugging Face Spaces（Docker）** — `deploy/hf-space/`
   已含 Dockerfile（port 7860）、Space README、app+ml。
   發布：HF 建立 Space（Docker）→ 上傳此資料夾 → 連結形如
   `https://huggingface.co/spaces/<帳號>/furfund-ai`。
2. **程式碼：GitHub Tong-Xiao17 公開 repo** — 整個專案（排除 __pycache__），
   連結形如 `https://github.com/Tong-Xiao17/furfund-ai`。
3. **Notebook：Kaggle 公開 Notebook** — `notebook/furfund-ai.ipynb` 上傳後設公開，
   或 GitHub repo 內連結替代。

正式公開前須 Rosana 確認連結定稿（2026-12-23 拍板），故本輪只備包未發布。

## Writeup 連結欄位（定稿時填入）
- Live demo: （待發布）
- Code: （待發布）
- Notebook: （待發布）
- Video: （待錄製，腳本 docs/demo-script.md）

## 截圖清單
- [x] 封面圖 docs/assets/cover.png（程式生成）
- [ ] Live demo 首頁截圖（發布後補）
- [ ] 媒合結果截圖（發布後補）
- [ ] Notebook 指標截圖（發布後補）

## 還缺
- Rosana 本人 Kaggle 身分驗證
- 3 分鐘影片錄製
- Writeup 定稿（草稿 v1 約 866 字）
- 真實合規資料校準與 A/B test（賽後/試點）

## 發布結果（2026-12-24 Rosana 核准）
- Live demo: https://tong-xiao17.github.io/furfund-ai/ （GitHub Pages，匿名 200）
- Code: https://github.com/Tong-Xiao17/furfund-ai （公開，匿名 200）
- Notebook: https://www.kaggle.com/code/rosanaaa/furfund-ai-synthetic-data-demo （公開，匿名 200，執行 COMPLETE）
- HF Space: 未發布，API 建立回 403（憑證無建立 Space 權限）；需 write 權限 token 或手動建 Space 後上傳 deploy/hf-space
