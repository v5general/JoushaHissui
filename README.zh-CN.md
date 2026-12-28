<h1 align="center">盛者必衰 · Josha Hissui</h1>

<p align="center">
  <em>Jōsha Hissui — The Impermanence of All Things</em><br>
  以《平家物语》为灵感，记录你在《十字军之王 III》中的一门兴亡。
</p>

<p align="center"><a href="README.md">English</a> &nbsp;·&nbsp; <strong>简体中文</strong> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a></p>

<p align="center">
  <a href="distribution/descriptor.mod"><img src="docs/badges/version.svg" alt="模组版本"></a>
  <a href="#快速安装"><img src="docs/badges/ck3.svg" alt="支持的 CK3 版本"></a>
  <a href="#五种结局"><img src="docs/badges/endings.svg" alt="5 种结局"></a>
  <a href="#文学与视听"><img src="docs/badges/passages.svg" alt="60 则摘句"></a>
</p>

<p align="center"><a href="#快速安装">快速安装</a> &nbsp;·&nbsp; <a href="#宗族兴亡录">宗族兴亡录</a> &nbsp;·&nbsp; <a href="#五种结局">五种结局</a> &nbsp;·&nbsp; <a href="#文学与视听">文学与视听</a> &nbsp;·&nbsp; <a href="#兼容与排错">兼容与排错</a> &nbsp;·&nbsp; <a href="#开发与验证">开发与验证</a> &nbsp;·&nbsp; <a href="LICENSE.md">许可协议</a></p>

---

> 来客将琵琶横在膝上，问我想听哪一代先人的事。我把一张白纸放在他面前。

祖父打下的王国传到第三代，王冠旁落，故都也已易主。可海峡对岸的两个分家还各自握着一片领地。此时合卷，还是让下一代把故都夺回来？

这部**宗族兴亡录**从你开卷的那一天写起。你可以从任意有宗族的角色开始，不限地图、文化或历史家族。琵琶法师只记录发生过的事，不会为了应验书名，替你安排一场败仗。

## 快速安装

**只玩宗族挑战、阅读加载提示，不需要 Python、音乐或图片。** 以下为 Windows 本地安装步骤，游戏版本以 CK3 1.21.2 为准。

1. 关闭游戏和 Paradox Launcher。将干净发行包解压到固定位置，例如 `C:\Mods\JoushaHissui`。包含 `common/` 和 `events/` 的目录就是 Mod 根目录。
2. 发行包已带有使用原版背景的 `descriptor.mod`。**仅在首次从源码安装时**，把 [distribution/descriptor.mod](distribution/descriptor.mod) 复制到项目根目录，文件名仍为 `descriptor.mod`。不要覆盖已有的本地配置。
3. 将根目录的 `descriptor.mod` 复制到 Windows「文档」下的 `Paradox Interactive\Crusader Kings III\mod` 目录，副本改名为 `JoushaHissui.mod`。
4. 在**副本**末尾另起一行写入实际项目路径，使用正斜杠。例如：

   ```text
   path="C:/Mods/JoushaHissui"
   ```

5. 打开启动器，在「所有已安装 Mod」中找到 **盛者必衰 | Josha Hissui**，加入当前播放集并启用。进入游戏，打开 **决议 → 开启盛者必衰 → 请琵琶法师入座**。

看到「琵琶初响」就表示兴亡录已开卷。英文界面的开启决议叫 **Begin Josha Hissui**。只想阅读加载提示，可以跳过游戏内决议。

**继续旧存档？** 保留原来的安装目录、注册文件名、素材和播放集顺序。不要用干净发行包覆盖私人版，也不要同时启用两份。事件 ID 与宗族变量不变。更名前保存的旧档可能提示缺少旧文件名；请先核对启用的 Mod，进入游戏后回顾一门兴亡，确认无误再另存新档。

## 宗族兴亡录

### 一部兴亡录，记谁的故事？

记录跟着**整个宗族**走，包括分家。继承人只剩一个伯爵领时，远亲手里的王国仍算一门的基业。同宗继位会接着写；换到别的宗族，旧记录不会跟过去。多人同宗共用一卷，任何一位同宗玩家都能为它收笔。

