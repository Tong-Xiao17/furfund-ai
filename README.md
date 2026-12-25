# PetFinder.my AI Fur Good — 規劃（2026-12-22 第一輪）

- 狀態：已加入 Kaggle 並接受規則；提交期限 2027-03-01 07:59 GMT+8
- Kaggle 身分驗證已由 Rosana 本人完成（2026-12-24）；尚未提交比賽
- 交付物：可實測數位募款系統、公開可重現且含真實 ML 的 Notebook、
  Writeup（約 1,500 字）、約 3 分鐘影片
- 禁止：抓取 PetFinder.my 站台／App／API、複製即時領養清單

## 概念（草案，待 Rosana 確認方向）
「領養媒合＋募款」雙引擎：
1. 領養媒合：使用者填生活條件（住家型態、活動量、經驗、過敏），
   ML 模型依動物特徵（年齡、體型、能量、親人程度等公開資料集欄位）
   預測媒合分數並排序，附可解釋理由。
2. 數位募款：依媒合結果與收容所需求（飼料、醫療、絕育）產生
   個人化募款頁與建議金額；捐款意圖模型預測轉換率，
   A/B 文案以模型分數選版。金流只做 demo（測試模式），不真收款。

## ML Notebook 規劃（公開資料、不用 PetFinder.my 抓取）
- 資料：Kaggle 公開的 PetFinder.my Adoption Prediction 資料集
  （2019 年競賽公開資料，與本次禁止抓取即時站台不同；
  使用前須再確認本次規則是否允許，列為待查核）
  或 Austin Animal Center 等公開收容所開放資料。
- 模型：梯度提升樹（LightGBM／sklearn HistGradientBoosting）
  預測領養速度／媒合分數；含特徵工程、交叉驗證、SHAP 解釋。
- 可重現：固定隨機種子、requirements、資料下載腳本、一鍵執行。

## 系統架構
- 前端：靜態頁＋表單（媒合問卷、募款頁 demo）
- 後端／推論：Notebook 訓練出的模型匯出，輕量 API 或前端推論
- 影片：3 分鐘 demo 流程（問卷 → 媒合結果 → 募款頁 → 模型解釋）

## 時程（ITU 1/14 後全力推進）
- 1 月中：確認資料集可用性、Notebook baseline
- 1 月底：媒合模型 v1＋募款頁原型
- 2 月中：Writeup 草稿、影片腳本與錄製
- 2/28 前：最終檢查與提交（預留緩衝，不壓線）

## 待 Rosana
1. Kaggle 身分驗證（本人）
2. 概念方向是否照此，或想換主題（例如純募款、志工媒合）

## 2026-12-22 加速第一版原型（已實測）
- 產品名暫定 FurFund AI：ML 依急迫性、醫療需求、故事/照片品質、社會證明、捐款者親和度等，預測捐款轉換率並選期望值最高的建議金額與文案版。
- 前端：`app/index.html`；後端：`app/server.py`（Python 標準函式庫，`python3 app/server.py 8765`）。
- API：`/api/health`、`/api/campaigns`、`/api/recommend`、`/api/donate`；付款僅模擬，不真收款。
- ML：`ml/model.py` 以固定種子合成 6,000 筆 session，logistic regression＋交互作用；80/20 holdout AUC 0.7276（此為舊版數字，已被 2026-12-25 第 8 輪新模型取代：AUC 0.7236、log loss 0.4542、Brier 0.1468、top-decile lift 2.154，合成資料、含捐款者類型假設敏感度）。資料為合成原型資料，未抓取 PetFinder.my、未複製即時清單，指標不代表真實募款提升。
- Notebook：`notebook/furfund-ai.ipynb`（自包含合成資料、訓練、驗證、推薦與限制）。
- 文件：`docs/writeup-outline.md`、`docs/demo-script.md`。
- 驗證：`python3 tests/test_api.py` 通過 health、campaigns、模擬捐款。
- 尚未完成：公開部署 live demo、公開 GitHub/Kaggle Notebook、封面/截圖、3 分鐘影片、正式 Writeup、Kaggle 身分驗證、真實合規資料校準與 A/B test。

## 2026-12-23 每日推進：領養媒合第二引擎
- 新增 `ml/match.py`：領養者×動物配對特徵（8 項契合度）、硬性排除（過敏、獨處時數vs分離焦慮、經驗vs照護需求、住家大小）、logistic regression 媒合分數與每項貢獻理由；動物目錄為 6 隻虛構示範動物，未抓取 PetFinder.my、未複製即時清單。
- 合成資料 8,000 筆（正例率 0.5355）、80/20 holdout：AUC 0.6211（baseline 0.5）、log loss 0.6683（baseline 0.6892）、Brier 0.2378、top-decile lift 1.327；指標僅證明管線可運作，不代表真實媒合效果。模型存 `ml/match_model.json`。
- API 新增 `GET /api/animals`、`POST /api/match`（回排名、理由、排除原因）；`tests/test_match.py` 與既有 `tests/test_api.py` 皆通過（測試改為等待伺服器就緒，因 ITU 重排佔滿 CPU 時啟動較慢）。
- 尚未完成不變：公開部署、公開 Notebook/GitHub、封面截圖、3 分鐘影片、正式 Writeup、Kaggle 身分驗證（Rosana 本人）、真實合規資料校準。未正式提交、未付款。

