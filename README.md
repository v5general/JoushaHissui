# 盛者必衰 / The Impermanence of All Things

CK3 1.21.2 (Florin) 本地个人音乐 Mod。中文及日文名为「盛者必衰」。启动器使用一个固定名称；游戏内按语言显示「平家物语 — 盛者必衰」「平家物語 — 盛者必衰」或「The Heike Story — The Impermanence of All Things」。不含原声带，不上传创意工坊、不打包或公开音频。`.gitignore` 不能阻止启动器上传。

## 导入与启用

关闭游戏和启动器，在此目录打开 PowerShell。需要 `uv`，首次运行会为脚本准备 Python 3.11+ 和独立的 FFmpeg、FFprobe 工具，**不会联网获取音乐**。音源与项目分开放。用只含本专辑的目录，脚本递归处理其中所有支持的音频，不按艺术家筛选。

```powershell
# 默认扫描 C:\Music\CK3-OST，并创建外部描述文件
uv run build.py --install
# 或使用单独的、可直接播放的原声带目录（将路径换成实际目录）
uv run build.py 'C:\Music\ExampleAlbum' --install
```

只提供会员 NCM 时，扫描结果逐项写入 `.work/report.json`，不会解密、改名或假装导入。请使用有权用于个人游戏、可独立播放的 FLAC、MP3、WAV、OGG、M4A 等版本。优先选无损源。首次没有有效输入时只生成描述符、分类译名和注释文件，**不会在播放器中显示空专辑**。退出码 2 表示没有可用曲目或命令参数错误，0 表示至少一首可用，仍应检查跳过列表和警告。

`--install` 将 `heike_music.mod` 写入 Windows「文档」下 `Paradox Interactive\Crusader Kings III\mod`，通过绝对路径指向本项目。移动项目时先移走原来指向旧位置的同名外部描述文件。启动器 → 所有已安装 Mod → 将「盛者必衰」加入使用的播放集并启用。脚本不改播放集、数据库、存档或安装目录。**和 Shogunate 共用时，本 Mod 放在它下面（后加载）**，它会用 `replace_path` 替换音乐定义和分类。其他整体替换音乐目录的 Mod 同理。东方王朝、DLC 不需要作为依赖。

## 增量更新

向同一个源目录添加曲目后重跑相同命令，路径不变可以省略 `--install`。改用另一个目录时必须提供完整曲库，不是追加单个目录。每次至少一首有效时按本次有效文件重建专用清单，缺失或损坏的旧曲目将从生成结果移除；全部无效时保留上次成果。请勿手改 `music/heike2021/`、`heike2021_*.txt`、`heike2021_l_*.yml` 及 `.work/`。脚本不修改源文件。临时音频在项目外的同盘临时目录，用完自动清理。

- 每个文件取第一条音轨。OGG Vorbis 原样复制，其他容器内的 Vorbis 仅换封装，其余 FFmpeg `libvorbis -q:a 6`，不指定新采样率、声道或增益。保留可映射的标签；`.work/tracks.json` 另存源与输出探测结果、散列和音量。内嵌图片不作为音轨导入。
- 曲名优先用 `title`，否则用文件名去掉 `艺术家 - `；不翻译。显示时转义引号并将 CK3 控制符转为全角。按 `disc`、`track` 数字及相对文件名自然排序；缺盘号时按 [PCCG-02079 双碟曲目表](https://vgmdb.net/album/115421) 匹配第二碟的 13 首，其余按第一碟排序，不改源文件。缺曲号排在该盘已编号曲目之后。无标签时可在可播放副本上补标签或使用 `01`、`02` 文件名前缀。
- 源和成品散列均未变化时复用。相同采样率、声道数及解码 PCM 的文件只保留排序扫描时的第一份；同名不同音频提示复核，不做听感识别。解码失败、静音、格式不符、时长相差超过 0.25 秒等跳过。少于 5 秒、超过 20 分钟、均值低于 −45 dB 或峰值达到 −0.1 dB 时提示试听，不自动调音。

## 游戏内验收

1. 导入后核对 `Valid` 和报告。用仅启用本 Mod 的播放集进入一局，打开原生音乐播放器。核对独立类别、曲数、顺序与曲名；切换简中、日、英语言后按游戏提示重启核对。
2. 点击首曲与末曲，试听开头和结尾，暂停、继续、下一首；切换单曲及整类复选框。暂时关闭其他类别，将音乐密度调至「激烈」，让数首自然播放，再禁用本类、启用其他类别并切歌。完成后恢复个人设置。
3. `mood = yes` 参与原生自动选曲，允许事件打断。1.21.2 本机 GUI 没有单列随机按钮；分类顺序不是强制播放顺序。没有新增 GUI、主菜单音乐或地区触发条件。
4. 分别用日常播放集、东方王朝或 Shogunate 重试，不要把互不兼容的大型转换 Mod 强行合用。退出后检查本轮日志：

```powershell
$ck3 = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Paradox Interactive\Crusader Kings III'
Select-String -LiteralPath "$ck3\logs\error.log" -Pattern 'heike2021|heike_music|music_player_categories|music/in_game|\.ogg|FMOD'
```

若类别缺失，检查是否有有效音源、播放集与加载顺序。卸载只需从播放集移除并移走外部 `heike_music.mod`。离线音频管线回归测试：`uv run --no-project --with ffmpeg-binaries==1.1.0 python test_build.py`。仅在临时目录使用测试信号，不安装测试音频。
