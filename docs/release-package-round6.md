# PetFinder 第 6 輪發布包清單（2026-12-25，本機準備，未發布）

狀態：**只留在本機、未推送、未同步公開網站／GitHub／公開 Notebook、
未提交比賽。** 等 Rosana 同意（原話＋時間＋版本檔名
`release-package-round6.md`）後才發布。

## 本輪改了什麼

長住風險的原因說明改成依動物實際輸入值敘述，不再用假設方向的
固定標籤。根因：`is_dog` 權重為負、`photo_x_desc` 權重為正，
舊標籤假設方向相反，所以狗會出現「cats are adopted faster」、
貓會出現「dogs wait longer」、8 張照片 19 字描述會出現
「photos and description together are thin」。

- 連續特徵寫相對典型清單（age／fee／photos／description 長度），
  二元特徵寫實際狀態（dog／cat profile、recorded as … 等），
  方向由貢獻正負決定（longer stays／faster adoption）。
- 互動項 `age_x_dog`、`photo_x_desc` 與重複的 `color_black`
  仍影響分數，但不單獨引用為原因（沒有單一輸入的誠實說法）。
- 權重與分數不變：預設範例仍 0.7755（78%），募款順序仍
  Bao（0.7755）、Milo（0.7632）、Luna（0.6228）。
- `app/index.html` 本身不需改：它顯示 API 回傳的原因與媒合
  `top_reasons`，app 端由 `ml/longstay.py` 修正；公開頁
  `docs/index.html` 的 JS 版同步同一套邏輯，第三區排名補上
  每隻的主要原因（Main reasons）。
- Writeup：Notebook 連結改為公開版
  `furfund-ai-petfinder-real-data-validation`（Kaggle API 查得
  status COMPLETE；不留中文「待換」）；49.7% 改為
  「not adopted within 30 days」（第 4 類是 100 天後仍未領養，
  不是永遠沒有）；媒合排名敘述改為「with the main reasons
  shown for each animal」，與網頁實際呈現一致。
- 第 5 輪 `label_source` 更新併入本包：`ml/longstay_model.json`
  本機與遠端 main 已逐位元相同（第 5 輪已發布，見下），
  發布本包時該檔為 no-op，仍列入清單核對。

## 檔案清單（與遠端 main `f8feb5a` 比對，2026-12-25）

| 檔案 | 改動摘要 | 本機 SHA-256 | 遠端現況 |
|---|---|---|---|
| `ml/longstay.py` | 原因依實際輸入值產生；meaning 改「not adopted within 30 days」 | `ab10ba18ea54c7b062dd2e6e4971db89a8a209cad53cf450606c2807a1adbf15` | 不同，待發布 |
| `docs/index.html` | JS 版同一套原因邏輯；第三區排名補 Main reasons | `898a4a36ade31ef1daa3ffe1b9b2a07b9c67e65ff28f17ce8ebe16b8ca59e205` | 不同，待發布 |
| `docs/writeup-final.md` | Notebook 連結換公開版；49.7% 說法；排名理由敘述 | `be82100585053e5a6a08557524da7068f652fa237a6bd94d3e0c6a05ab295754` | 不同，待發布 |
| `tests/test_longstay_reasons.py` | 新增回歸測試（狗／貓／幼犬三案例＋順序＋分數不變） | `8e4a95f9e2d80b1593a67ba707d2115ca6e9c37fd2bdc48fd1da7bd5247a1e60` | 遠端無此檔，待發布 |
| `ml/longstay_model.json` | 第 5 輪 `label_source` 更新（權重未改） | `e3c2466f5d1df37c797cd53c58dda0151d7049b2bbc02168bf6cd2b7fd542d84` | 已相同（第 5 輪已發布） |
| `app/index.html` | 已核對：顯示 API 原因與媒合理由，不需改 | `70989068df2a679aecdc61a3ef74e9ab55d09313102d486c25d830a773b88fdd` | 已相同 |

本清單 `docs/release-package-round6.md` 本身的 SHA-256 不列在
自己表內（自我參照），發布時以檔案實際雜湊為準。

發布時排除：`docs/video-draft/`、`data/raw/`、`__pycache__`。

## commit ab32284 說明（第 5 輪已公開）

遠端 main 目前 `f8feb5a`。第 5 輪發布包已於 2026-12-25
14:39–14:40（台灣時間）以三個 commit 公開：
`a25cba7`（release-package-round5.md）、`2ab1526`
（ml/longstay_model.json label_source）、`ab32284`
（docs/writeup-final.md Notebook 連結標「待換」），
commit 訊息寫「approved by Rosana 2026-12-25」；
其後 `f8feb5a`（14:51）把 Writeup 連結換成
`furfund-ai-reproducible-ml-notebook`。
誠實註明：Notion 本頁「同意提交」區與本機紀錄都查不到
第 5 輪同意的 Rosana 原話與時間，只有 commit 訊息的
「approved by Rosana 2026-12-25」；原話／時間待 Rosana 或
Claude 補上，本輪不編造。本包的 Writeup 連結依第 6 輪指令
改指 `furfund-ai-petfinder-real-data-validation`，與目前
遠端的 reproducible 連結不同，發布前請一併確認要用哪一個。

## 測試證據（本機，2026-12-25）

- `tests/test_longstay.py`、`tests/test_longstay_reasons.py`、
  `tests/test_api.py`、`tests/test_match.py` 全數通過。
- 三案例 Python 與 docs JS 輸出一致：預設狗 0.7755（78%，
  無貓的理由）、6 個月貓 5 照片 0.5413（無狗的理由）、
  3 個月健康幼犬 8 照片 19 字 0.5747（無 thin／貓的理由）。
- 募款順序 Bao、Milo、Luna 不變。

## 未做／等 Rosana

- 本包發布：等 Rosana 同意（原話＋時間＋`release-package-round6.md`）。
- 第 5 輪同意原話／時間補登；Writeup Notebook 連結二選一確認。
- 示範影片草稿改由 Claude 製作，Muse 不做。
- 錄影、YouTube 上傳、提交比賽：未做。
