# PetFinder 第 8 輪發布包清單（2026-12-25，本機準備，未發布）

狀態：**只留在本機、未推送、未同步公開網站／GitHub／公開 Notebook、
未提交比賽。** 等 Rosana 同意（原話＋時間＋版本檔名
`release-package-round8.md`）後才發布。

## 本輪改了什麼

建議金額永遠 RM120 的修正。重現：舊模型隨機 20,000 組輸入
（seed 20251225）建議金額 20,000 次全是 RM120。根因有二：
合成生成器的金額效果太弱（-0.012 logit/RM、沒有捐款者類型×金額
關係），期望值（轉換率×金額）一路升到上限；舊的固定步長梯度下降
也沒收斂，把金額敏感度壓向零。

- 生成器加入明寫的**假設**價格敏感度（不是真實發現）：
  每 RM 敏感度 = 0.040 − 0.020×donor_affinity − 0.015×returning_donor，
  回訪捐款者另 +0.25 logit。首次訪客對高金額較敏感、回訪者較能
  接受高金額；係數寫在 `ml/model.py` 的 `ASSUMPTIONS` 與
  `ml/model.json` 的 metrics 裡，沒有直接指定任何一張卡的金額。
- 模型加 `returning_donor` 特徵與金額×捐款者類型、金額×親和力
  互動項，改用 Newton/IRLS 弱 ridge 訓練（確定性收斂）。
- 新指標（合成資料，6,000 筆、80/20 holdout）：AUC 0.7236
  （基準 0.5）、log loss 0.4542（盛行率基準 0.5079）、
  正例率 0.2165。20,000 組隨機輸入建議金額分布：
  RM30 有 6,978、RM50 有 8,483、RM80 有 3,046、RM120 有 1,493；
  首次訪客 30/50/80、回訪者 50/80/120；同一輸入換成回訪者，
  建議金額從不變低（20,000 組全數檢查）。
- 期望值對照（合成資料、模型預測，非真實捐款）：建議金額平均
  期望值 RM8.829，固定 RM30 為 RM6.433。這只證明推薦器用上了
  假設的敏感度結構，不是真實提升證據。
- 公開頁第二區加「捐款者類型」選單（首次訪客／回訪捐款者），
  金額與預估轉換率即時由嵌入權重計算（不再寫死 RM120／43.5% 等），
  轉換率旁標明 synthetic data；募款順序仍只由長住風險決定
  （Bao、Milo、Luna 不變）。首次訪客：Bao RM50（24.3%）、
  Milo RM80（29.5%）、Luna RM50（28.2%）；回訪者三張皆 RM120
  （23.5%／51.1%／28.9%）。第一區（預設狗 78%、0.678／0.670）與
  第三區（Main reasons）未改。
- app 端同步：`/api/campaigns?donor_type=first_time|returning`、
  `/api/recommend` 接受 `donor_type`，app 頁面同加選單。
- Writeup：AUC 0.73 換成 0.724（附 log loss 與基準）；明寫金額
  建議是合成資料示範、捐款者類型差異來自假設；刪無來源的
  「roughly a month of food for a small shelter」；Next steps 刪
  「record the 3-minute walkthrough and submit」並重新編號；
  影片連結維持待補。字數 1,454（上限 1,500）。

## 檔案清單（本機 SHA-256，2026-12-25）

| 檔案 | 改動摘要 | 本機 SHA-256 |
|---|---|---|
| `ml/model.py` | 生成器假設敏感度＋returning_donor＋互動項＋Newton 訓練 | `ceaf1a148194c83203164306fce82a8e8d5fde27a9df3337fcc559caa686cf9a` |
| `ml/model.json` | 重訓權重與指標（含假設與期望值對照） | `380ccf0a71e6125ae835368688c5051f706ed09412d0bd9b8177b41939f7ec64` |
| `app/server.py` | campaigns／recommend 接受 donor_type，順序不變 | `c65e22ef74d794389dd634d30863263559abe2bdf9e7e0e3dfda8334797de0ad` |
| `app/index.html` | 第二區捐款者類型選單 | `e791291ce12574fbee67845ff74fb62a4fe0eb8812ac3e0d01708e9c5ae0984c` |
| `docs/index.html` | 公開頁選單＋嵌入權重即時計算，第一／三區未改 | `905c70f4e74fed304751c90ea537ba1480a1e8cc1ed4b5c89ff2eadde7bdd39e` |
| `docs/writeup-final.md` | AUC 更新、合成示範說明、刪無來源句、Next steps 重編 | `35e964096300cb37f86b9ffa9c6fe4e81009a7207ba4502566ed96ba17a21895` |
| `tests/test_donor_ask.py` | 新增：至少 3 種金額、回訪不反向、卡片差異、第一／三區標記 | `1f2fce32683aadfd2e60a2ae86e41570fa9b3b8b6da1fc2986a311ca17eaed45` |
| `docs/assets/round8-donor-first-time.png` | 第二區首次訪客預覽圖（PIL 渲染，非瀏覽器截圖） | `d2200be67c1f5f622e8690770e35a44d539fedfc838a2e6c1122b619038c399c` |
| `docs/assets/round8-donor-returning.png` | 第二區回訪捐款者預覽圖（PIL 渲染，非瀏覽器截圖） | `d860fd04f23d937d050fd10482bb53be64ebc4269992f851d8e8dcd392760ee2` |

本清單 `docs/release-package-round8.md` 本身的 SHA-256 不列在
自己表內（自我參照），發布時以檔案實際雜湊為準，回報中另附。

發布時排除：`docs/video-draft/`、`data/raw/`、`__pycache__`。

## 測試證據（本機，2026-12-25）

- `tests/test_donor_ask.py`、`tests/test_longstay.py`、
  `tests/test_longstay_reasons.py`、`tests/test_match.py`、
  `tests/test_api.py` 全數通過。
- docs JS 以 Node 實跑：第一區預設狗 78%，第二區順序
  Bao（78%）、Milo（76%）、Luna（62%），兩種捐款者金額與
  Python 模型一致，第三區排名與 Main reasons 不變。
- 本機 API 實測：兩種 donor_type 順序相同、金額如上；
  `/api/recommend` 兩種 donor_type 結果不同且方向正確。
- 預覽圖誠實標示：本機無瀏覽器截圖工具，兩張圖是依
  `docs/index.html` 計算值以 PIL 渲染的預覽，不是瀏覽器截圖。

## 未做／等 Rosana

- 本包發布：等 Rosana 同意（原話＋時間＋`release-package-round8.md`）。
- 錄影、YouTube 上傳、Kaggle 身分驗證、提交比賽：未做。
