# PetFinder 第 4 輪發布包清單（2026-12-25，本機準備，未發布）

狀態：**只準備、未推送、未同步公開網站／GitHub／公開 Notebook、
未提交比賽。** 等 Rosana 同意發布（原話＋版本）後才同步三處，
同步後須實測公開網址（HTTP 狀態、首頁長住風險區、數字
0.678／0.670 而非舊 0.683），並把 Writeup 的 Notebook 連結換新版。

## GitHub 現況（原始輸出，2026-12-25 本機查核）

本機專案目錄 `petfinder-ai-fur-good/` **不是 git repo**，所以在本機
直接跑 git 的原始輸出是：

```text
$ git log --oneline -10
fatal: not a git repository (or any parent up to mount point /home)
$ git status
fatal: not a git repository (or any parent up to mount point /home)
```

遠端 `https://github.com/Tong-Xiao17/furfund-ai.git` 唯讀 clone 到
暫存目錄查核（未 push、未改遠端），原始輸出：

```text
$ git log --oneline -10
691fc77 Add ml/real_data_metrics.json
7061cc7 Add docs/writeup-final.md
d19ea86 Add docs/video-script-3min.md
29c764b Add notebook/furfund-ai.ipynb
e75a701 Add ml/real_data_metrics.json
87dc4c1 Add ml/kaggle_petfinder_validation.py
2f603f6 Add docs/writeup-final.md
1e2aa81 Add docs/video-script-3min.md
fc88c07 Add docs/cost-model.md
a9f3e9e Add data/README.md
$ git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

結論：第 3 輪前段回報「Writeup、cost-model、Notebook 已推上
GitHub」為真（見上 log）；後段「GitHub 未更新」指的是長住模型、
app 新版與公開網站新版未推。兩段都對、指的檔案不同。

遠端與本機差異（排除 `__pycache__`、`data/raw/`；SHA-256 比對）：
本機獨有 23 檔（含本清單）、內容不同 14 檔、
相同 21 檔；
遠端獨有 1 檔 `furfund-ai.ipynb`（repo 根目錄舊副本，發布時
建議保留或由 Rosana 決定是否移除，本輪不刪）。

## 要同步到 GitHub 的檔案（本機最終版 SHA-256）

### 內容與遠端不同（14 檔）

| 檔案 | 改動摘要 | 本機 SHA-256 |
|---|---|---|
| `README.md` | 第 3／4 輪紀錄；舊 mini 數字標明已被取代 | `fce895ea1272864c25df4337ca8b2e98f35782bfc092be46d733b050549e4eb3` |
| `app/index.html` | 長住風險第一區＋品種／毛色名稱下拉（第 4 輪補名稱） | `70989068df2a679aecdc61a3ef74e9ab55d09313102d486c25d830a773b88fdd` |
| `app/server.py` | /api/longstay、募款依長住風險排序、合成標示 | `4cc6689d6bb2123156401f4df39500bab436ef86d5c7bcdc4b1074785d2cd705` |
| `deploy/PUBLISH-CHECKLIST.md` | 發布清單更新（本機版） | `7c3564b9ddbc37270462e70003babedc2f2520983ce94e0ddd561ea8fd2e8fc8` |
| `docs/assets/cost-vs-funds.png` | 重做：US$0.032 變動／US$1.03 含網域（估計）對 US$5,000 情境 | `294e43d3a11ed8c84b9296fecd9b0e8f5f0a34b19cdb8b4ce7b6f613936ea075` |
| `docs/assets/cover.png` | 重做：0.678／0.670／n=14,993，移除舊 0.68／11,537 | `5ae23bfc017d870adcdf4869eab4cd7accb6d02e64d769a688a23be4e4c1ee4f` |
| `docs/assets/metrics-real-data.png` | 重做：ensemble 0.678／部署 0.670／rule 0.572；Austin 0.776 | `a42c1dbc28a8b004c56c2d9597aed700302ec38f07e3065dea0a56b605b67caf` |
| `docs/cost-model.md` | 每 1,000 使用者成本算式（第 3 輪後段修訂版） | `01fd8770bf0c04550d160fe0f0688d0bace464a16f58e2066b10ffa6fe813669` |
| `docs/index.html` | 公開網站靜態版：長住風險第一區（內嵌權重、品種下拉）、募款依風險排序、媒合合成標示；數字 0.678／0.670 | `94a306f8a48eb0ac42e10029689ce6706b5e7757cd83c5ef48e69146cc354e20` |
| `docs/pilot-recruitment-plan.md` | 試點計畫數字修訂 | `f4f61dbd1465f1e14844bee04e501a1e2b1d78451320996c1ba630f3c64e907d` |
| `docs/video-script-3min.md` | 中英分鏡旁白定稿（226 字） | `6dfa15ac8da203a81df2b7a25fdea454018e48e9f1e550dd0044d7ddee630d55` |
| `docs/writeup-final.md` | Writeup 定稿（約 1,390 字；Notebook 連結待換新版公開連結） | `171655db95f6c7cd4aa7814390c3d7b3d8081bbdbb3b1eb5ea7459a34c145822` |
| `ml/real_data_validation.py` | 舊 mini 驗證標 legacy、主程式不覆寫現行 metrics | `92249510b615a8ed0c374f9f9511292c03264635662d908d5d36e2043c466582` |
| `tests/test_api.py` | 長住 API 與排序測試 | `578998cc3f8b1f61dcc292218368efbc506842394f27e88e0c082baf6519e26c` |

### 本機新增、遠端尚無（22 檔，另含本清單）

| 檔案 | 改動摘要 | 本機 SHA-256 |
|---|---|---|
| `docs/evidence-round3/api-campaigns.json` | 新增檔案（見第 3 輪回報） | `d35b58aa2eb3c89da5be41d36bb16ed854b3c812a6ea1894ce9288852f6a4aea` |
| `docs/evidence-round3/api-donate.json` | 新增檔案（見第 3 輪回報） | `6f14c775336c36dfd699aa35e60953be4f502511be872c8a020820b952f8e9f6` |
| `docs/evidence-round3/api-health.json` | 新增檔案（見第 3 輪回報） | `1fcd7ba4a3d56db192afe74531bdbe86eef354f12b819c36bd4a9e5a4a1616aa` |
| `docs/evidence-round3/api-longstay-senior.json` | 新增檔案（見第 3 輪回報） | `80a478ceeda3a928736ecad5ee07fae5066acada878b9a41152a317d3d9c39f6` |
| `docs/evidence-round3/api-match.json` | 新增檔案（見第 3 輪回報） | `19050ad3a295f836a757a514db46a9f993db9c7b6d467208b4b750ffbaae2402` |
| `docs/evidence-round3/round3-evidence.png` | 第 3 輪本機證據圖（非瀏覽器截圖） | `e44966b38186928fd92afc4c95fe5f03fb4b6abb818b2b154b9ec63667c15010` |
| `docs/feature-status-table.md` | Writeup 功能對照表（新檔） | `4a9d645cc729a2b94debf31f5fb35f72cc755fa3d4cb80f323906771b490fda2` |
| `docs/publish-ready-2026-12-25.md` | 發布前準備紀錄（新檔，可選同步） | `36a9a272b4c81817e98a2bc6cc684a87f9b897101d964dd0a720ed0570892cb5` |
| `docs/recording-steps-round4.md` | 錄影步驟一頁（新檔） | `a2fc0372d3d3d1e1d23bb28787746621f07d09243a52f931fdac30db3a7b5bc5` |
| `docs/video-draft/concat.txt` | 新增檔案（見第 3 輪回報） | `1ba8cc618809a1149ec0a63ceb44c6942b44b20130b88b559af4706bdadbbf60` |
| `docs/video-draft/furfund-ai-3min-draft.mp4` | 新增檔案（見第 3 輪回報） | `be1c145a8d6da244d50193db6a10bb4e19a644a70b1eef27406fe4f0096f7ea4` |
| `docs/video-draft/make_draft.py` | 新增檔案（見第 3 輪回報） | `56503d3bf856830fcd3a98e93a6239251f371509e089550c34d272316eba7ae2` |
| `docs/video-draft/slide0.png` | 新增檔案（見第 3 輪回報） | `f39161f98e7262082739025ff9fc513e1167ab1c0b98a0fcb29aa173fadacba1` |
| `docs/video-draft/slide1.png` | 新增檔案（見第 3 輪回報） | `8e1b606b8185c226f69a1dcac9db077bbafc1c6ed597b5594dbad2ad6b81fd6e` |
| `docs/video-draft/slide2.png` | 新增檔案（見第 3 輪回報） | `c28adbd8b8484e23091714d2a561935f21f8294357893bbd9e4b97311b28239f` |
| `docs/video-draft/slide3.png` | 新增檔案（見第 3 輪回報） | `37dd2bb04907ff6266d65276ef4bf77061afe01e644750c0b47c3f39203b4099` |
| `docs/video-draft/slide4.png` | 新增檔案（見第 3 輪回報） | `26e6d13857f4074c643fa712a93af467ce586797966a17d76deb8d30c2837037` |
| `docs/video-draft/slide5.png` | 新增檔案（見第 3 輪回報） | `22a2e0b5bcdf935d057dfabcc0cbe9db36b146bc91557d1af257aedcbaad303f` |
| `ml/longstay.py` | 長住風險推論（新檔，遠端尚無） | `d1f85bcd5017bda918f402229ab48a021149f645e5bf437b6a782052eefbd2ee` |
| `ml/longstay_model.json` | 部署權重＋品種／毛色名稱對照（新檔） | `32b338661b453ba27b0e50e3cca22794149c6e9d5150b9d4c414b828183b0c35` |
| `ml/train_longstay_kaggle.py` | Kaggle 訓練匯出腳本（新檔） | `9c00e02f148e9e1be463031842333d0b506d1cac3d401b11eb31ed17ee2ef42d` |
| `tests/test_longstay.py` | 長住模型測試（新檔） | `d3936543729109011114edf6bc95d81da996f83762ddbdbd0bcacedd2bb08344` |

本清單 `docs/release-package-round4.md` 本身的 SHA-256 不列在
自己表內（自我參照），發布時以檔案實際雜湊為準。
`docs/video-draft/`（草稿影片與投影片）與 `docs/evidence-round3/`
是否進公開 repo 由 Rosana 決定；不進也不影響 demo／Writeup。
`data/raw/` 不發布（真實資料檔不散布）。

## 要同步到公開網站（GitHub Pages）

- `docs/index.html`（上表）：靜態版長住風險第一區，權重內嵌、
  品種／毛色下拉、募款依風險排序、媒合合成標示；
  數字 ensemble 0.678／部署 0.670／n=14,993、Austin 0.776。
  本機以 node 驗證 JS 評分與 Python 一致（範例 0.7755、
  Mixed Breed 0.8995、募款順序 Bao 0.7755＞Milo 0.7632＞Luna 0.6228）。
- `docs/assets/cover.png`、`docs/assets/metrics-real-data.png`、
  `docs/assets/cost-vs-funds.png`（上表）：舊數字已移除重做。

## 要同步到公開 Notebook

- `notebook/furfund-ai.ipynb` 本機與 GitHub 遠端相同
  （SHA-256 `7a16171430d72971ad59d9c7c4319e3d6ad15af03698f2335e5680fe02e66f63`），
  已含 Kaggle 真實資料驗證（0.6779／Austin 0.7757）。
- 公開 Notebook（rosanaaa/furfund-ai-synthetic-data-demo）仍是舊版；
  連接器只能推私人 kernel，改公開版需 Rosana 在 Kaggle UI
  把私人新版設公開或複製到公開版，之後 Writeup 的 Notebook
  連結換成新版。**本輪未改公開 Notebook。**

## 品種／毛色標籤（第 4 輪實測）

查核 kernel `rosanaaa/furfund-list-labels-private` 狀態 COMPLETE；
完整檔案清單（11,417 行）內**沒有** breed_labels.csv／
color_labels.csv，競賽掛載不含標籤檔。代碼換名稱的對照來源：
307=Mixed Breed 與 7 種毛色名稱來自原始 PetFinder.my Adoption
Prediction 標籤表公開文件；其餘品種名稱以模型類別頻率（mu）與
已解碼的 petfinder-mini 名稱頻率交叉核對。對照寫入
`ml/longstay_model.json` 的 `label_source`，權重未改。
品種下拉已補（10 個名稱＋Other/unknown），毛色下拉 7 個名稱＋Other。

「Other vs 實際品種」本機 API 實測（POST /api/longstay，原始輸出）：

```text
senior-dog breed='Other/unknown' risk=0.7755 band=high
senior-dog breed='Mixed Breed' risk=0.8995 band=high
senior-dog breed='Labrador Retriever' risk=0.8283 band=high
senior-dog breed='Shih Tzu' risk=0.5826 band=medium
senior-dog breed='Poodle' risk=0.6017 band=medium
young-cat breed='Other/unknown' risk=0.5355 band=medium
young-cat breed='Domestic Short Hair' risk=0.5716 band=medium
young-cat breed='Domestic Medium Hair' risk=0.5322 band=medium
young-cat breed='Tabby' risk=0.5376 band=medium
young-cat breed='Siamese' risk=0.3974 band=lower
young-cat breed='Persian' risk=0.3961 band=lower
senior-dog color='Other' risk=0.8935
senior-dog color='Black' risk=0.8995
senior-dog color='Brown' risk=0.9008
senior-dog color='White' risk=0.8716
```

判讀：品種影響不小。年長狗選 Mixed Breed 比 Other 高
12.4 個百分點（0.8995 vs 0.7755），選 Shih Tzu／Poodle 則低
約 17–19 個百分點且風險等級由 high 降為 medium；年輕貓選
Siamese／Persian 比 Other 低約 14 個百分點。毛色影響小
（Other vs Black 差 0.6 個百分點）。表單預設維持 Other/unknown
與募款卡一致，使用者選實際品種時分數會如上變動，屬模型真實行為。

## 封面圖／截圖舊數字檢查

- `docs/assets/cover.png`：原含 AUC 0.68／n=11,537，已重做
  （0.678／0.670／n=14,993、Austin 0.776）。
- `docs/assets/metrics-real-data.png`：原含 0.683／0.582／0.773，
  已重做（0.678／0.670／0.572；Austin 0.776）。
- `docs/assets/cost-vs-funds.png`：原只寫 US$5，已重做
  （US$0.032 變動／US$1.03 含網域，估計）。
- `docs/evidence-round3/round3-evidence.png`：無舊 AUC 數字，
  為第 3 輪證據圖（明示非瀏覽器截圖），不重做。
- `docs/video-draft/slide4.png`／`slide5.png`：已是新數字
  （0.678／0.670／0.776、US$0.03），不重做。

## 本機測試（原始輸出摘要）

```text
longstay tests passed ... senior 0.7821 young 0.59
match tests passed ... auc 0.6211
API tests passed ... longstay example 0.7948
```

## 未做／等 Rosana

- 推送 GitHub、同步公開網站與公開 Notebook：等同意發布。
- 錄影、上傳 YouTube、Kaggle 身分驗證：Rosana 決定，本輪未做。
- 提交比賽：未做。
