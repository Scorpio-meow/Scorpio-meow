<div align="center">

<p><picture>
  <source media="(min-width: 900px) and (prefers-color-scheme: dark)" srcset="assets/hero-night.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-night-narrow.svg">
  <source media="(max-width: 899px)" srcset="assets/hero-dawn-narrow.svg">
  <img src="assets/hero-dawn.svg" alt="天蠍喵喵 Scorpio-meow，自架 AI 工具與 Agent Skills" width="100%">
</picture></p>

**我是 AI 工程師，做企業知識庫對話系統和語音辨識工具，也教 AI 寫 LINE Bot、串&NoBreak;接&nbsp;Threads&nbsp;API。**

AI engineer in Taiwan. I build a self-hosted RAG chatbot, a speech-to-text app, and Agent Skills for LINE and Threads.

`7F`&nbsp;[精&NoBreak;選&NoBreak;作&NoBreak;品](#user-content-精選作品)&emsp;
`6F`&nbsp;[Agent&nbsp;Skills](#user-content-agent-skills)&emsp;
`5F`&nbsp;[我&NoBreak;怎&NoBreak;麼&NoBreak;做](#user-content-我怎麼做)&emsp;
`4F`&nbsp;[常&NoBreak;用&NoBreak;技&NoBreak;術](#user-content-常用技術)&emsp;
`3F`&nbsp;[GitHub&nbsp;活&NoBreak;動](#user-content-github-活動)&emsp;
`2F`&nbsp;[遊&NoBreak;樂&NoBreak;場](#user-content-遊樂場)&emsp;
`1F`&nbsp;[聯&NoBreak;絡&NoBreak;與&NoBreak;回&NoBreak;饋](#user-content-聯絡與回饋)

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/7f-night.svg"><img src="assets/floors/7f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>精選作品

<p align="center"><a href="https://scorpio-meow.github.io/AskMiao/"><picture><source media="(max-width: 1099px) and (prefers-color-scheme:dark)" srcset="assets/shops/askmiao-night.svg" width="420"><source media="(max-width: 1099px)" srcset="assets/shops/askmiao-dawn.svg" width="420"><source media="(prefers-color-scheme: dark)" srcset="assets/shops/askmiao-night.svg" width="50%"><img src="assets/shops/askmiao-dawn.svg" alt="AskMiao 對話畫面：回答附對照表與參考來源" width="50%" align="top"></picture></a><a href="https://scorpio-meow.github.io/ListenMiao/"><picture><source media="(max-width: 1099px) and (prefers-color-scheme:dark)" srcset="assets/shops/listenmiao-night.svg" width="420"><source media="(max-width: 1099px)" srcset="assets/shops/listenmiao-dawn.svg" width="420"><source media="(prefers-color-scheme: dark)" srcset="assets/shops/listenmiao-night.svg" width="50%"><img src="assets/shops/listenmiao-dawn.svg" alt="ListenMiao 校對畫面：波形、說話者與逐句文字" width="50%" align="top"></picture></a><a href="https://scorpio-meow.github.io/Threadkeep/"><picture><source media="(max-width: 1099px) and (prefers-color-scheme:dark)" srcset="assets/shops/threadkeep-night.svg" width="420"><source media="(max-width: 1099px)" srcset="assets/shops/threadkeep-dawn.svg" width="420"><source media="(prefers-color-scheme: dark)" srcset="assets/shops/threadkeep-night.svg" width="50%"><img src="assets/shops/threadkeep-dawn.svg" alt="Threadkeep 控制面板：標籤、作者與存下的貼文" width="50%" align="top"></picture></a><a href="https://scorpio-meow.github.io/DrillMiao/"><picture><source media="(max-width: 1099px) and (prefers-color-scheme:dark)" srcset="assets/shops/drillmiao-night.svg" width="420"><source media="(max-width: 1099px)" srcset="assets/shops/drillmiao-dawn.svg" width="420"><source media="(prefers-color-scheme: dark)" srcset="assets/shops/drillmiao-night.svg" width="50%"><img src="assets/shops/drillmiao-dawn.svg" alt="DrillMiao 作答畫面：考題、批改與題號面板" width="50%" align="top"></picture></a><a href="https://github.com/Scorpio-meow/CallMiao"><picture><source media="(max-width: 1099px) and (prefers-color-scheme:dark)" srcset="assets/shops/callmiao-night-narrow.svg" width="420"><source media="(max-width: 1099px)" srcset="assets/shops/callmiao-dawn-narrow.svg" width="420"><source media="(prefers-color-scheme: dark)" srcset="assets/shops/callmiao-night.svg" width="100%"><img src="assets/shops/callmiao-dawn.svg" alt="CallMiao 的大廳看板、取號機與手機進度頁" width="100%" align="top"></picture></a></p>

- **[AskMiao](https://scorpio-meow.github.io/AskMiao/)**（[影片](https://scorpio-meow.github.io/AskMiao/film/)、[原始碼](https://github.com/Scorpio-meow/AskMiao)）<br>
  給團隊自架的企業知識庫對話系統，會自己查公司文件和網路，答案附出處。用 FAISS 與 BM25 混合檢索後重排；能建立和編輯 Word、Excel、PowerPoint，也能產生 PDF；切到代理模式，會先列計畫再逐步執行。可接 MCP 與 API 工具，以及 Ollama、vLLM、OpenAI、Claude、Gemini 等十家模型供應商。可用 Docker Compose 部署。
- **[ListenMiao](https://scorpio-meow.github.io/ListenMiao/)**（[影片](https://scorpio-meow.github.io/ListenMiao/film/)、[下載](https://github.com/Scorpio-meow/ListenMiao/releases/latest)、[原始碼](https://github.com/Scorpio-meow/ListenMiao)）<br>
  在自己的電腦用 Breeze ASR 做語音辨識，把台灣華語、中英夾雜與台語的錄音和影片轉成文字，會加標點、分辨說話者，也能先輸入人名、術語等熱詞，減少寫錯。校對完可匯出 Word、TXT、SRT 等七種格式，或把字幕燒進影片；也能從命令列、MCP 或 Agent Skill 使用。第一次啟動會下載約 9 GB 的模型。
- **[Threadkeep](https://scorpio-meow.github.io/Threadkeep/)**（[下載](https://github.com/Scorpio-meow/Threadkeep/releases/latest)、[原始碼](https://github.com/Scorpio-meow/Threadkeep)）<br>
  瀏覽器擴充功能，在 Threads 每篇貼文旁加一顆按鈕，點一下就存下原文、作者、時間、標籤、圖片和影片。存下的貼文可以搜尋、篩選、用七種格式匯出，也能做成[展示網站](https://scorpio-meow.github.io/Threadfolio-Example/)。電腦版 Chrome、Edge 等 Chromium 瀏覽器都能用，下載後到擴充功能頁手動載入。
- **[DrillMiao](https://scorpio-meow.github.io/DrillMiao/)**（[原始碼](https://github.com/Scorpio-meow/DrillMiao)）<br>
  線上練習與模擬考平台，給準備技能檢定或認證考試的人，打開網頁就能用。23 套題庫共 6,390 題，其中 11 套是技術士技能檢定；有單選、複選與簡答，可以只重練錯題，也看得到成績趨勢。
- **[CallMiao](https://github.com/Scorpio-meow/CallMiao)**<br>
  給服務櫃台用的自架取號叫號系統。一台伺服器提供取號機、櫃員工作台、大廳看板、手機進度頁與管理後台；看板用瀏覽器語音叫號，取號畫面可以嵌進你的網站。用 Bun 或 Node.js 執行，資料存在 SQLite。

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/6f-night.svg"><img src="assets/floors/6f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>Agent Skills

Agent Skills 是給 AI 助理讀的操作說明，有些附腳本，裝進 Claude Code、Codex、GitHub Copilot、Gemini CLI 等工具就能用。沒有 [Bun](https://bun.sh) 時，把指令裡的 `bunx` 換成 `npx`（Node.js 22.20 以上）。

**[LINE-skill](https://github.com/Scorpio-meow/LINE-skill)**：開發 LINE Bot、LIFF、LINE MINI App 與 LINE Login。整理了八類常踩的坑，並附三支 Python 腳本，分別用來查官方文件、操作 Messaging API 和測試 webhook。

```sh
bunx skills add Scorpio-meow/LINE-skill --skill line-dev -g
```

**[Threads-skill](https://github.com/Scorpio-meow/Threads-skill)**：寫 Threads API 串接程式、嵌入貼文，或用自己的權杖發文與看成效（[介紹網站](https://scorpio-meow.github.io/Threads-skill/)）。官方文件另外整理成 50 頁的 [Markdown 副本](https://github.com/Scorpio-meow/Threads-API)，方便搜尋或給 AI 讀。

```sh
bunx skills add Scorpio-meow/Threads-skill --skill threads-api -g
```

**[senior-network-engineer-skill-bundle](https://github.com/Scorpio-meow/senior-network-engineer-skill-bundle)**：給網路工程師的六個技能：一個跨廠牌的主技能，Palo Alto、Fortinet、Cisco、HPE Aruba 各一個，以及我補上的資安通報分流。fork 自 [JoeChin0416](https://github.com/JoeChin0416/senior-network-engineer-skill-bundle)。

```sh
bunx skills add Scorpio-meow/senior-network-engineer-skill-bundle --skill '*' -g
```

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/5f-night.svg"><img src="assets/floors/5f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>我怎麼做

- **資料留在自己手上**：ListenMiao 用本機模型時不上傳音訊，Threadkeep 與 DrillMiao 的資料只留在你的瀏覽器裡，AskMiao 可以只接自己架的 Ollama 或 vLLM。
- **答案查得到出處**：AskMiao 在句末標上 [1]、[2] 這樣的編號，對應到文件段落、PDF 頁碼或網頁；查不到時，要求模型直接說查不到。
- **動手前先問**：AskMiao 的 MCP 工具與非唯讀的 API 工具，預設要發問的人核准；LINE-skill 的寫入操作預設只試跑，加 `--yes` 才會送出。
- **能不裝就不裝**：Threadkeep 不依賴任何 npm 套件，也不用編譯；DrillMiao 的網站不用框架，執行時也不載入第三方套件。

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/4f-night.svg"><img src="assets/floors/4f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>常用技術

- **AI 與檢索**：RAG、FAISS、BM25、Cross-Encoder 重排、ReAct Agent、MCP、Agent Skills、語音辨識
- **平台整合**：LINE Messaging API、LIFF、Threads API、Manifest V3 擴充功能、OpenAPI
- **後端與前端**：Python、FastAPI、Bun、Node.js、Express、Socket.IO、SQLite、React、TypeScript、原生 JavaScript
- **部署**：Docker、GitHub Actions、GitHub Pages、本機推論（CPU、Intel GPU、NVIDIA、AMD）

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/3f-night.svg"><img src="assets/floors/3f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>GitHub 活動

<!--SKYLINE:START-->
<p align="center"><picture>
  <source media="(min-width: 900px) and (prefers-color-scheme: dark)" srcset="assets/skyline-night.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/skyline-night-narrow.svg">
  <source media="(max-width: 899px)" srcset="assets/skyline-dawn-narrow.svg">
  <img src="assets/skyline-dawn.svg" alt="近 12 個月 2,382 次貢獻：1 月 53、2 月 51、3 月 82、4 月 95、5 月 125、6 月 122、7 月 153、8 月 74、9 月 118、10 月 662、11 月 467、12 月 380" width="100%">
</picture></p>
<!--SKYLINE:END-->

<!--VERSIONS:START-->
| 專案 | 最新版本 | 日期 |
| --- | --- | --- |
| [ListenMiao](https://github.com/Scorpio-meow/ListenMiao) | [v0.7.33](https://github.com/Scorpio-meow/ListenMiao/releases/tag/v0.7.33) | 2026-&NoBreak;12-&NoBreak;28 |
| [Threadkeep](https://github.com/Scorpio-meow/Threadkeep) | [v2.12.1](https://github.com/Scorpio-meow/Threadkeep/releases/tag/v2.12.1) | 2026-&NoBreak;12-&NoBreak;27 |
| [AskMiao](https://github.com/Scorpio-meow/AskMiao) | [v2026.12.3](https://github.com/Scorpio-meow/AskMiao/releases/tag/v2026.12.3) | 2026-&NoBreak;12-&NoBreak;27 |
| [LINE-skill](https://github.com/Scorpio-meow/LINE-skill) | [v1.3](https://github.com/Scorpio-meow/LINE-skill/releases/tag/v1.3) | 2026-&NoBreak;12-&NoBreak;26 |
| [Threads-skill](https://github.com/Scorpio-meow/Threads-skill) | [v1.10](https://github.com/Scorpio-meow/Threads-skill/releases/tag/v1.10) | 2026-&NoBreak;12-&NoBreak;25 |

公開儲存庫 18 個（不含 fork）。依主要語言分：JavaScript 8 個、Python 7 個、COBOL 1 個，另外 2 個 GitHub 沒有標示語言。
<!--VERSIONS:END-->

其他樓層沒介紹到的，還有[替 VS Code 修正 Azure OpenAI 溫度參數的本機代理伺服器](https://github.com/Scorpio-meow/Azure-OpenAI-VS-Code-Proxy)和 [COBOL 銀行系統範例](https://github.com/Scorpio-meow/COBOL-Introductory-Examples)。

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/2f-night.svg"><img src="assets/floors/2f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>遊樂場

點機台就能在瀏覽器直接玩。

<p align="center"><a href="https://scorpio-meow.github.io/Liquid-Cipher/"><picture><source media="(max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="assets/arcade/liquid-cipher-still.webp" width="50%"><source media="(prefers-reduced-motion: reduce)" srcset="assets/arcade/liquid-cipher-still.webp" width="25%"><source media="(max-width: 899px)" srcset="assets/arcade/liquid-cipher.webp" width="50%"><img src="assets/arcade/liquid-cipher.webp" alt="液體解鎖：把混色的液體倒回各自的試管" width="25%" align="top"></picture></a><a href="https://scorpio-meow.github.io/Stardust-Labyrinth/"><picture><source media="(max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="assets/arcade/stardust-labyrinth-still.webp" width="50%"><source media="(prefers-reduced-motion: reduce)" srcset="assets/arcade/stardust-labyrinth-still.webp" width="25%"><source media="(max-width: 899px)" srcset="assets/arcade/stardust-labyrinth.webp" width="50%"><img src="assets/arcade/stardust-labyrinth.webp" alt="星塵迷宮：躲開幽靈撿完星塵" width="25%" align="top"></picture></a><a href="https://scorpio-meow.github.io/Quantum-Duel/"><picture><source media="(max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="assets/arcade/quantum-duel-still.webp" width="50%"><source media="(prefers-reduced-motion: reduce)" srcset="assets/arcade/quantum-duel-still.webp" width="25%"><source media="(max-width: 899px)" srcset="assets/arcade/quantum-duel.webp" width="50%"><img src="assets/arcade/quantum-duel.webp" alt="量子猜拳：和 AI 同時出招" width="25%" align="top"></picture></a><a href="https://scorpio-meow.github.io/Guess-the-number/"><picture><source media="(max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="assets/arcade/guess-the-number-still.webp" width="50%"><source media="(prefers-reduced-motion: reduce)" srcset="assets/arcade/guess-the-number-still.webp" width="25%"><source media="(max-width: 899px)" srcset="assets/arcade/guess-the-number.webp" width="50%"><img src="assets/arcade/guess-the-number.webp" alt="猜數字：數線隨猜測縮小範圍" width="25%" align="top"></picture></a></p>

- **[液體解鎖](https://scorpio-meow.github.io/Liquid-Cipher/)**（[原始碼](https://github.com/Scorpio-meow/Liquid-Cipher)）：把混在一起的試劑倒回各自的試管，讓每支只剩一種顏色。第 30 關起有看不見顏色的液層，第 60 關起有上鎖的試管，另有每日關卡。
- **[星塵迷宮](https://scorpio-meow.github.io/Stardust-Labyrinth/)**（[原始碼](https://github.com/Scorpio-meow/Stardust-Labyrinth)）：躲開三種幽靈，撿完所有星塵。關卡沒有上限，每關都先由程式走過一遍，確定能過關。
- **[量子猜拳](https://scorpio-meow.github.io/Quantum-Duel/)**（[原始碼](https://github.com/Scorpio-meow/Quantum-Duel)）：和 AI 同時出招，斬擊、格擋、蓄能互剋。困難模式的 AI 會記住你的出招習慣。
- **[猜數字](https://scorpio-meow.github.io/Guess-the-number/)**（[原始碼](https://github.com/Scorpio-meow/Guess-the-number)）：在次數用完前猜中，數線會隨每次猜測縮小範圍。

角落裡還有[用彈出視窗排出愛心的桌面小程式](https://github.com/Scorpio-meow/Love-in-Progress)。四款遊戲和它都收在[貓咪遊樂場](https://github.com/Scorpio-meow/Miao-Playground)。

## <picture><source media="(prefers-color-scheme: dark)" srcset="assets/floors/1f-night.svg"><img src="assets/floors/1f-dawn.svg" alt="" width="142" height="56" align="absmiddle"></picture>聯絡與回饋

問題與建議請留在各專案的 Issues：[AskMiao](https://github.com/Scorpio-meow/AskMiao/issues)、[ListenMiao](https://github.com/Scorpio-meow/ListenMiao/issues)、[Threadkeep](https://github.com/Scorpio-meow/Threadkeep/issues)、[DrillMiao](https://github.com/Scorpio-meow/DrillMiao/issues)、[CallMiao](https://github.com/Scorpio-meow/CallMiao/issues)、[LINE-skill](https://github.com/Scorpio-meow/LINE-skill/issues)、[Threads-skill](https://github.com/Scorpio-meow/Threads-skill/issues)。

合作或其他事情，寫信到 [yao921024@gmail.com](mailto:yao921024@gmail.com)。

<p align="center"><picture>
  <source media="(min-width: 900px) and (prefers-color-scheme: dark)" srcset="assets/street-night.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/street-night-narrow.svg">
  <source media="(max-width: 899px)" srcset="assets/street-dawn-narrow.svg">
  <img src="assets/street-dawn.svg" alt="黑貓在機車座墊上睡著了，旁邊的燈箱寫著謝謝光臨" width="100%">
</picture></p>