| 篇章 | 游戏中发生了什么 |
| --- | --- |
| 琵琶初响 | 记下开卷日期、辖郡、领主、最高头衔等级、核心兵力和宗族威望等级。 |
| 荣华之极 | 宗族达到鼎盛，记下这一年的实力、主位与故都。开卷时已足够强盛也能直接进入此章。 |
| 无常之兆 | 主君离世、同宗争位、兵败或失地等变故第一次出现。从此，后人都与变故前的鼎盛时期相比。 |
| 一门离都 | 连续两次年度清点发现故都已不归本族统治。日后若能收复，卷中会同时留下离都和归来的记录。 |

### 何时收笔？

随时打开 **决议 → 回顾一门兴亡**，无需花费，也没有冷却时间。

- **看家业**：在首页对照起始、鼎盛和当下的实力，查看故都、鼎盛主位、最大辖区和失地比例。
- **看转机**：进入「变故与结局」，查看发生过的危机、故都归属和各条结局已连续满足的年数。回顾会刷新现状，但多点几次不会多算一年。
- **续写或结算**：满足条件后，可以选「就以此为终章」，也可以合卷继续玩。局势变了，可选结局也会变。结算只结束这部兴亡录，不会结束游戏。
- **另起一卷**：在回顾首页选择「中止这部兴亡录」并确认，不判结局。下次开启时，从当时的家业重新记起。

<details>
<summary>规则详解：领地怎么算？什么才算鼎盛、失都和重大危机？</summary>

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
<summary>展开查看全部结局名称与达成条件（含剧透）</summary>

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

### 军记物语选读

进入剧本或读取存档时，加载画面会显示一则军记文学摘句，附书名和卷章。启动初始化页不显示摘句。切换游戏语言即可阅读日文原文、简中或英文译文。

选文来自[《保元物语》](sources/hogen.json)（15 则）、[《平治物语》](sources/heiji.json)（15 则）和[《平家物语》](sources/heike.json)（30 则），共 60 则，分配到游戏的 151 个加载提示位。兴亡录中的事件则是为玩家宗族创作的故事。

