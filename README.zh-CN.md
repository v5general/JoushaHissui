<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="docs/banners/autumn-still.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/banners/spring-still.gif">
  <source media="(prefers-color-scheme: dark)" srcset="docs/banners/autumn.gif">
  <img src="docs/banners/spring.gif" width="100%" alt="剃发的琵琶法师把琴搁在膝上，隔海望向故都。春日，案头是一张白纸；秋夜，法师已老，纸上写满了一门的故事。">
</picture>

<h1 align="center">盛者必衰 · Josha Hissui</h1>

<p align="center"><em>来客将琵琶横在膝上，问我想听哪一代先人的事。我把一张白纸放在他面前。</em></p>

<p align="center">
  <a href="CHANGELOG.md"><img src="docs/badges/version.svg" alt="模组版本"></a>
  <a href="#快速安装"><img src="docs/badges/ck3.svg" alt="支持的 CK3 版本"></a>
  <a href="#五种结局"><img src="docs/badges/endings.svg" alt="5 种结局"></a>
  <a href="#文学与视听"><img src="docs/badges/passages.svg" alt="60 则摘句"></a>
</p>

<p align="center">
  以《平家物语》为灵感，在《十字军之王 III》中写下你这一门的兴亡。
</p>

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <strong>简体中文</strong> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a></p>

<p align="center"><a href="#快速安装">快速安装</a> &nbsp;·&nbsp; <a href="#宗族兴亡录">怎么玩</a> &nbsp;·&nbsp; <a href="#文学与视听">文学与视听</a> &nbsp;·&nbsp; <a href="#兼容与排错">常见问题</a> &nbsp;·&nbsp; <a href="#开发与验证">参与开发</a> &nbsp;·&nbsp; <a href="LICENSE.md">许可协议</a></p>

---

**王冠旁落，一门的故事就讲完了吗？** 继承人手里只剩一郡，可海峡对岸的远亲还守着一个王国。琵琶法师把两边都记进了同一卷。

