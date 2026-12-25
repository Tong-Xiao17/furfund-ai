# PetFinder 第 9 輪發布包清單（2026-12-25，本機準備，未發布）

狀態：**只留在本機、未推送、未同步公開網站／GitHub／公開
Notebook、未提交比賽。** 等 Rosana 在跟 Claude 的對話裡同意
（原話＋時間＋版本檔名 `release-package-round9.md`）後才推送。

## 本輪改了什麼

第 9 輪查核公開面舊數字（AUC 0.73／0.7276、RM120、43.5%、
34.5%、38.4%、「personalised ask」舊說法）後，把仍以現行內容
呈現的舊值改掉或標明已被取代。公開首頁與 Writeup 定稿本身
已是第 8 輪新版，不在本包內。

- 證據 JSON 以現行本機 API 重新產生：三卡首次訪客
  RM50（24.3%）／RM80（29.5%）／RM50（28.2%），舊三卡皆
  RM120 與 38.4%／43.5%／34.5% 消失；api-health 合成 AUC
  改為 0.7236。
- Notebook 合成段換成第 8 輪 `ml/model.py`（捐款者類型＋
  假設價格敏感度），本機實跑 cells 2–4 得 AUC 0.7236、
  log loss 0.4542，範例首次訪客 RM80／回訪者 RM120。
  GitHub 根目錄舊副本 `furfund-ai.ipynb`（含舊 AUC 0.683
  摘要）以同一新版覆蓋，不刪除檔案。
- README、功能對照表、影片稿清單、錄影步驟的舊 AUC／
  RM120 步驟改為現行值；writeup-draft、writeup-outline、
  publish-ready 加「已被取代」橫幅（歷史內容保留）。
- deploy/hf-space 的 model.py／model.json 同步第 8 輪，
  README 改 AUC 0.7236 並註明該副本不是已發布 demo。

不改（歷史或合法現行值）：release-package-round4/5/6/8 的
歷史敘述、`ml/model.py` 與 `tests/test_donor_ask.py` 說明舊
失敗模式的文字、回訪捐款者三卡 RM120（新模型計算值）、
Writeup 的「personalised vs generic ask」A/B 測試名稱與
試點計畫的 treatment 描述、Austin 子群 AUC 0.731／0.737。

## 檔案清單（本機 SHA-256，2026-12-25）

| 檔案 | 改動摘要 | 本機 SHA-256 |
|---|---|---|
| `README.md` | 舊 AUC 標取代、身分驗證狀態更正、加第 8/9 輪狀態 | `9cf73fdd2cd53b4928bdb6df28b5afbc4b30071232acddcdc848d4347bef1f4f` |
| `docs/evidence-round3/api-campaigns.json` | 現行 API 重產（首次訪客 RM50/80/50） | `8099e2ae9b84bf6653d484e6f80d21cedff1673f9d4237ab4fd9cef34bc5d0d3` |
| `docs/evidence-round3/api-health.json` | 現行 API 重產（合成 AUC 0.7236） | `f485545b9cfc673fabfbd8da86b03641956d518bec15ae86978844fe9f272ebb` |
| `docs/evidence-round3/api-longstay-senior.json` | 現行 API 重產（原因文字更新） | `85a482a59d3ba63efb5691f757fb3013cbd62d679c6a6dc7d9f849c5c316bfba` |
| `docs/recording-steps-round4.md` | 金額步驟改捐款者類型切換（RM50→RM120→RM50） | `d99460ad74f7ab923d063e16c4254a05cd9a31538cfe49fafa857ac2bbe6bcba` |
| `docs/writeup-draft.md` | 加已被取代橫幅 | `d718ffd7f78b664e007d62f7f51e2d6398d7133368b341c8777167ae23a38bd7` |
| `docs/writeup-outline.md` | 加已被取代橫幅 | `429ddcf70c86dcd6c32843180236b6ad3c3fb28fa3babe452f33a3e0ef090d5a` |
| `docs/publish-ready-2026-12-25.md` | 加已被取代橫幅 | `60b51eae58e7dccae0206a7172d7de7492cf1b10df115334a03fc35c6a0b2372` |
| `docs/feature-status-table.md` | 合成 AUC 改 0.7236 | `ac671bbf655875900aeb5b8077e63496c0c925d7bd9372bf293bf4cf2c714b49` |
| `docs/video-script-3min.md` | 清單合成 AUC 改 0.7236、Austin 0.776 | `64fcf0da7e9600ac1108ffa002a45c209c02fdbb90c4b9d64ad62c9ed07f49d5` |
| `deploy/hf-space/README.md` | AUC 0.7236＋非已發布 demo 註明 | `f139a4a3c4d5b038434c01162f297c025d36941902e2ecfdc5f550732a11e7b1` |
| `deploy/hf-space/ml/model.py` | 同步第 8 輪模型（與 `ml/model.py` 相同） | `ceaf1a148194c83203164306fce82a8e8d5fde27a9df3337fcc559caa686cf9a` |
| `deploy/hf-space/ml/model.json` | 同步第 8 輪權重（與 `ml/model.json` 相同） | `380ccf0a71e6125ae835368688c5051f706ed09412d0bd9b8177b41939f7ec64` |
| `notebook/furfund-ai.ipynb` | 合成段換第 8 輪模型＋捐款者類型範例 | `86efea38859c373f474aa8a4075b15b7b21b4d53788f19c0ea134480de5f329d` |
| `furfund-ai.ipynb` | 覆蓋 GitHub 根目錄舊副本（與上一檔相同） | `86efea38859c373f474aa8a4075b15b7b21b4d53788f19c0ea134480de5f329d` |

本清單 `docs/release-package-round9.md` 本身的 SHA-256 不列在
自己表內（自我參照），發布時以檔案實際雜湊為準，回報中另附。

發布時排除：`docs/video-draft/`、`data/raw/`、`__pycache__`。
公開 Notebook 更新需在 Kaggle 上發布新版並重跑（等同意後做，
本包只備本機 ipynb）。

## 測試證據（本機，2026-12-25）

- Notebook cells 2–4 本機實跑：AUC 0.7236、log loss 0.4542
  （基準 0.5079）、範例首次訪客 RM80（29.5%）、回訪者
  RM120（51.1%）。
- `tests/test_donor_ask.py`、`test_longstay.py`、
  `test_longstay_reasons.py`、`test_match.py`、`test_api.py`
  全數通過。
- 證據 JSON 由本機 `app/server.py` 現行 API 產生後讀回驗證。

## 未做／等 Rosana

- 本包發布與公開 Notebook 更新：等 Rosana 同意。
- 影片與 YouTube 連結：Claude 和 Rosana 處理，Writeup 維持待補。
- 提交比賽：未做，也未開始提交流程。
