# FurFund AI 錄影步驟（一頁，給 Rosana 照著錄）

總長目標 2:50 以內（上限 3:00）。旁白稿在 `docs/video-script-3min.md`，
本頁只寫操作：每一幕按哪裡、輸入什麼值、停多久。
錄影前先確認公開網站已同步第 8 輪（首頁第一區是 Long-stay risk、
數字 0.678／0.670，第二區有 Donor type 選單），否則畫面與旁白
不一致，先不要錄。（本頁第 9 輪已更新金額步驟。）
瀏覽器開公開 demo（或本機 `python3 app/server.py 8765` 後開
http://127.0.0.1:8765），視窗拉到 1080p、縮放 100%、關通知。

## 第 1 幕 0:00–0:20 開場
- 畫面：先全螢幕顯示大字圖卡「49.7% wait >30 days」（投影片或
  `docs/assets/cover.png`），停 5 秒。
- 切到 demo 首頁全景，滑鼠停在第一區標題
  「1 · Long-stay risk」上，不按任何按鈕，停到 0:20。

## 第 2 幕 0:20–0:55 長住風險操作
- 表單預設值就是範例，不用改：Species=Dog、Age=108、Fee=0、
  Photos=2、Videos=0、Gender=Male、Vaccinated=Yes、Sterilised=Yes、
  Health=Minor issues、Size=Large、Fur=Medium、Coat colour=Black、
  Breed=Other / unknown、Description 已填
  「Bao is a senior dog on daily medication.」
- 滑鼠依序指 Age、Photos、Coat colour 各停 1 秒。
- 按「Score long-stay risk」，結果出現「78% long-stay risk (high)」
  後停 6 秒，讓評審看主要原因（older animals wait longer 等）。
- 選配加演（時間夠才做，約 8 秒）：Breed 改選「Mixed Breed」再按
  一次 Score，分數變 90%，旁白不用改；錄完記得改回 Other。

## 第 3 幕 0:55–1:25 募款優先順序
- 捲到第二區「2 · Fundraising campaigns」，停 3 秒看
  Priority #1 Bao（78%）→ #2 Milo（76%）→ #3 Luna（62%）。
- Donor type 維持 First-time visitor：三卡建議金額依序
  RM50（Bao）／RM80（Milo）／RM50（Luna），滑鼠指第一張卡
  「Suggested ask: RM50」與合成資料標示停 3 秒。
- 把 Donor type 切成 Returning donor，三卡變為皆 RM120
  （新模型計算值、合成假設），停 3 秒；再切回 First-time visitor。
- 按第一張卡的「Donate RM50 (demo)」，下方出現模擬捐款完成與
  費用揭露文字，停 5 秒。

## 第 4 幕 1:25–1:55 領養媒合
- 捲到第三區「3 · Adoption matching」。
- Allergy 選「Cats」；Hours animal alone per day 輸入 10；
  Activity、Home size、Experience、Preferred age 維持預設
  （40／50／40／3）。
- 按「Find my matches」，停 6 秒看排名與
  「Excluded by hard constraints」（Milo 因貓過敏被排除）。
- 滑鼠指 synthetic-data prototype 標示停 2 秒。

## 第 5 幕 1:55–2:30 驗證數字
- 切到指標圖卡 `docs/assets/metrics-real-data.png` 全螢幕，停 15 秒。
- 滑鼠依序指 0.678、0.670、0.572、0.776 各停 2 秒。
- 不要出現舊圖（0.683／11,537）；若看到舊數字表示公開版未同步，
  停錄先同步。

## 第 6 幕 2:30–2:50 成本與結尾
- 切到成本圖卡 `docs/assets/cost-vs-funds.png`，停 8 秒，
  指 US$0.03 與 US$1.03。
- 切回 demo 首頁全景或封面圖，停到 2:50 結束錄影。

## 錄完檢查（上傳前）
- 總長 ≤3:00；前 20 秒有講問題與成果；三區都有實際操作畫面。
- 畫面數字只有 0.678／0.670／0.572／0.776／49.7%，沒有 0.683。
- 捐款與媒合的 synthetic 標示有入鏡。
- 上傳 YouTube 用 Rosana 帳號、由她決定；連結填回 Writeup Video 欄。
