# 首頁圖片怎麼產生

| 腳本 | 做什麼 | 什麼時候跑 | 環境變數 |
| --- | --- | --- | --- |
| `update_profile.py` | 查 GitHub 的貢獻數與最新版本，重畫天際線並更新 README | GitHub Actions 每天跑一次 | `GITHUB_GRAPHQL_URL`、`OWNER`、`GITHUB_TOKEN` |
| `build_assets.py` | 畫屋頂、樓層招牌、作品招牌與街道 | 改插圖，或換掉 `assets/shots` 裡的產品截圖之後 | 不需要 |
| `record_arcade.py` | 開瀏覽器玩四款遊戲，把過程錄進機台 | 遊戲改版之後 | `GAMES_URL` |
| `build_glyphs.py` | 從字型檔取出 `LETTERS` 列出的字 | 圖裡要用新的字時 | `FONT_PATH` |

前兩支只用 Python 標準函式庫：

```sh
python scripts/build_assets.py
```

```sh
GITHUB_GRAPHQL_URL=https://api.github.com/graphql OWNER=Scorpio-meow GITHUB_TOKEN=$(gh auth token) python scripts/update_profile.py
```

錄遊戲要有 Microsoft Edge。`GAMES_URL` 填四款遊戲共同的上層網址。只想錄其中一款時，在指令最後加上名稱，例如 `liquid-cipher`：

```sh
GAMES_URL=https://scorpio-meow.github.io uv run --with playwright --with pillow python scripts/record_arcade.py
```

`FONT_PATH` 填[昭源環方](https://github.com/chiron-fonts/chiron-go-round-tc)的可變字重 TTF：

```sh
FONT_PATH=字型檔路徑 uv run --with fonttools --with brotli python scripts/build_glyphs.py
```

## 改內容

- **產品截圖**：四件作品放 `assets/shots/<作品>-night.webp` 與 `<作品>-dawn.webp`，比例 8:5（目前 1120×700），其他比例會被裁切。CallMiao 用的是 `callmiao-lobby.webp`、`callmiao-kiosk.webp` 與 `callmiao-ticket.webp`。
- **圖中文字**：都在 `profile_art/`。屋頂在 `hero.py`，樓層在 `signs.py`，作品招牌在 `cards.py`，機台在 `arcade.py`，天際線在 `skyline.py`，街道在 `street.py`。
- **新的字**：先加進 `build_glyphs.py` 的 `LETTERS`（900 是店名與標題，700 是標語與圖例），執行 `build_glyphs.py`，再重跑畫那張圖的腳本。
- **樓層**：增減樓層時，首頁 README 的目錄、標題與圖片路徑要一起改。
- **`<picture>` 的順序**：不能隨意調換。訪客把 GitHub 固定成深色或淺色時，網站會改寫 `(prefers-color-scheme: dark)` 這種來源，連同一行的寬度條件也會失效。
  - 屋頂、天際線與街道是透明底，配錯主題會看不清楚，所以寬版深色放第一個。代價是固定深色的手機會載入寬版的圖。
  - 作品招牌自帶底色，但寬度錯了會排不成兩欄，所以窄版放第一個。條件寫成 `(prefers-color-scheme:dark)`，冒號後面刻意不留空格，網站就不會改寫它。代價是視窗不到 1100px，而且 GitHub 的主題和系統不同時，招牌的深淺會跟著系統。

`assets/logo.png` 是吉祥物原圖，首頁沒有用到。

`assets/` 也留著 2026 年 12 月改版前的圖，首頁已經不用，但請不要刪掉：`footer*.svg`、`h-*.svg`、`hero.svg`、`hero-light.svg`、`stats*.svg`、`logo-256.png`，以及 `shots/` 的 `AskMiao.webp`、`DrillMiao.webp`、`ListenMiao.png`、`Threadkeep.png`。

## 授權

- `profile_art/data/glyphs.json` 的字形取自昭源環方，採用 [SIL OFL 1.1](profile_art/data/licenses/chiron-goround-tc-OFL.txt)。
- `profile_art/data/scorpius.json` 的星點取自 [d3-celestial](https://github.com/ofrohn/d3-celestial)，採用 [BSD-3-Clause](profile_art/data/licenses/d3-celestial-BSD-3-Clause.txt)。
