# FurFund AI — 3 分鐘影片腳本＋分鏡＋旁白（2026-12-24）

規則：YouTube、≤3:00、評審先以影片篩 Top 100；剪輯炫技不加分，
清楚講問題／方法／成本／驗證／限制。旁白英文（評審語言），字幕英文。
生成方式建議：螢幕錄影 demo（真實操作）＋旁白配音＋數據圖卡，
不用 AI 生成影片（省生成次數、且評審要看真系統）。若要用 AI 生成
開場鏡頭，1 支即可，生成前先回報次數。

| 時間 | 畫面（分鏡） | 旁白（英文，約 390 字 ≈ 2:50） |
|---|---|---|
| 0:00–0:20 | 收容所籠舍／長住動物圖卡；字幕「48.7% of listings wait >30 days」 | "Almost half of shelter listings wait more than a month to be adopted — or never are. Small shelters survive on irregular donations, yet every visitor sees the same generic ask." |
| 0:20–0:40 | FurFund AI 首頁全景，滑過三張 campaign 卡 | "FurFund AI is a digital fundraising system with two engines: one personalises the donation ask, the other matches adopters to animals they can actually keep." |
| 0:40–1:10 | 操作募款：選緊急醫療個案 → 模型顯示建議金額與期望值表 → 模擬捐款完成 | "For each visitor, the model scores urgency, medical need, story quality and donor affinity, then picks the ask amount with the highest expected value — with caps, an urgent-case override, and fees disclosed before donating. Checkout here is simulated; production settles through a licensed provider to verified shelters only." |
| 1:10–1:40 | 操作媒合：填問卷（公寓、過敏、獨處時數）→ 排名＋理由＋排除原因 | "Adopters answer five questions. Hard constraints exclude unsuitable animals first — allergies, separation anxiety versus hours alone — then a learned score ranks the rest, with reasons you can trust and correct." |
| 1:40–2:20 | Notebook 畫面：真實資料指標圖卡（見下） | "We validated on real data, not just simulation. On 11,537 historical PetFinder.my listings, our long-stay risk model reaches AUC 0.68 against a 0.58 rule baseline, so sponsorship asks target animals most likely to wait. On 42,196 Austin shelter records, adoption prediction reaches AUC 0.77. Donor conversion itself still needs a pilot A/B test — we say so plainly." |
| 2:20–2:45 | 成本圖卡：每 1,000 使用者 <US$5 vs 預期募款 | "The models are tiny CPU models. Hosting and inference cost under five dollars per thousand active users a month. A page with ten thousand visitors converting at two percent raises five thousand dollars; even a ten percent relative lift is a month of food for a small shelter." |
| 2:45–3:00 | 結尾：demo 連結 QR＋「right ask, right person, right animal」 | "Shelters don't need louder asks. They need the right ask, to the right person, for the right animal. Try the live demo — link below." |

## 錄製素材清單
- [ ] demo 螢幕錄影（桌機 1080p，募款流程＋媒合流程各一鏡到底）
- [ ] 指標圖卡 2 張（PetFinder AUC／Austin AUC，含 baseline 與 n）
- [ ] 成本圖卡 1 張（每 1,000 使用者成本 vs 募款情境）
- [ ] 封面圖 docs/assets/cover.png（已更新）
- [ ] 旁白錄音或 TTS（英文、正常語速，約 390 字）
- [ ] 英文字幕檔（.srt，依上表時間軸）
- [ ] 上傳 YouTube（公開或不公開連結皆可，Writeup 附連結）
- AI 生成影片：預設 0 支；如需開場鏡頭 1 支，先回報次數再生成。
