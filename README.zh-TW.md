<p align="center"><img src="icons/icon-128.png" width="88" alt=""></p>
<h1 align="center">Yahoo 搜尋－隱藏 AI 摘要 · Yahoo Search: Hide AI Summaries</h1>
<p align="center"><a href="README.md">English</a> · <b>繁體中文</b></p>

<p align="center">隱藏 Yahoo 奇摩搜尋結果的 AI 摘要與側欄的「探索 AI 摘要」。</p>

<p align="center">
  <a href="https://github.com/EGGFang/yahoo-search-hide-ai/releases/latest"><img alt="最新版本" src="https://img.shields.io/github/v/release/EGGFang/yahoo-search-hide-ai?label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC&color=2563eb"></a>
  <a href="https://flozium.com/zh-tw/extensions/yahoo-search-hide-ai"><img alt="flozium.com" src="https://img.shields.io/badge/%E4%B8%8B%E8%BC%89-flozium.com-0f1115"></a>
  <img alt="Chrome · Edge · Brave · Firefox" src="https://img.shields.io/badge/Chrome%20%C2%B7%20Edge%20%C2%B7%20Brave%20%C2%B7%20Firefox-supported-16a34a">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/github/license/EGGFang/yahoo-search-hide-ai?color=858b96"></a>
</p>

<p align="center">
  <a href="https://flozium.com/zh-tw/extensions/yahoo-search-hide-ai"><b>官方網站與下載</b></a> ·
  <a href="https://flozium.com/zh-tw/install">安裝教學</a> ·
  <a href="CHANGELOG.md">更新紀錄</a>
</p>

<p align="center"><img src="docs/compare.png" alt="未安裝與安裝後的搜尋結果" width="860"></p>

> **介面語言：** 英文、繁體中文。這個擴充功能沒有設定頁或面板，名稱和說明會跟著瀏覽器的語言。

## 會隱藏什麼

- 結果列表裡的 AI 摘要
- 右側欄的「探索 AI 摘要」建議

頁面上其他東西都不會動。支援 `tw.search.yahoo.com`、`search.yahoo.com`。

## 怎麼運作

整個擴充功能只有一個樣式表 [`hide-ai.css`](./hide-ai.css)，Yahoo 搜尋結果頁在顯示之前就會套用，所以 AI 摘要不會先閃一下才消失。沒有程式碼、沒有背景程式，也不連任何網路。除了在 Yahoo 搜尋結果頁執行之外，不需要任何權限。

如果 Yahoo 改版後有東西漏掉，請到 [Issues](../../issues) 回報，附上你搜尋的關鍵字。

## 安裝

到 [flozium.com](https://flozium.com/zh-tw/extensions/yahoo-search-hide-ai) 或 [Releases](../../releases) 下載你的瀏覽器用的版本：

| 瀏覽器 | 檔案 | 安裝方式 |
| --- | --- | --- |
| Chrome 105+、Edge、Brave、Opera、Arc | `yahoo-search-hide-ai-chromium-x.y.z.zip` | 解壓縮 → 擴充功能頁開啟「開發人員模式」→「載入未封裝項目」 |
| Firefox 121+ | `yahoo-search-hide-ai-firefox-x.y.z.zip`（或簽署版 `.xpi`） | `about:debugging#/runtime/this-firefox` →「載入暫時性附加元件」 |

完整圖文教學：<https://flozium.com/zh-tw/install>

## 資料存在哪

哪裡都沒有。這個擴充功能不讀取、不儲存、也不傳送任何資料。詳見 [隱私權政策](https://flozium.com/zh-tw/privacy)。

## 開發

這個資料夾本身就是 Chromium 版擴充功能，可直接「載入未封裝項目」。

```bash
python build.py      # 產生 dist/yahoo-search-hide-ai-chromium-<v>.zip 與 dist/yahoo-search-hide-ai-firefox-<v>.zip
```

介面文字在 `_locales/en` 和 `_locales/zh_TW`。`build.py` 會在 Firefox 版加上 gecko ID。

### 發布新版本

1. 修改 `manifest.json` 的 `version`，並在 `CHANGELOG.md` 新增 `## vX.Y.Z` 段落
2. `git tag vX.Y.Z && git push origin main vX.Y.Z`
3. GitHub Actions 會建置兩個版本並建立 Release；flozium.com 在 15 分鐘內讀到新版

（選用）在 repo 的 Secrets 設定 `AMO_JWT_ISSUER`、`AMO_JWT_SECRET`（[Firefox 附加元件 API 金鑰](https://addons.mozilla.org/developers/addon/api/key/)），Release 會額外附上可永久安裝的簽署版 `.xpi`。

## 相關連結

- 官方網站與下載：<https://flozium.com/zh-tw/extensions/yahoo-search-hide-ai>
- 更多擴充功能：<https://flozium.com/zh-tw/>
- 回報問題：[GitHub Issues](../../issues) 或 [service@flozium.com](mailto:service@flozium.com)

## 免責聲明

這是我們自己做的工具，跟 Yahoo 官方沒有關係。Yahoo 是其所有者的商標。

## 授權

[MIT](LICENSE) © Flozium