## 2026-12-24 每日排程：Writeup 草稿 v1
- 新增 docs/writeup-draft.md：英文正式草稿，正文約 866 字（上限 1,500，留空間給部署與影片連結），含問題、雙引擎產品、合成資料模型指標（當時募款 AUC 0.7276，已被第 8 輪 0.7236 取代；媒合 AUC 0.6211，明確標示僅驗證管線非真實提升）、影響與單位經濟、限制與下一步。
- tests/test_api.py 與 tests/test_match.py 本輪重跑皆通過，指標與先前一致。
- 尚未完成不變：公開部署、公開 Notebook/GitHub、封面截圖、3 分鐘影片、Kaggle 身分驗證（Rosana 本人）、真實合規資料校準。未正式提交、未付款、未抓取 PetFinder.my。

## 2026-12-24 拉品質：真實資料驗證＋Writeup 定稿
- 真實資料（此段數字已被 2026-12-25 第 3 輪取代，見下方）：當時用 PetFinder.my mini 11,537 筆得長住 AUC 0.683；現行數字為 Kaggle 競賽掛載歷史資料 14,993 筆、ensemble AUC 0.678／部署邏輯模型 0.670，Austin 42,196 筆 AUC 0.776。
- 誠實範圍：驗證募款 targeting 與動物端 adoptability prior；捐款轉換與領養者媒合仍需試點第一方資料＋A/B test。
- Writeup 定稿 docs/writeup-final.md（1,112 字）；影片腳本 docs/video-script-3min.md（螢幕錄影＋旁白，AI 生成預設 0 支）。
- 身分驗證已完成；公開 demo/repo/notebook 已發布。

## 2026-12-24 補強：試點招募計畫＋demo 媒合強化
- 新增 docs/pilot-recruitment-plan.md：3–5 家小型收容所招募管道與條件、捐款轉換與媒合相容性 A/B test 設計與樣本數估計（2% 轉換偵測 10% 相對提升需約 80,600/組，誠實標示試點僅能偵測大效果）、倫理與資料同意、成功門檻與停止規則。誠實標示尚未招募到試點。
- Writeup 定稿加入試點計畫段（1,351 字，未逾 1,500 上限）。
- demo 媒合流程強化：評審可輸入過敏/住家/活動量/經驗/獨處時數/親人/美容/偏好年齡/醫療照護，硬性排除附原因、排名附理由與下一步（預約見面/贊助），含三組範例情境；JS 權重與 ml/match_model.json 一致，本機驗證排名與 Python 版相同。

## 2026-12-25 第 3 輪（本機完成，未發布、未提交）
- 真實資料來源更正：PetFinder.my 長住驗證改用 Kaggle 競賽掛載的歷史
  starter 資料（14,993 筆，規則 B.6 允許 Kaggle-hosted 歷史資料集），
  ensemble 5-fold AUC 0.6779、rule baseline 0.5716；舊 TensorFlow
  petfinder-mini（AUC 0.683、11,537 筆）已停用、不再報告。
- 長住模型接進產品主要位置：`ml/longstay.py`＋`ml/longstay_model.json`
  （Kaggle 私人 kernel 訓練匯出的邏輯迴歸權重，5-fold AUC 0.6696），
  首頁第一區輸入動物→風險＋原因，募款活動依風險排序。
  捐款建議與領養媒合保留，畫面/API/影片稿/Writeup 皆標合成示範。
- 影片分鏡稿 `docs/video-script-3min.md`（中英對照）、功能對照表
  `docs/feature-status-table.md`、成本算式 `docs/cost-model.md`
  （變動約 US$0.032、含網域約 US$1.03／1,000 人／月，對照 US$5 上限）。
- Writeup `docs/writeup-final.md` 全文 1,390 字（上限 1,500）。
- Notebook 私人副本在 Kaggle 從頭跑通（當時合成 0.7276、PetFinder 0.6779、
  Austin 0.7757）；其後公開網站/GitHub 已同步至第 8 輪（2026-12-25），
  公開 Notebook 合成段仍為舊版，待第 9 輪發布包同意後更新。

## 2026-12-25 第 4 輪（本機準備發布包，未發布、未提交）
- GitHub 現況釐清：本機專案目錄不是 git repo；遠端 main 最新為
  691fc77，含第 3 輪前段的 Writeup／cost-model／Notebook，但不含
  長住模型、app 新版與公開網站新版。差異清單與 SHA-256 見
  `docs/release-package-round4.md`。
- 品種／毛色代碼換成名稱並補下拉（權重不變）；查核 kernel 已跑完，
  競賽掛載內沒有 breed_labels／color_labels 檔，對照來源與
  「Other vs 實際品種」實測差異見發布包清單。
- 公開網站 `docs/index.html` 本機改為靜態長住風險版（內嵌權重，
  GitHub Pages 無後端也能評分）；封面圖與指標圖重做為
  0.678／0.670／n=14,993。以上皆未推送、未同步公開版。
- 錄影步驟：`docs/recording-steps-round4.md`。

## 2026-12-25 第 8 輪（已公開）與第 9 輪（本機準備，未發布）
- 第 8 輪修正建議金額永遠 RM120：合成生成器加入明寫的假設價格敏感度
  （首次訪客對高金額較敏感、回訪捐款者較能接受高金額；係數是假設、
  不是真實發現），公開頁第二區加捐款者類型選單。合成 holdout
  AUC 0.7236、log loss 0.4542（基準 0.5079）；首次訪客三卡
  RM50／RM80／RM50，回訪者三卡皆 RM120（新模型計算值）。
  Writeup 已同步（AUC 0.724、合成示範說明），字數 1,454。
- 第 9 輪清掉公開面舊數字：證據 JSON、錄影步驟、功能對照表、
  影片稿清單、Notebook 合成段與本 README 的舊 AUC 0.7276／
  RM120／43.5% 等改為現行值或標明已被取代，見
  `docs/release-package-round9.md`。未發布、未提交比賽；
  影片連結維持待補。
