# 飞书搜表情

在飞书桌面端点一下聊天输入框，按快捷键搜图。左键点图粘贴，右键复制，确认后自行发送。

[下载最新版本](https://github.com/GUGUJIANGyes/feishu-stickers-updates/releases/latest)

- Windows 10 / 11 x64 请运行 `Feishu-Stickers-Windows-x64.exe`，使用 Ctrl + Alt + B。
- macOS 11 及以上的 Apple 芯片与 Intel 机型请运行 `Feishu-Stickers-macOS-Universal.pkg`，或从 Mac Direct 压缩包安装。打开“飞书搜表情”，点击“开启自动粘贴”，允许辅助功能后，从飞书输入框按 ⌘ + ⌥ + B。升级后若仍提示未授权，重新添加“应用程序”里的新版并重启。
- Mac 程序使用本地临时签名，未获 Apple 开发者签名和公证。安装前请确认来源。1.1 及更早版本需手动升级一次。

## 搜索表情

从 1.5 版起，Windows 和 Mac 默认开启「仅新梗 ✓」。客户端根据图源标题、标签、已知模板和图片地址筛选，只展示有 2020 年起新梗线索的结果。最近上传的老模板也会被过滤。结果属于估计，无法逐张验证首次出现的时间。

内置 19,161 条索引，其中 1,131 条符合默认筛选，联网搜索另计。点击筛选行右侧的「仅新梗 ✓」切换到「含未知」，可查看年代不明的图，包括搜狗表情和经典来源。再次点击或重启恢复默认。已识别的旧模板在两种模式下均排除。收藏和最近使用保留原图。

可搜“奶龙”“猫猫无语”“好想下班啊”等口语和组合词。无需登录微信。网络状况和第三方服务会影响实际显示数量。

新增 [趣图索引](https://github.com/9Ashwin/sticker-ext) 和 [萌芽表情包](https://github.com/shumengya/meme-api)。安装包收录检索信息和链接，原图按需读取。萌芽素材采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可，须署名、非商业性使用、相同方式共享。

## 更新和数据

1.2 版起，客户端在启动时及运行期间每隔 24 小时检查更新。图库增量按地址去重，最新可用数据保存在本机。1.3 版起可在主窗口右上角检查更新。下载并校验后，Windows 可直接确认安装并重启，Mac 可打开系统安装器。

本仓库只存放更新清单、公开图库索引和刷新脚本。安装包在 Releases 中发布。更新检查访问 GitHub，在线搜索会向第三方图源提交搜索词，下载图片会访问对应的图片服务器。收藏与最近使用仅保存在本机，不上传本仓库。

图库内容来自 [皮蛋表情包](https://pdan.com.cn/)、[MemeCub](https://memecub.com/zh/guides)、[MemeBako](https://memebako.com/) 和 [Capoo Gallery](https://cst-cat.github.io/capoo-gallery/)，使用 [Capoo Vault](https://github.com/CST-Cat/capoo-vault) 标注。新增索引自动刷新皮蛋近期发布的图片，未收录全部网络图片。第三方图片的权利归各自权利人所有。本工具为独立开发，与飞书官方无隶属关系。

1.2.0 及更早的本地版本请从新版发布页手动升级一次，以启用当前更新地址。

在右上角点“外观”可选择松绿、靛蓝、莓果、琥珀，自定义主题色或切换深色背景。配色保存在当前设备。
