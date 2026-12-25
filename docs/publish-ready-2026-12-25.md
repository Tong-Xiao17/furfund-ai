> **已被取代（2026-12-25 第 9 輪註記）：** 下方「公開版落差」描述的是第 3 輪發布前狀態；公開網站/GitHub 其後已同步至第 8 輪，舊數字 0.683 等只作歷史紀錄。現行狀態見 `docs/release-package-round9.md`。

# PetFinder 發布前準備（2026-12-25，Rosana 核准推進後本機完成）

狀態：本機準備完成；**未更新公開網站/GitHub/公開 Notebook、未上傳 YouTube、
未正式提交 Writeup**。公開更新與正式提交須 Rosana 另行同意（原暫停決定）。

## 本輪實測證據
- `tests/test_api.py` 通過：長住模型 n=14,993、OOF AUC 0.6696、
  rule baseline 0.5716、範例風險 0.7895。
- `tests/test_longstay.py` 通過：senior 0.7766、young 0.59。
- `tests/test_match.py` 通過：合成媒合 AUC 0.6211（僅管線檢查）。
- Writeup 定稿 `docs/writeup-final.md`（約 1,390 字，上限 1,500），
  影片連結欄仍待填；正式提交等 Rosana 再說。
- 3 分鐘影片：分鏡旁白稿 `docs/video-script-3min.md` 已定稿；
  本輪產出字幕版草稿影片 `docs/video-draft/furfund-ai-3min-draft.mp4`
  （2:50、投影片＋英文字幕、無旁白），供 Rosana 審內容與節奏。
  正式版建議螢幕錄影本機 demo＋英文旁白，YouTube 上傳用 Rosana 帳號。

## 公開版落差（發布時須一併同步）
- 公開網站 `docs/index.html` 仍為舊版：長住 AUC 0.683／11,537 筆
  （已停用數字），且無長住風險第一區。發布前須同步第 3 輪：
  AUC ensemble 0.678／部署邏輯 0.670／n=14,993、Austin 0.776，
  合成示範標示保留。
- GitHub repo 與 Kaggle 公開 Notebook 同步第 3 輪程式與指標，
  封面圖若含舊數字須重做。

## 等 Rosana 拍板
1. 是否同意更新公開網站/GitHub/公開 Notebook 至第 3 輪？
2. 影片正式版：螢幕錄影＋旁白錄製後，是否上傳 YouTube（她的帳號）？
3. Writeup 正式提交維持等她再說，不自行送出。
