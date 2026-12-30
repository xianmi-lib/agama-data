# agama-data — 莊春江工作站阿含與巴利經典對讀語料（公開典藏快照）

**語言 / Language**：繁體中文 | [English](README.en.md)

本倉為**莊春江居士**（2025 年 8 月辭世）畢生所築「[莊春江工作站](https://agama.buddhason.org/)」阿含經南北傳對讀與巴利經典漢譯語料之**公開典藏快照**，由[顯密文庫](https://www.xianmi.co/)於 2026-12-30 自原站完整無損搶救整理，依原站家屬所授不可撤銷之 **CC BY-NC-SA 4.0** 協議公開釋出，供佛學研究、數位人文檢索與多副本長期保存。

- **線上閱讀專區（永久免費、零廣告）**：[正體原字版](https://www.xianmi.co/zh-tw/agama/) ｜ [簡體版](https://www.xianmi.co/agama/)
- **本倉定位**：UTF-8 結構化正體原字語料 + Draft 2020-12 JSON Schema + 每經原始檔案 SHA-256 溯源 + 離線校驗腳本；原著 7 冊原版 PDF 隨同版本 [GitHub Release](https://github.com/xianmi-lib/agama-data/releases) 附件發布。

---

## 收錄規模（`v1.0.0`，2026-12-30 快照）

| 類別 | 路徑 | 規模與說明 |
| --- | --- | --- |
| **總目與元資料** | `data/manifest.json` | 24 部經典摘要、7 部原著資訊（含 Release PDF SHA-256）、5 處大正本併經對照、原站理念/使命/服務/主張 |
| **24 部經典正文（JSONL）** | `data/suttas/*.jsonl` | 共 **7,348 篇經文**（每行一篇獨立 JSON）：四部阿含南北傳對讀（2,082 篇）、漢譯南傳四部暨憂陀那/如是語（3,948 篇）、小部十三種暨彌蘭王經（1,318 篇，含 2023–2025 辭世前所譯《本生》117 篇，並搶救補全原站 `Su.js` 筆誤孤頁 `Su48`《經集·在崩解前經》） |
| **共用阿含名相註解** | `data/glossary-notes.json` | **999 條**全站共用名相註解（覆蓋經文內 215,902 處呼叫，0 缺鏈） |
| **四部阿含主旨索引** | `data/topics.json` | 雜/中/長/增壹阿含七大分類主題索引，共 **1,165 項主題** |
| **莊春江原著 7 部** | `data/books/*.json` | **279 章**完整 UTF-8 正文（原站 54 個舊 Big5 章節已無損轉碼）+ **15 張原書插圖**（`assets/book-img/`）；7 冊原版 PDF 附於 Release `v1.0.0` |
| **巴利自學與導讀** | `data/study-and-misc.json` | 4 講《簡易巴利經文解讀自學》、《日常的省察》（`anf`）、《雜阿含經的組織》導論 |
| **JSON Schema** | `schemas/*.schema.json` | 6 份 Draft 2020-12 結構定義，全量約束所有 JSON 與 JSONL 記錄 |

### 24 部經典明細（`data/suttas/`）

| 分組 | 檔案 | 經典 | 篇數 | 備註 |
| --- | --- | --- | ---: | --- |
| **北傳阿含對讀** | `sa.jsonl` | 雜阿含經 | 1,357 | 南北傳對讀 + 正聞本/佛光本經號對照 + 主旨索引 |
| | `ma.jsonl` | 中阿含經 | 222 | 南北傳對讀 + 比對按語 + 主旨索引 |
| | `da.jsonl` | 長阿含經 | 30 | 南北傳對讀 + 主旨索引 |
| | `aa.jsonl` | 增壹阿含經 | 473 | 序品暨 472 經南北傳對讀 + 主旨索引 |
| **南傳五部（四部暨二小典）** | `sn.jsonl` | 相應部 | 1,806 | 漢巴對讀（五篇五十六相應） |
| | `mn.jsonl` | 中部 | 152 | 漢巴對讀 |
| | `dn.jsonl` | 長部 | 34 | 漢巴對讀 |
| | `an.jsonl` | 增支部 | 1,764 | 漢巴對讀（一集至十一集） |
| | `ud.jsonl` | 憂陀那 | 80 | 漢巴對讀 |
| | `it.jsonl` | 如是語 | 112 | 漢巴對讀 |
| **小部十三種暨彌蘭王經** | `kh.jsonl` | 小誦 | 9 | 漢巴對讀 |
| | `dh.jsonl` | 法句經 | 26 | 二十六品全譯 |
| | `su.jsonl` | 經集 | 73 | 含搶救補全原站 `Su.js` 筆誤孤頁 `su/48` |
| | `vi.jsonl` | 天宮事 | 85 | 漢巴對讀 |
| | `pv.jsonl` | 餓鬼事 | 51 | 漢巴對讀 |
| | `th.jsonl` | 長老偈 | 112 | 漢巴對讀 |
| | `ti.jsonl` | 長老尼偈 | 73 | 漢巴對讀 |
| | `ap.jsonl` | 阿波陀那經 | 603 | 佛與長老長老尼本行譬喻 |
| | `bv.jsonl` | 佛種姓 | 29 | 漢巴對讀 |
| | `cp.jsonl` | 所行藏 | 35 | 漢巴對讀 |
| | `ps.jsonl` | 無礙解道 | 30 | 漢巴對讀 |
| | `ni.jsonl` | 義釋 | 39 | 大義釋與小義釋 |
| | `ja.jsonl` | 本生經典 | 117 | 莊老師 2023–2025 辭世前所譯至二集 |
| | `mi.jsonl` | 彌蘭王經 | 36 | 漢巴對讀 |

### 莊春江原著 7 部（`data/books/` + Release PDF）

| 編號 | 書名 | 章節數 | Release PDF 檔名 |
| --- | --- | ---: | --- |
| `bb` | 學佛的基本認識 | 41 | `bb.pdf` |
| `buhis` | 印度佛教思想史要略 | 41 | `buhis.pdf` |
| `ann` | 阿含經南北傳對讀摘記 | 17 | `ann.pdf` |
| `as` | 阿含經故事選 | 107 | `as.pdf` |
| `nn20` | 雜阿含經二十選 | 31 | `nn20.pdf` |
| `mn12` | 中阿含經十二選 | 15 | `mn12.pdf` |
| `tb` | 阿含經隨身剪輯 | 27 | `tb.pdf` |

---

## 語料紀律與版權邊界

- **只收正體原字**：保留莊春江居士原站正體中文原貌，不冗餘存放機器繁轉簡複本；各經文均在 `source.raw_sha256` 記載 2026-12-30 自原站抓取之原始位元組 SHA-256，確保可追溯核驗。
- **不改動佛典與譯註正文**：所有改作僅限編碼統一（Big5 → UTF-8）、舊式 JavaScript 結構化展開、8,955 處跨經互鏈靜態化及 `Su48` 斷鏈搶救，詳見 [NOTICE](NOTICE)。
- **嚴格排除第三方版權內容**：原站所託管或連結之第三方作品（悼念頁 `/ccc/`、印順導師與呂勝強老師影音課程 `/d.htm` 與 `/video/`、阿姜查與佛使比丘譯著摘錄 `book/aps/`、烏·普那難陀長老開示 `/pa/`、基於水野弘元辭典之線上巴利字典 `study/dic.php`）均已徹底剔除，絕不收錄於本倉或 Release 附件中。

---

## 快速讀取與離線校驗

### Python 讀取範例

```python
import json

with open("data/suttas/sa.jsonl", encoding="utf-8") as f:
    sa1 = json.loads(next(f))

print(sa1["id"], sa1["title"])
print("平行對應:", sa1["meta"]["south_ref"])
print("原始檔案 SHA-256:", sa1["source"]["raw_sha256"])
print("引用共用名相數:", len(sa1["glossary_note_ids"]))
```

### 全量離線校驗

需 Python 3.10+ 與 `jsonschema>=4.19`，可一次性驗證全部檔案的 `SHA256SUMS.txt`、`datapackage.json`、6 份 Draft 2020-12 Schema（含 7,348 篇 JSONL 逐行校驗）、名相/插圖/主題參照完整性與第三方隔離閘門：

```bash
python3 scripts/validate.py
```

---

## 授權與引用

本資料倉全體遵循 **CC BY-NC-SA 4.0**（知識共享「姓名標示-非商業性-相同方式分享 4.0 國際」）授權條款，完整法條見 [LICENSE](LICENSE)，詳細署名與改作聲明見 [NOTICE](NOTICE)。

學術引用元資料見 [CITATION.cff](CITATION.cff)（GitHub 右側可一鍵複製），建議署名：

> 莊春江原著譯註（莊春江工作站 agama.buddhason.org）；顯密文庫典藏整理，`agama-data` v1.0.0（2026-12-30），CC BY-NC-SA 4.0。