从你开卷的那一天起，兴亡录便跟着整个宗族走，分家也不例外。它记下你打过的仗，却不会为了应验书名，替你安排一场败仗。等到可以收笔时，你可以选定[五种结局](#五种结局)中的一种，也可以把下一页留给后人。写完终章，游戏仍会继续。

## 快速安装

**CK3 1.21.x · Windows**。无需 Python 或自备素材，即可体验宗族挑战和文学加载提示。不依赖《东方王朝》或 Shogunate。

<details>
<summary><strong>继续旧存档？无需重装，先看这里</strong></summary>

保留原安装目录、启动器注册文件名、私人素材和播放集顺序。不要用干净发行包覆盖现有安装，也不要同时启用两份。旧档若提示缺少更名前的 Mod，先核对当前启用的条目是否指向原目录。读档后打开「回顾一门兴亡」，核对开卷日期，再另存新档。

</details>

### 首次安装

1. **找到 Mod 根目录。** 关闭 CK3 和启动器。在 GitHub 选择 **Code → Download ZIP**，解压后把含有 `common/` 和 `events/` 的那一层目录放到固定位置，例如 `C:\Mods\JoushaHissui`。
2. **检查根目录有没有 `descriptor.mod`。** 没有就把 [distribution/descriptor.mod](distribution/descriptor.mod) 复制到根目录。打包工具生成的 ZIP 已经带有这个文件，已有配置不要覆盖。
3. **让启动器找到它。** 把根目录的 `descriptor.mod` 复制到 Windows「文档」下的 `Paradox Interactive\Crusader Kings III\mod`，将**副本**改名为 `JoushaHissui.mod`。在副本末尾另起一行，写入实际的 Mod 根目录，路径用正斜杠：

   ```text
   path="C:/Mods/JoushaHissui"
   ```

4. **启用 Mod。** 在启动器「所有已安装 Mod」中找到 **盛者必衰 | Josha Hissui**，加入当前播放集并启用。若同时使用《东方王朝》或 Shogunate，把本 Mod 排在它下方。

### 开启第一卷

选择任意有宗族的角色，不限地图或文化。打开 **决议 → 开启盛者必衰 → 请琵琶法师入座**。看到「琵琶初响」，兴亡录就已开卷。只想读加载画面上的文学摘句，可以跳过这项决议。

## 宗族兴亡录

> 今夜，琵琶法师把先前的一段重弹了一遍。指法未变，听来却已不同。
>
> ——「无常之兆」

继位或兵败后，打开 **决议 → 回顾一门兴亡**，就能把开卷、鼎盛和当下的家业放在一起看。回顾不花费资源，没有冷却时间，也不会多算一年。

| 篇章 | 游戏中发生了什么 |
| --- | --- |
| 琵琶初响 | 记下开卷日期、辖郡、领主、最高头衔等级、核心兵力和宗族威望等级。 |
| 荣华之极 | 宗族达到鼎盛，记下这一年的实力、主位与故都。开卷时已足够强盛也能直接进入此章。 |
| 无常之兆 | 主君离世、同宗争位、兵败或失地等变故第一次出现。从此，后人都与变故前的鼎盛时期相比。 |
| 一门离都 | 连续两次年度清点发现故都已不归本族统治。日后若能收复，卷中会同时留下离都和归来的记录。 |

- **换了继承人，记录还在吗？** 同宗继位接着写，换到其他宗族则不会带走旧卷。多人同宗共用一卷，任何一位同宗玩家都能收笔。
- **离结局还差几年？** 在「变故与结局」中查看历次危机、故都归属和连续达标年数。可以暂且合卷，但局势一变，今天能选的结局也可能消失。
- **怎么收笔或重开？** 达成条件后选择「就以此为终章」。若想不判结局就重开，在回顾首页选择「中止这部兴亡录」并确认。下次开卷时，从那一天的家业重新记起。

<details>
<summary><strong>规则详解：领地怎么算？什么才算鼎盛、失都和重大危机？</strong></summary>

**宗族版图**按伯爵及以上有地领主的辖郡计算。同宗国王治下的同宗公爵也算一位领主，但其领地不会重复相加。「互不统属的辖区」看封臣关系，不看族谱上有几个分家。

**一门的核心**是最大辖区的统治者，不一定是玩家。鼎盛时，这位统治者的首都和主头衔分别成为故都和鼎盛主位。核心兵力也只看最大辖区；最高实封等级则看全宗族（2 伯爵、3 公爵、4 国王、5 皇帝、6 霸主）。等级为 0 只表示没有合格的实封领主。

**鼎盛**满足以下任一条件即可：

- 至少一位国王或更高等级的实封领主，全族统治至少 20 郡；
- 最高实封至少为公爵，全族有至少 3 位符合条件的领主，共统治至少 15 郡。

首次变故前，若仍满足鼎盛条件，且辖郡数与最高等级都不低于原记录、至少一项提高，就用当次清点的整组数据更新鼎盛记录。不同年份的最佳数字不会拼在一起。

**变故**包括鼎盛主君或主位持有者离世、内战、同宗争位、作为主战方战败、主位旁落、失去故都，以及相较鼎盛失去至少 25% 的辖郡或 40% 的核心兵力。单次败仗、丧主或兵损不会直接判定衰亡。

**重大危机**指鼎盛主位旁落、确认离都，或辖郡较鼎盛减少至少 40%。只有故都郡的持有者和所有上级都不属本宗，才算失去故都。迁都、短暂的军事占领，或把故都封给仍受本族统治的外姓封臣，都不算离都。

**年度清点**每宗族每年最多一次。没有玩家扮演该宗族时，战争与死亡仍可能留痕，但不做年度清点。漏掉完整一年会重置连续计数，不会补算。回顾时若条件已不成立，对应计数也会清零。最后一位族人死亡时只记绝嗣日期，不授予政治结局。

</details>

## 五种结局

失去王冠后，仍有机会从故土之外重建家业。也可以试着守住鼎盛，让等着讲述衰亡的琵琶法师一直等下去。

<details>
<summary><strong>展开查看全部结局名称与达成条件（含剧透）</strong></summary>

下表中的「剩余」指当前辖郡占鼎盛辖郡的比例。「连续」按年度清点次数计算，收笔时还会再检查一次。

| 结局 | 连续 | 达成条件 |
| --- | ---: | --- |
| 盛者必衰 | 3 年 | 故都不在手中，剩余 ≤20%，且没有王级及以上实封。结算时须已确认离都。宗族尚存但全失领地也可达成。 |
| 一门离散 | 3 年 | 鼎盛主位旁落，至少有两个互不统属的辖区，最大辖区不超过**当前**总辖郡的一半。若同时能结算「盛者必衰」，后者优先。 |
| 荣华的残照 | 3 年 | 仍有领地，剩余 ≤50%，且最高等级下降或已确认离都而未收复。不能同时处于衰亡或离散状态。 |
| 抗拒无常之人 | 5 年 | 经历重大危机后，辖郡恢复至鼎盛的 80% 以上（含），最高等级不低于鼎盛，且不再离散。 |
| 琵琶法师的败北 | 30 年 | 从未发生重大危机，守住故都与鼎盛主位，最高等级不低于鼎盛，剩余 ≥80%。 |

例如，鼎盛时有 30 郡，后来只剩 18 郡，就已遭遇重大危机。若重整到 24 郡，恢复原有最高等级且不再离散，连续保持 5 次年度清点，就能以「抗拒无常之人」收笔。

</details>

## 文学与视听

进入剧本或读取存档时，加载画面会显示一则附有书名与卷章的军记摘句。游戏刚启动时不显示。切换游戏语言即可阅读日文原文、简中或英文译文。

<details>
<summary><strong>查看三部军记物语的选文与底本</strong></summary>

选文来自[《保元物语》](sources/hogen.json)（15 则）、[《平治物语》](sources/heiji.json)（15 则）和[《平家物语》](sources/heike.json)（30 则），共 60 则，分配到游戏的 151 个加载提示位。兴亡录中的事件则是为玩家宗族创作的故事。

底本为丸冈桂、松下大三郎共编的[《國文大觀》第八卷](https://dl.ndl.go.jp/pid/991360)（板仓屋书房，1904 年）。引文档案保留卷章、影印图号、原文、译文与核验标记。[查看馆藏与公版标记](https://dl.ndl.go.jp/api/iiif/991360/manifest.json)。

</details>

### 自定义背景与音乐（可选）

以下均为可选功能。先安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)，关闭游戏和启动器，在 Mod 根目录打开 PowerShell。首次运行时，uv 会准备 Python 3.11+ 和相应依赖。

<details>
<summary><strong>把摘句移到右下角，或为固定首图生成界面</strong></summary>

将下方路径换成自己 CK3 安装目录下包含 `gui/` 的 `game` 文件夹。在首次设置固定首图前或 CK3 更新后运行。脚本只读取游戏原文件，在本地生成界面。已有可用界面无需重建。不运行也能使用原版排版的文学提示与随机背景。

```powershell
uv run --no-project python tools/build_gui.py --game "D:\SteamLibrary\steamapps\common\Crusader Kings III\game"
```

</details>

<details>
<summary><strong>设置固定启动首图和随机加载背景</strong></summary>

1. 把图片放入 `assets/revise/`，可使用子目录。仅当该目录不存在时才读取 `assets/loading/`，两处图片不会混用。支持 PNG、JPEG、WebP、BMP 和 TIFF。
2. 如需固定启动首图，将它放在所用素材目录的顶层，命名为 `平家一门.png`，另备至少一张不同的图片供剧本和读档使用。没有指定首图时，启动和读档共用随机图库。
3. 运行以下命令。成功后，脚本会自动更新项目描述文件和指向本项目的启动器副本。

```powershell
uv run tools/build_screens.py
```

也可以用相对于素材目录的路径指定首图。每次重建都要带上这个参数：

```powershell
uv run tools/build_screens.py --first "月下一门.png"
```

图片按 EXIF 方向等比缩放到 3840 × 2160，必要时补黑边，输出 DXT1 DDS。首图和它的重复图不会进入随机图库，其余图片去重后等权抽取，可能连续出现同一张。没有可用随机图时，脚本以状态码 `2` 退出，保留上次成果。

恢复原版或其他 Mod 的加载背景，保留本地原图：

```powershell
uv run tools/build_screens.py --remove
```

如需私人封面，将 `thumbnail.png`（1024 × 1024）放在项目根目录，只在根目录的 `descriptor.mod` 中加入 `picture="thumbnail.png"`，再[同步本机配置](#开发与验证)。

</details>

<details>
<summary><strong>将本地音乐加入 CK3 原生播放器</strong></summary>

准备一个独立于项目的专辑目录，放入有权使用、可直接播放的 FLAC、MP3、WAV、OGG、M4A 等文件。脚本递归扫描整个目录，不按艺术家筛选，不下载音乐，也不解密 NCM。

```powershell
# 已完成快速安装：将示例路径换成实际音源目录
uv run tools/build.py "$HOME\Music\CK3-OST"

# 尚未注册到启动器：导入时一并创建 JoushaHissui.mod
uv run tools/build.py "$HOME\Music\CK3-OST" --install
```

可直接传入专辑目录，或在项目下新建 `.work/music-source.txt`，用 UTF-8 写入一行不带引号的绝对路径。该配置只留在本机。命令行目录优先，两者都没有时脚本会停止，不会扫描其他目录。

检查命令输出的 `Valid` 数量和 `.work/report.json` 中跳过的文件与警告。首次没有可用曲目时，播放器不会出现空专辑；状态码 `2` 也可能表示参数错误。

进入游戏后，在原生音乐播放器里勾选独立分类或单曲。音乐参与游戏自动选曲，允许事件打断；列表顺序不代表实际播放顺序。不会替换主菜单音乐。

**更新曲库时始终提供完整目录。** 重跑相同命令会复用未变的曲目。只要本次有有效曲目，脚本就按本次结果重建清单，移除缺失或损坏的旧曲目；全部无效时保留上次成果。源文件不会被修改。

- 每个文件取第一条音轨。OGG Vorbis 直接复制，其他容器中的 Vorbis 只换封装，其余用 FFmpeg `libvorbis -q:a 6` 转码。不主动调整采样率、声道或增益。
- 曲名优先取 `title`，否则取去掉「艺术家 - 」前缀的文件名。按盘号、曲号和相对文件名自然排序。缺少盘号时，参考 [PCCG-02079 双碟曲目表](https://vgmdb.net/album/115421) 识别第二碟的 13 首曲目。
- 采样率、声道数与解码 PCM 相同的文件只保留一份。同名不同音频会提示复核。解码失败、静音、格式不符或时长相差超过 0.25 秒会跳过；过短、过长或音量异常的曲目会提示试听。
- `.work/tracks.json` 保存探测结果、散列与音量。请勿手改此文件、`music/heike2021/` 或生成的 `heike2021_*.txt`、`heike2021_l_*.yml`。

</details>

> [!IMPORTANT]
> 仓库不附带原声带、截图或封面。请只使用有权使用的本地素材，不要把这些文件随项目打包或上传创意工坊。`.gitignore` 不能阻止启动器上传文件。

## 兼容与排错

若还启用了整体替换音乐或加载图库的 Mod，先检查播放集顺序。

| 现象 | 优先检查 |
| --- | --- |
| 启动器找不到 Mod | 检查外部文件是否叫 `JoushaHissui.mod`，而非 `.mod.txt`。项目移动后要更新 `path`；脚本不会覆盖指向其他目录的同名文件。 |
| 找不到开启决议 | 确认播放集已启用、玩家角色有宗族。若同宗已开卷，决议会变成「回顾一门兴亡」。 |
| 背景空白或不轮换 | 没有自备图库时，检查两个描述文件中的 `replace_path`。有图库时，确认随机池未空，固定首图没有与其他 Mod 的 `gui/preload/frontend_loadingscreen.gui` 冲突。 |
| 文学提示被覆盖 | 检查其他 Mod 是否替换了 `LOADING_TIP_*` 或 `gui/frontend_loadingscreen_savegame.gui`。 |
| 播放器没有新分类 | 先看导入报告是否有有效曲目，再检查加载顺序和其他 Mod 对音乐定义、分类的覆盖。 |

**卸载**：从播放集移除本 Mod，移走「文档」下的外部 `JoushaHissui.mod`。无需修改游戏安装目录。

## 开发与验证

[贡献指南](CONTRIBUTING.md) · [测试命令](CONTRIBUTING.md#checks) · [本机 Git 隐私检查](CONTRIBUTING.md#local-git-privacy-checks)

<details>
<summary><strong>项目结构、本机同步与打包</strong></summary>

**本机游玩和发行共用一个项目。** 玩法文件直接在当前目录修改。版本号、名称、标签和兼容的 CK3 版本只改 [distribution/descriptor.mod](distribution/descriptor.mod)。关闭游戏和启动器后运行：

```powershell
uv run --no-project python tools/build_release.py --sync-local
```

这条命令同步本机描述文件、Windows 启动器注册和版本徽章，再在 `dist/` 生成干净的 ZIP，不处理素材或存档。只想打包时去掉 `--sync-local`。分享前须核对内容和授权，不要发布工作目录或私有 Git 历史。

| 要调整的内容 | 入口 |
| --- | --- |
| 决议与叙事 | [开启和回顾](common/decisions/heike_decisions.txt) · [事件与选项](events/heike_chronicle.txt) · [简中文本](localization/simp_chinese/heike_chronicle_l_simp_chinese.yml) |
| 宗族统计 | [年度与战争事件](common/on_action/heike_chronicle.txt) · [领地清点](common/scripted_effects/heike_census.txt) · [篇章推进](common/scripted_effects/heike_chronicle.txt) |
| 结局平衡 | [数值阈值](common/script_values/heike_values.txt) · [结局条件](common/scripted_triggers/heike_outcomes.txt) |
| 文学与视听 | [引文档案](sources/) · [提示生成](tools/build_tips.py) · [加载背景](tools/build_screens.py) · [音乐导入](tools/build.py) |

</details>

<details>
<summary><strong>重新生成三语提示与运行测试</strong></summary>

引文的影印图号对应数字馆藏图像，不是书内印刷页码。对照底本后才能设置 `verified: true`。生成脚本会拒绝重复或未核验的条目，但不能代替人工校勘。

```powershell
# 更新引文后重新生成三语加载提示
uv run --no-project python tools/build_tips.py

# 检查结局、界面、打包、背景和音乐导入
uv run --no-project python tests/test_chronicle.py
uv run --no-project python tests/test_gui.py
uv run --no-project python tests/test_release.py
uv run tests/test_screens.py
uv run --no-project --with ffmpeg-binaries==1.1.0 python tests/test_build.py
```

结局测试读取实际触发器，不模拟游戏引擎。背景和音乐测试使用临时目录，不会将测试素材安装到游戏中。

</details>

<details>
<summary><strong>游戏内检查清单与日志查询</strong></summary>

先用只启用本 Mod 的播放集和独立测试存档，再分别搭配日常播放集、东方王朝或 Shogunate 复测。

- [ ] 开卷、另存、读档、同宗继位后，起始日期一致。反复回顾不增加年度计数。中止再开卷不继承旧危机。
- [ ] 分别检查暂时兵损、失都与收复、分裂、全失地但仍可操作、复兴和长期稳定。绝嗣后不弹出政治结局。
- [ ] 检查启动首图、读档随机图、加载提示和进度条。切换简中、日语、英语后按游戏提示重启核对。
- [ ] 在原生播放器中核对分类、曲数、曲名和顺序，试听首尾曲，测试暂停、切歌、自动播放和分类开关。

退出后检查本轮 `error.log`：

```powershell
$ck3 = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Paradox Interactive\Crusader Kings III'
Select-String -LiteralPath "$ck3\logs\error.log" -Pattern 'heike|JoushaHissui|LOADING_TIP|loading_screens|music_player_categories|music/in_game|\.ogg|FMOD'
```

</details>

## 许可与致谢

可独立使用的原创 Python 工具与测试采用 [MIT](LICENSES/MIT.txt) 许可，原创指南和徽章采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt) 许可。**这两份许可不适用于整个 Mod**，也不涵盖玩法脚本、文学译文或第三方素材。署名和复用条件见[许可协议](LICENSE.md)。

本项目为非官方、非商业 Mod，与 Paradox Interactive 无隶属关系，未获其背书。 [第三方声明](THIRD_PARTY_NOTICES.md) · [更新记录](CHANGELOG.md)

---

<p align="center"><em>琵琶再响时，我也成了故事里的先人。</em></p>
