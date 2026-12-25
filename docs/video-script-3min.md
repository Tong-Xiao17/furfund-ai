# FurFund AI — 3 分鐘示範影片分鏡與旁白稿（第 3 輪，2026-12-25）

用途：Kaggle Writeup 的 Media Gallery YouTube walkthrough（≤3:00，
評審先以影片篩 Top 100；剪輯炫技不加分，清楚講問題／方法／成本／
驗證／限制）。錄影與上傳 YouTube 用 Rosana 帳號、由她決定；
本稿只提供分鏡、旁白與字幕時間軸。建議螢幕錄影真實 demo＋旁白
配音＋數據圖卡，不用 AI 生成影片（評審要看真系統）。
旁白英文共 282 字（逐句計），正常語速約 150 字／分 → 純旁白約 1:53；
加上操作停頓與轉場，總長控制在 2:50 以內（上限 3:00）。

| 時間 | 畫面（分鏡） | 旁白（英文） | 字幕重點 |
|---|---|---|---|
| 0:00–0:20 | 收容所長住動物圖卡；大字「49.7% wait >30 days」 | "Almost half of historical PetFinder.my listings waited more than a month to be adopted — or never were. Small shelters survive on irregular donations, yet every visitor sees the same generic ask." | 49.7% of listings wait >30 days |
| 0:20–0:40 | demo 首頁全景，滑過 campaign 卡與媒合入口 | "FurFund AI is a purely digital fundraising system with two engines: one personalises the donation ask and targets long-stay animals; the other matches adopters to animals they can actually keep." | Two engines: fundraising + matching |
| 0:40–1:10 | 操作募款：選緊急醫療個案 → 建議金額與期望值表 → 模擬捐款完成，停在費用揭露 | "For each visitor, the model scores urgency, medical need, story quality and donor affinity, then picks the ask with the highest expected value — with caps, an urgent-case override, and fees disclosed before donating. Checkout here is simulated; production settles through a licensed provider to verified shelters only." | Expected value = P(donate) × ask; fees disclosed |
| 1:10–1:40 | 操作媒合：填問卷（公寓、貓過敏、獨處 10 小時）→ 排名＋理由＋排除原因 | "Adopters answer five questions. Hard constraints exclude unsuitable animals first — allergies, separation anxiety versus hours alone — then a learned score ranks the rest, with reasons you can trust and correct." | Hard constraints first, then ranked reasons |
| 1:40–2:20 | Notebook 畫面：Kaggle 歷史資料指標圖卡（n、AUC、baseline） | "We validated on real data, not just simulation. On 14,993 Kaggle-hosted historical PetFinder.my listings, our long-stay risk model reaches AUC 0.68 against a 0.57 rule baseline, so sponsorship asks target animals most likely to wait. On 42,196 Austin shelter records, adoption prediction reaches AUC 0.77. Donor conversion itself still needs a pilot A/B test — we say so plainly." | AUC 0.678 (n=14,993) vs rule 0.572; Austin 0.773 |
| 2:20–2:45 | 成本圖卡：每 1,000 使用者算式與募款情境 | "The models are tiny CPU models. Itemised hosting and inference cost about three cents per thousand active users a month — under five dollars even with fixed costs. A page with ten thousand visitors converting at two percent raises five thousand dollars; a ten percent relative lift is a month of food for a small shelter." | ≈US$0.03 variable; <US$5 all-in per 1,000 users |
| 2:45–3:00 | 結尾：demo 連結＋QR＋標語 | "Shelters don't need louder asks. They need the right ask, to the right person, for the right animal. Try the live demo — link below." | Right ask, right person, right animal |

## 錄製素材清單（Rosana 決定後執行）

- [ ] demo 螢幕錄影（桌機 1080p，募款與媒合流程各一鏡到底）
- [ ] 指標圖卡：PetFinder.my AUC 0.678／rule 0.572／n=14,993；
      Austin AUC 0.773／n=42,196（合成 AUC 0.7276 須標 pipeline check）
- [ ] 成本圖卡：docs/cost-model.md 算式摘要
- [ ] 封面圖 docs/assets/cover.png
- [ ] 旁白錄音或 TTS（英文、正常語速）＋英文字幕（依上表時間軸）
- [ ] 上傳 YouTube（Rosana 帳號），連結填回 Writeup Video 欄
