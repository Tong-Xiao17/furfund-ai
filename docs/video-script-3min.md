# FurFund AI — 3 分鐘示範影片分鏡與旁白稿（第 3 輪定稿，2026-12-25）

用途：Kaggle Writeup Media Gallery 的 YouTube walkthrough（≤3:00）。
評審先看影片篩 Top 100，所以前 20 秒講清問題與成果，中段實際操作
產品，後段講真實資料驗證、成本與限制。只展示已做出來的功能；
捐款建議與領養媒合在畫面與旁白都標明合成資料示範。錄影與上傳
YouTube 用 Rosana 帳號、由她決定；本稿只交分鏡與旁白。
建議螢幕錄影本機 demo（`app/index.html` 三區依序操作）＋數據圖卡，
不用 AI 生成影片。旁白英文共 226 字，正常語速約 140 字／分
→ 純旁白約 1:36；加操作停頓總長控制在 2:50 內。

| 時間 | 畫面（分鏡） | 旁白（英文） | 中文對照 |
|---|---|---|---|
| 0:00–0:20 | 大字圖卡「49.7% wait >30 days」→ demo 首頁全景，停在第一區長住風險 | "Almost half of historical PetFinder.my listings waited over a month to be adopted, or never were. FurFund AI finds those long-stay animals first, puts them at the front of fundraising, and matches adopters to animals they can keep." | 歷史 PetFinder.my 清單中，近半等超過一個月才被領養、或從未被領養。FurFund AI 先找出這些長住動物、把牠們放進募款最前面，並媒合領養者與養得起的動物。 |
| 0:20–0:55 | 操作第一區：輸入年長黑狗、2 張照片、短描述 → 按 Score → 風險％與主要原因特寫 | "This first model is trained on real data. I enter a senior black dog with two photos and a short description. It estimates long-stay risk and shows why — age, coat, and a thin listing. That score decides fundraising priority." | 第一個模型用真實資料訓練。我輸入一隻年長黑狗、兩張照片、短描述。它估出長住風險並顯示原因——年齡、毛色、清單太薄。這個分數決定募款優先順序。 |
| 0:55–1:25 | 捲到第二區：campaign 依 Priority # 排序 → 建議金額（合成標示特寫）→ 模擬捐款完成與費用揭露 | "Campaigns are now ordered by that risk, highest first. Suggested amounts come from a synthetic-data prototype, labelled on screen, and checkout is simulated, with fees disclosed before any real payment." | 募款活動已依風險排序、最高在前。建議金額來自合成資料原型、畫面有標示，結帳是模擬的，真實付款前會揭露費用。 |
| 1:25–1:55 | 操作第三區：貓過敏、獨處 10 小時 → 排除原因與排名理由 | "For adopters, hard constraints come first. A cat allergy and ten hours alone exclude unsuitable animals, with reasons. The rest are ranked with explanations. This matching score is also a labelled synthetic prototype." | 對領養者，硬性條件優先。貓過敏與獨處十小時會排除不適合的動物並附原因，其餘附理由排名。媒合分數同樣是已標示的合成原型。 |
| 1:55–2:30 | Notebook／指標圖卡：n、AUC、rule baseline、Austin | "Validation is on real data. On 14,993 Kaggle-hosted historical PetFinder.my listings, the long-stay ensemble reaches AUC 0.678 against a 0.572 rule; the deployed logistic model scores 0.670. On 42,196 Austin shelter records, adoption prediction reaches 0.77. Donor conversion still needs a pilot A/B test — we say so plainly." | 驗證用真實資料。14,993 筆 Kaggle 歷史 PetFinder.my 清單上，長住 ensemble AUC 0.678、規則基準 0.572；產品部署的邏輯模型 AUC 0.670。42,196 筆 Austin 收容所紀錄領養預測 AUC 0.77。捐款轉換仍需試點 A/B 測試——我們明講。 |
| 2:30–2:50 | 成本圖卡（每 1,000 使用者算式）→ demo 連結與標語 | "Tiny CPU models cost about three cents per thousand users a month, under five dollars all-in. Shelters don't need louder asks. They need the right ask, for the right animal. Try the demo — link below." | 微型 CPU 模型每千名使用者每月約三分美元、含固定成本低於五美元。收容所不需要更大聲的募款，需要對的金額、給對的動物。試用 demo，連結在下方。 |

## 錄製素材清單（Rosana 決定後執行）

- [ ] 本機 demo 螢幕錄影（桌機 1080p，三區各一鏡到底；先確認公開版已同步第 3 輪再錄，否則畫面與旁白不一致）
- [ ] 指標圖卡：PetFinder.my ensemble AUC 0.678／rule 0.572／n=14,993；部署邏輯模型 AUC 0.670；Austin AUC 0.773（本機快照）／0.776（Kaggle 新跑）；合成 AUC 0.7276／0.6211 須標 pipeline check
- [ ] 成本圖卡：`docs/cost-model.md` 算式摘要（變動約 US$0.032、含網域約 US$1.03／1,000 人／月）
- [ ] 封面圖 `docs/assets/cover.png`（注意：舊圖若含舊 AUC 數字須重做）
- [ ] 旁白錄音或 TTS（英文、正常語速）＋英文字幕（依上表時間軸）
- [ ] 上傳 YouTube（Rosana 帳號），連結填回 Writeup Video 欄
