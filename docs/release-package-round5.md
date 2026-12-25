# PetFinder 第 5 輪發布包清單（2026-12-25，本機準備，未發布）

狀態：**只留在本機、未推送、未同步公開網站／GitHub／公開 Notebook、
未提交比賽。** 等 Rosana 再同意（原話＋時間＋版本檔名）後才發布。

## 背景

第 4 輪發布包已於 2026-12-25 依 Rosana 同意原樣發布
（GitHub commit `05ff3d3bb3591ce3f82fcd532a9c3c466d621a46`，
公開網站實測 HTTP 200、首頁第一區 Long-stay risk、數字
0.678／0.670、無 0.683）。本清單只含第 5 輪品種查核後
在本機產生的改動。

## 品種名稱查核結論（9 個全數有原文，無一拿掉）

來源：原始 PetFinder.my Adoption Prediction 的
`breed_labels.csv`（307 列，欄位 BreedID／Type／BreedName）
公開鏡像，四個獨立 repo 檔案逐位元相同
（SHA-256 `88d869b56a8325c2d5e3a9ebcd2c8faa2129b448c600f630b23fd1700a6e0d2a`）：

- `georgian-io/Multimodal-Toolkit`：`datasets/PetFindermy_Adoption_Prediction/breed_labels.csv`
- `DiploDatos/AprendizajeSupervisado`：`archive/2019/practico/data/breed_labels.csv`
- `antoinewg/PetFinder`：`in/breed_labels.csv`
- `amerchant23/MSDS-498-Capstone`：`breed_labels.csv`

逐一核對結果（與第 4 輪頻率推測完全一致）：

| 代碼 | Type | breed_labels.csv 原文 | 第 4 輪下拉名稱 | 結論 |
|---|---|---|---|---|
| 266 | 2（貓） | Domestic Short Hair | Domestic Short Hair | 一致，保留 |
| 265 | 2（貓） | Domestic Medium Hair | Domestic Medium Hair | 一致，保留 |
| 264 | 2（貓） | Domestic Long Hair | Domestic Long Hair | 一致，保留 |
| 299 | 2（貓） | Tabby | Tabby | 一致，保留 |
| 292 | 2（貓） | Siamese | Siamese | 一致，保留 |
| 285 | 2（貓） | Persian | Persian | 一致，保留 |
| 141 | 1（狗） | Labrador Retriever | Labrador Retriever | 一致，保留 |
| 205 | 1（狗） | Shih Tzu | Shih Tzu | 一致，保留 |
| 179 | 1（狗） | Poodle | Poodle | 一致，保留 |
| 307 | 1（狗） | Mixed Breed | Mixed Breed | 一致（原已確認） |

誠實註明：AI Fur Good 競賽掛載本身不含 breed_labels.csv
（第 4 輪查核 kernel 已確認），本輪原文來自上述公開鏡像，
非 Kaggle 官方頁直接下載；四份鏡像逐位元相同且欄位／列數
與原始標籤表一致。未爬 live PetFinder.my 網站。

因無名稱拿掉，下拉選單不變，「Other/unknown」分數變化為 0
（第 4 輪實測值不變：年長狗 Other 0.7755、年輕貓 Other 0.5355）。

## 本機改動檔案（待同意才發布）

| 檔案 | 改動摘要 | 本機 SHA-256 |
|---|---|---|
| `ml/longstay_model.json` | `label_source` 更新為第 5 輪查核結論與鏡像來源／雜湊；權重未改 | `e3c2466f5d1df37c797cd53c58dda0151d7049b2bbc02168bf6cd2b7fd542d84` |
| `docs/writeup-final.md` | Notebook 連結標「待換」（公開 Notebook 仍舊版，換新版後更新連結） | `1fc9d75f6ba073058f160b35a0e0941759af99b35c99b2248f93801195f5f870` |

本清單 `docs/release-package-round5.md` 本身的 SHA-256 不列在
自己表內（自我參照），發布時以檔案實際雜湊為準。

未改動：`docs/index.html`、`app/index.html` 品種下拉與權重
皆維持第 4 輪已發布版（品種名稱全數確認，無需拿掉）。

## 未做／等 Rosana

- 本清單發布：等 Rosana 同意（原話＋時間＋版本檔名）。
- 公開 Notebook 換新版：Kaggle 網頁操作，由 Rosana 決定；
  Writeup 連結已標「待換」。
- 錄影、YouTube 上傳、Kaggle 身分驗證、提交比賽：未做。
