<p align="center"><img src="icons/icon-128.png" width="88" alt=""></p>
<h1 align="center">Yahoo Search: Hide AI Summaries · Yahoo 搜尋－隱藏 AI 摘要</h1>
<p align="center"><b>English</b> · <a href="README.zh-TW.md">繁體中文</a></p>

<p align="center">Hides AI summaries in Yahoo search results and the “Explore AI summaries” box on the side.</p>

<p align="center">
  <a href="https://github.com/EGGFang/yahoo-search-hide-ai/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/EGGFang/yahoo-search-hide-ai?label=release&color=2563eb"></a>
  <a href="https://flozium.com/en/extensions/yahoo-search-hide-ai"><img alt="flozium.com" src="https://img.shields.io/badge/download-flozium.com-0f1115"></a>
  <img alt="Chrome · Edge · Brave · Firefox" src="https://img.shields.io/badge/Chrome%20%C2%B7%20Edge%20%C2%B7%20Brave%20%C2%B7%20Firefox-supported-16a34a">
  <img alt="Interface: English, Traditional Chinese" src="https://img.shields.io/badge/interface-English%20%C2%B7%20%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-858b96">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/github/license/EGGFang/yahoo-search-hide-ai?color=858b96"></a>
</p>

<p align="center">
  <a href="https://flozium.com/en/extensions/yahoo-search-hide-ai"><b>Website and download</b></a> ·
  <a href="https://flozium.com/en/install">Install guide</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

<p align="center"><img src="docs/compare.png" alt="Search results without and with the extension" width="860"></p>

> **Interface language:** English and Traditional Chinese. The extension has no settings or panel; its name and description follow your browser language.

## What it hides

- The AI summary in the result list
- The “Explore AI summaries” suggestions in the right-hand column

Everything else on the page stays where it was. It works on `tw.search.yahoo.com`, `search.yahoo.com`.

## How it works

The whole extension is one stylesheet, [`hide-ai.css`](./hide-ai.css), that Yahoo result pages load before they appear, so AI-generated answers never flash on screen. There is no script, no background process and no network request. It asks for no permissions beyond running on Yahoo search result pages.

If Yahoo changes its page and something slips through, please [open an issue](../../issues) with the search you used.

## Install

Download the package for your browser from [flozium.com](https://flozium.com/en/extensions/yahoo-search-hide-ai) or [Releases](../../releases):

| Browser | File | How to install |
| --- | --- | --- |
| Chrome 105+, Edge, Brave, Opera, Arc | `yahoo-search-hide-ai-chromium-x.y.z.zip` | Unzip → extensions page → switch on Developer mode → "Load unpacked" |
| Firefox 121+ | `yahoo-search-hide-ai-firefox-x.y.z.zip` (or the signed `.xpi`) | `about:debugging#/runtime/this-firefox` → "Load Temporary Add-on" |

Step-by-step guide with pictures: <https://flozium.com/en/install>

## Where your data goes

Nowhere. The extension doesn't read, store or send anything. See the [privacy policy](https://flozium.com/en/privacy).

## Development

This folder is the Chromium build as-is, so you can "Load unpacked" it directly.

```bash
python build.py      # builds dist/yahoo-search-hide-ai-chromium-<v>.zip and dist/yahoo-search-hide-ai-firefox-<v>.zip
```

The interface text is in `_locales/en` and `_locales/zh_TW`. `build.py` adds the Firefox gecko ID to the Firefox package.

### Releasing a new version

1. Bump `version` in `manifest.json` and add a `## vX.Y.Z` section to `CHANGELOG.md`
2. `git tag vX.Y.Z && git push origin main vX.Y.Z`
3. GitHub Actions builds both packages and publishes the Release; flozium.com picks it up within 15 minutes

(Optional) Set `AMO_JWT_ISSUER` and `AMO_JWT_SECRET` ([Firefox add-on API keys](https://addons.mozilla.org/developers/addon/api/key/)) in the repo secrets and each Release also gets a signed `.xpi` that installs permanently.

## Links

- Website and download: <https://flozium.com/en/extensions/yahoo-search-hide-ai>
- More extensions: <https://flozium.com/en/>
- Report a problem: [GitHub Issues](../../issues) or [service@flozium.com](mailto:service@flozium.com)

## Disclaimer

This is an independent tool and has nothing to do with Yahoo. Yahoo is a trademark of its owner.

## License

[MIT](LICENSE) © Flozium