底本为丸冈桂、松下大三郎共编的[《國文大觀》第八卷](https://dl.ndl.go.jp/pid/991360)（板仓屋书房，1904 年）。引文档案保留卷章、影印图号、原文、译文与核验标记。[查看馆藏与公版标记](https://dl.ndl.go.jp/api/iiif/991360/manifest.json)。

### 自定义背景与音乐（可选）

以下操作需要 [uv](https://docs.astral.sh/uv/getting-started/installation/)。关闭游戏与启动器，在项目根目录打开 PowerShell。首次运行时，uv 会为脚本准备 Python 3.11+ 和相应依赖。

**可选：右下角文学提示与固定首图。** 将下方路径换成自己 CK3 安装目录下包含 `gui/` 的 `game` 文件夹。在首次设置固定首图前或 CK3 更新后运行。脚本只读取游戏原文件，在本地生成界面。已有可用界面无需重建。不运行也能使用原版排版的文学提示与随机背景。

```powershell
uv run --no-project python tools/build_gui.py --game "D:\SteamLibrary\steamapps\common\Crusader Kings III\game"
```

<details>
<summary>设置固定启动首图和随机加载背景</summary>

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
<summary>将本地音乐加入 CK3 原生播放器</summary>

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
- `.work/tracks.json` 保存探测结果、散列与音量。请勿手改 `.work/`、`music/heike2021/` 或生成的 `heike2021_*.txt`、`heike2021_l_*.yml`。

</details>

> [!IMPORTANT]
> 仓库不附带原声带、截图或封面。请只使用有权使用的本地素材，不要把这些文件随项目打包或上传创意工坊。`.gitignore` 不能阻止启动器上传文件。

## 兼容与排错

不依赖东方王朝或 Shogunate。与其中之一搭配时，将 **盛者必衰放在它下方**，让本 Mod 后加载。其他整体替换音乐或加载图库的 Mod 也要注意加载顺序。

| 现象 | 优先检查 |
| --- | --- |
| 启动器找不到 Mod | 检查外部文件是否叫 `JoushaHissui.mod`，而非 `.mod.txt`。项目移动后要更新 `path`；脚本不会覆盖指向其他目录的同名文件。 |
| 找不到开启决议 | 确认播放集已启用、玩家角色有宗族。若同宗已开卷，决议会变成「回顾一门兴亡」。 |
| 背景空白或不轮换 | 没有自备图库时，检查两个描述文件中的 `replace_path`。有图库时，确认随机池未空，固定首图没有与其他 Mod 的 `gui/preload/frontend_loadingscreen.gui` 冲突。 |
| 文学提示被覆盖 | 检查其他 Mod 是否替换了 `LOADING_TIP_*` 或 `gui/frontend_loadingscreen_savegame.gui`。 |
| 播放器没有新分类 | 先看导入报告是否有有效曲目，再检查加载顺序和其他 Mod 对音乐定义、分类的覆盖。 |

**卸载**：从播放集移除本 Mod，移走「文档」下的外部 `JoushaHissui.mod`。无需修改游戏安装目录。

## 开发与验证

可独立使用的原创 Python 工具与测试采用 [MIT](LICENSES/MIT.txt) 许可，原创指南和徽章采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt) 许可。**这两份许可不适用于整个 Mod**，也不涵盖玩法脚本、文学译文或第三方素材。署名和复用条件见[许可协议](LICENSE.md)。

本项目为非官方、非商业 Mod，与 Paradox Interactive 无隶属关系，未获其背书。[第三方声明](THIRD_PARTY_NOTICES.md) · [贡献指南](CONTRIBUTING.md) · [更新记录](CHANGELOG.md)

**本机游玩和发行共用一个项目。** 玩法文件直接在当前目录修改。版本号、名称、标签和兼容的 CK3 版本只改 [distribution/descriptor.mod](distribution/descriptor.mod)。关闭游戏和启动器后运行：

```powershell
uv run --no-project python tools/build_release.py --sync-local
```

这条命令同步本机描述文件、Windows 启动器注册和版本徽章，再在 `dist/` 生成干净的 ZIP，不处理素材或存档。只想打包时去掉 `--sync-local`。分享前须核对内容和授权，不要发布工作目录或私有 Git 历史。

提交标题与正文、标签注释、GitHub Release 标题与发布说明统一使用英文。版本标签采用 `vMAJOR.MINOR.PATCH` 格式。玩家指南和游戏内文本继续维护英、中、日三语版本。

| 要调整的内容 | 入口 |
| --- | --- |
| 决议与叙事 | [开启和回顾](common/decisions/heike_decisions.txt) · [事件与选项](events/heike_chronicle.txt) · [简中文本](localization/simp_chinese/heike_chronicle_l_simp_chinese.yml) |
| 宗族统计 | [年度与战争事件](common/on_action/heike_chronicle.txt) · [领地清点](common/scripted_effects/heike_census.txt) · [篇章推进](common/scripted_effects/heike_chronicle.txt) |
| 结局平衡 | [数值阈值](common/script_values/heike_values.txt) · [结局条件](common/scripted_triggers/heike_outcomes.txt) |
| 文学与视听 | [引文档案](sources/) · [提示生成](tools/build_tips.py) · [加载背景](tools/build_screens.py) · [音乐导入](tools/build.py) |

<details>
<summary>重新生成三语提示、运行离线测试</summary>

引文的影印图号对应数字馆藏图像，不是书内印刷页码。对照底本后才能设置 `verified: true`。生成脚本会拒绝重复或未核验的条目，但不能代替人工校勘。

```powershell
# 更新引文后重新生成三语加载提示
uv run --no-project python tools/build_tips.py

# 分别检查结局边界、背景生成与移除、音频导入
uv run --no-project python tests/test_chronicle.py
uv run tests/test_screens.py
uv run --no-project --with ffmpeg-binaries==1.1.0 python tests/test_build.py
```

结局测试读取实际触发器，不模拟游戏引擎。背景和音乐测试使用临时目录，不会将测试素材安装到游戏中。

</details>

<details>
<summary>游戏内检查清单与日志查询</summary>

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
