# FurFund AI 功能對照表（第 3 輪，2026-12-25）

對照 `docs/writeup-final.md` 提到的每個功能：已做出來／規劃中，附程式位置。
規劃中的功能在 Writeup 與影片稿都不得寫成已完成。本機版（`app/`）為準；
公開網站／GitHub／公開 Notebook 尚未更新，等 Rosana 同意後才發布。

| Writeup 提到的功能 | 狀態 | 程式位置／證據 |
|---|---|---|
| 長住風險模型：輸入動物→風險＋主要原因 | 已做出來 | `ml/longstay.py` `score_longstay()`；`POST /api/longstay`（`app/server.py`）；首頁第一區表單（`app/index.html` `#longstay`） |
| 長住風險決定募款優先順序 | 已做出來 | `app/server.py` `campaign_view()`＋`/api/campaigns` 依 `longstay_risk` 排序並給 `fundraising_priority_rank`；首頁第二區顯示 Priority # |
| 長住模型真實資料驗證（Kaggle 歷史資料、5-fold CV、baseline、子群） | 已做出來 | `ml/kaggle_petfinder_validation.py`；`ml/real_data_metrics.json`；產品推論權重由 `ml/train_longstay_kaggle.py` 在 Kaggle 訓練匯出至 `ml/longstay_model.json` |
| Austin 領養預測驗證（adoptability prior 的證據） | 已做出來（僅驗證，未接進媒合排名） | `ml/real_data_validation.py` `austin_adoption()`；`ml/real_data_metrics.json`。媒合排名目前不含此 prior，Writeup 已改為規劃中 |
| 募款建議金額（期望值最高）＋文案版 | 已做出來（合成資料示範，畫面已標示） | `ml/model.py` `recommend()`；`POST /api/recommend`；首頁第二區標「synthetic-data prototype」 |
| 建議金額上限 | 已做出來（固定選項 RM10–120） | `ml/model.py` `recommend()` 選項清單 |
| 緊急個案 override（不低估急案） | 規劃中 | 無程式；Writeup 已標 planned |
| 保留曝光給難安置動物 | 部分已做：長住優先排序已做；固定保留比例規劃中 | 排序見上；保留比例無程式 |
| 捐款前費用揭露 | 已做出來（demo 揭露文案）；真實費率揭露規劃中 | `app/server.py` `/api/donate` `fee_disclosure`；首頁第二區說明 |
| 模擬結帳（不真收款） | 已做出來 | `app/server.py` `/api/donate` `simulated_success` |
| 持牌金流、只結算給驗證收容所、稽核紀錄、退款流程 | 規劃中 | 無程式；Writeup 已標 production plan |
| 防濫用：驗證帳號、rate limit、bot 檢查 | 規劃中 | 無程式；Writeup 已標 planned |
| 訂閱／百分比收費商業模式 | 規劃中 | 無程式；Writeup 已標 planned |
| 領養媒合：問卷→硬性排除（附原因）→排名（附理由） | 已做出來（合成資料示範，畫面已標示） | `ml/match.py` `rank_matches()`／`hard_constraint_violations()`；`POST /api/match`；首頁第三區 |
| 媒合分數結合動物端 adoptability prior | 規劃中 | Austin 驗證已做（見上），但未接進 `rank_matches()` |
| 媒合成功回流募款（領養者變捐款者） | 規劃中 | 無程式；Writeup 已標 planned |
| 合成資料指標（募款 AUC 0.7236（第 8 輪新模型）、媒合 AUC 0.6211） | 已做出來，僅管線檢查 | `ml/model.json`、`ml/match_model.json`；畫面／影片稿／Writeup 皆標 synthetic |
| 每 1,000 使用者成本算式 | 已做出來 | `docs/cost-model.md`；Notebook 第 2 節可重算 |
| 試點招募＋A/B test | 規劃中（尚未招募） | `docs/pilot-recruitment-plan.md`；Writeup 明示 no pilot recruited yet |
| 校準／漂移／公平監測 | 規劃中 | 無程式；Writeup 列 next steps |
| 3 分鐘示範影片 | 稿已完成，錄影未做 | `docs/video-script-3min.md`；錄影上傳用 Rosana 帳號、由她決定 |
| 公開 demo／GitHub／公開 Notebook 更新至第 3 輪 | 未發布（等 Rosana 同意） | 本機 `app/` 已完成；公開版仍為舊版（長住 AUC 0.683 舊數字），發布前須同步 |
