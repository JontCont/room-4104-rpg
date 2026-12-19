# room-4104-rpg

[繁體中文](#繁體中文) | [English](#english)

[![Security](https://github.com/JontCont/room-4104-rpg/actions/workflows/security.yml/badge.svg)](https://github.com/JontCont/room-4104-rpg/actions/workflows/security.yml)

## 繁體中文

《4104套房》的俯視像素故事場景改編。

第一個製作目標是電梯段落：夜班警衛、自己停靠的電梯、不該信任的聲音，以及格局錯誤的四樓長走廊。

### 形式

- 故事場景演出，不是玩家操控型遊戲
- 自動播放，同時支援點一下進下一句
- RPG Maker 風格的俯視像素畫面，用網頁技術製作
- 原創程式手繪像素素材，不使用 RPG Maker RTP 素材
- 深藍黑夜恐怖色調：冷色日光燈、警衛室的一點暖光、暗紅色異常提示

### 製作方式

可重用的製作規則放在 companion repo `story-rpg-skills`。Agent 應先讀那個 repo，再讀本專案的 `AGENTS.md`，不用每次重新說明流程。

### 目前內容

- `docs/production-bible.md`：核心氣氛、主要場景與主角煒的設定
- `docs/scene-01-elevator.md`：第一幕電梯場景骨架
- `assets/characters/make_wei_pixel.py`：煒的四方向像素 sprite 產生器

### 公開 repo 規則

這個 repo 是公開的。不要 commit secret、token、私人連結、個人資料或本機路徑。執行時需要的 secret 放在環境變數或 secret manager。

CI 會在每次 push 與 pull request 執行 `tools/security_scan.py`，掃描 secret、私人連結、email、本機路徑與長 ID；掃到就讓檢查失敗。

---

## English

A top-down pixel story-scene adaptation of the horror novel 《4104套房》
(*Room 4104*).

The first production target is the elevator sequence: a night guard, an
elevator that arrives by itself, a voice that should not be trusted, and a
fourth-floor corridor whose layout is wrong.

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

- `docs/production-bible.md` - core feeling, main locations, and Wei's design
- `docs/scene-01-elevator.md` - first-scene elevator storyboard outline
- `assets/characters/make_wei_pixel.py` - generator for Wei's four-direction
  pixel sprite sheet

### Public-repository rule

This repository is public. Never commit secrets, tokens, private links,
personal data, or local machine paths. Runtime secrets belong in environment
variables or a secret manager.

CI runs `tools/security_scan.py` on every push and pull request to scan for secrets, private links, email addresses, local paths, and long numeric IDs; any finding fails the check.
