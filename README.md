# room-4104-rpg

[繁體中文](#繁體中文) | [English](#english)

## 繁體中文

《4104套房》的俯視像素故事場景改編。

目前可看全部二十三章：從〈新工作〉、〈迷失〉、電梯異常與 4101 室內，一路到 4104 十處痕跡、熄燈、照片上的路與開放式結局〈大樓外〉。

### 形式

- 故事場景演出，不是玩家操控型遊戲
- 自動播放，同時支援點一下進下一句
- RPG Maker 風格的俯視像素畫面，用網頁技術製作
- 原創程式手繪像素素材，不使用 RPG Maker RTP 素材
- 深藍黑夜恐怖色調：冷色日光燈、警衛室的一點暖光、暗紅色異常提示

### 製作方式

可重用的製作規則放在 companion repo `story-rpg-skills`。Agent 應先讀那個 repo，再讀本專案的 `AGENTS.md`，不用每次重新說明流程。

### 目前內容

- `index.html`：可直接開啟的第一幕網頁演出（自動播放／點畫面進下一句）
- `docs/production-bible.md`：核心氣氛、主要場景與主角煒的設定
- `docs/scene-01-elevator.md`：第一幕電梯場景骨架
- `assets/characters/make_wei_pixel.py`：煒的四方向像素 sprite 產生器

### 公開 repo 規則

這個 repo 是公開的。不要 commit secret、token、私人連結、個人資料或本機路徑。執行時需要的 secret 放在環境變數或 secret manager。

安全性掃描使用 GitHub CodeQL default setup，不另外維護自訂 CI。

---

## English

A top-down pixel story-scene adaptation of the horror novel 《4104套房》
(*Room 4104*).

The current build covers all twenty-three chapters, from Wei's dorm room
and first shift handover through the elevator anomaly, Room 4101, the ten
traces inside Room 4104, the blackout, and the open ending outside the
building.

### Format

- Story-scene performance, not player-controlled gameplay
- Autoplay plus click/tap to advance
- RPG Maker-style top-down pixel presentation built with web technology
- Original code-drawn pixel assets; no RPG Maker RTP assets
- Deep blue / black-night horror palette with cold fluorescent light, one warm
  guard-room light, and dark-red abnormal indicators

### Production method

Reusable rules live in the companion `story-rpg-skills` repository. Agents
should read that repository first, then this project's `AGENTS.md`, so the
production process does not need to be re-explained every time.

### Current contents

- `index.html` - playable first-scene web performance (autoplay / click to advance)
- `docs/production-bible.md` - core feeling, main locations, and Wei's design
- `docs/scene-01-elevator.md` - first-scene elevator storyboard outline
- `assets/characters/make_wei_pixel.py` - generator for Wei's four-direction
  pixel sprite sheet

### Public-repository rule

This repository is public. Never commit secrets, tokens, private links,
personal data, or local machine paths. Runtime secrets belong in environment
variables or a secret manager.

Security scanning uses GitHub CodeQL default setup; no custom CI is maintained.
