<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/cover-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/cover-light.svg">
  <img alt="ExcelBomb — 让表格工作，更顺手。" src="docs/assets/cover-light.svg" width="1200">
</picture>

<p align="center">
  <a href="https://github.com/SEU-Peter/ExcelBomb/releases/latest"><img src="https://img.shields.io/github/v/release/SEU-Peter/ExcelBomb?style=flat&amp;label=release&amp;labelColor=343e36&amp;color=188451" alt="最新版本"></a>
  <a href="https://github.com/SEU-Peter/ExcelBomb/actions/workflows/checks.yml"><img src="https://img.shields.io/github/actions/workflow/status/SEU-Peter/ExcelBomb/checks.yml?branch=main&amp;style=flat&amp;label=checks&amp;labelColor=343e36" alt="仓库自动检查状态"></a>
  <a href="https://github.com/SEU-Peter/ExcelBomb/stargazers"><img src="https://img.shields.io/github/stars/SEU-Peter/ExcelBomb?style=flat&amp;logo=github&amp;label=Stars&amp;labelColor=343e36&amp;color=8a7450" alt="GitHub Stars"></a>
  <a href="https://github.com/SEU-Peter/ExcelBomb/commits/main/"><img src="https://img.shields.io/github/last-commit/SEU-Peter/ExcelBomb/main?style=flat&amp;label=last%20commit&amp;labelColor=343e36&amp;color=6c8565" alt="最近提交时间"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-647f60?style=flat&amp;labelColor=343e36" alt="欢迎贡献"></a>
</p>

<p align="center">
  <strong>拆表 · 合表 · Lookup</strong> · 浏览器本机处理 · 在线与离线
</p>
<p align="center">
  <a href="https://seu-peter.github.io/ExcelBomb/"><img src="docs/assets/icons/open.svg" width="16" height="16" alt=""> <strong>在线使用</strong></a> ·
  <a href="https://seu-peter.github.io/ExcelBomb/ExcelBomb.html">离线单文件</a> ·
  <a href="https://github.com/SEU-Peter/ExcelBomb/releases"><img src="docs/assets/icons/download.svg" width="16" height="16" alt=""> 下载客户端</a> ·
  <a href="docs/usage.md">使用指南</a> ·
  <a href="CHANGELOG.md">更新记录</a>
</p>

ExcelBomb 是一个在浏览器中处理数据的 Excel 工作台。把一张表拆成多份，把多份表按字段合在一起，或用参照表补回需要的信息。无需安装 Office，支持读取 `.xlsx`、`.xls`、`.csv`，统一导出 `.xlsx`。

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/assets/guide-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/assets/guide-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/guide-dark.svg">
  <img alt="拆表：一份表按字段分成多份 Excel 或 ZIP；合表：多份表按表头对齐为一份；Lookup：主表与参照表关联，补回指定字段，未匹配保持空白。" src="docs/assets/guide-light.svg" width="1200">
</picture>

## 开始使用

1. 打开 **[在线工作台](https://seu-peter.github.io/ExcelBomb/)**，或下载 [离线单文件](https://seu-peter.github.io/ExcelBomb/ExcelBomb.html) 后用现代浏览器打开。
2. 选择拆表、合表或 Lookup，导入文件；也可以先点“试试示例”。
3. 设置字段并预览核对，确认后下载 Excel 或 ZIP，原文件不会被覆盖。

> 网页、离线文件和本地服务都在当前浏览器内读取与处理表格，不上传表格内容。数据在内存中，刷新或关闭页面后清空，请及时下载结果。

## 三种操作

| 功能 | 可以完成的工作 | 关键细节 |
| --- | --- | --- |
| **拆表** | 按指定字段分组，生成多份 Excel 并打包 ZIP | 连续展示全部分组，支持搜索、改名、合并和撤销；文件名如 `一室-23.xlsx` |
| **合表** | 多份表按字段名称对齐，合并后预览导出 | 批量或逐个设置行号，保留 XLSX 原表格式，整理重复表头和备注 |
| **Lookup** | 按匹配字段补回一列或多列信息 | 保留补零编号，核对重复值，未匹配返回单元格保持真正空白 |

合表按第一份文件保留标题、表头与列宽，各明细行沿用自身样式。可查看清理明细并选择是否重新汇总；相同业务记录不会被当作重复数据删除。图片、图表、宏及跨表公式不复制，旧 XLS 保留格式需先转为 XLSX。详细操作与容量限制见 [使用指南](docs/usage.md)。

## 下载与版本

| 入口 / 平台 | 当前版本 | 获取方式 |
| --- | --- | --- |
| 网页与现代浏览器离线 HTML | **v1.1.5** | [在线使用](https://seu-peter.github.io/ExcelBomb/) · [离线文件](https://seu-peter.github.io/ExcelBomb/ExcelBomb.html) |
| Windows 7 SP1 · 32 位 | **v1.1.5** | [x86 ZIP](https://github.com/SEU-Peter/ExcelBomb/releases/download/v1.1.5/ExcelBomb-Win7-x86-1.1.5.zip) |
| Windows 7 SP1 · 32 / 64 位 | **v1.1.5** | [通用 ZIP](https://github.com/SEU-Peter/ExcelBomb/releases/download/v1.1.5/ExcelBomb-Win7-1.1.5.zip) |
| macOS 使用包 | **v1.1.3** | [macOS ZIP](https://github.com/SEU-Peter/ExcelBomb/releases/download/v1.1.3/ExcelBomb-macOS-1.1.3.zip) |

**macOS 安装包仍为 v1.1.3，不包含 v1.1.5 的合表更新。** Mac 用户可使用最新在线版或离线 HTML。Release 的 Assets 是使用包，GitHub 自动生成的 Source code 是开发源码。

Win7 包完整解压后，双击顶层的 `01-Install-ExcelBomb.exe`；`00-Start-Here.html` 提供图文安装说明。安装、免安装、自启、卸载与校验步骤见 [使用指南](docs/usage.md#下载与启动)。

> **Win7 验证边界：** 已完成构建、静态检查和现代浏览器内的兼容路径测试，尚未在真实 Win7 / IE11 机器上验证。目标为 Win7 SP1 与 IE11 标准模式，不支持 IE8 / IE9 / IE10。详见 [兼容性说明](docs/compatibility.md)。

## 数据与使用边界

- 输入文件保持原样，输出通过浏览器另存，不覆盖原文件。
- 现代版单文件上限 30 MB，Win7 版 10 MB；其他容量限制见 [容量与数据说明](docs/usage.md#容量与数据说明)。
- 以实际非空行和有效列识别容量，跳过纯格式和外围空白区域，保留有效的 `0`、`false` 与原始行号。
- 公式通常使用文件已有的缓存结果，不执行通用 Excel 公式重算。重要结果应与原表核对。
- 涉密材料应在符合要求的本地环境处理；反馈、截图和测试样例不要包含真实业务数据。

## 文档与开发

| 文档 | 内容 |
| --- | --- |
| [使用指南](docs/usage.md) | 安装、三种操作、原格式合表、容量和数据限制 |
| [兼容性说明](docs/compatibility.md) | 运行条件、各平台版本和实际验证边界 |
| [开发与测试](DEVELOPMENT.md) | 源码运行、Worker、离线构建与测试 |
| [贡献指南](CONTRIBUTING.md) | 分支、提交、检查与发布约定 |
| [安全说明](SECURITY.md) | 敏感文件与问题反馈 |
| [更新记录](CHANGELOG.md) | 版本索引和历次发布说明 |

从源码预览：

```sh
git clone https://github.com/SEU-Peter/ExcelBomb.git
cd ExcelBomb
python3 site/scripts/local_server.py --serve
```

打开 <http://127.0.0.1:8769/>。修改网页功能后，在 `site/` 运行 `npm run build:offline` 与 `npm test`，详细流程见 [开发与测试](DEVELOPMENT.md)。

## 授权与作者

© 2026 万晔 · Designed by **Wan Ye** · [All in WAN 工具集](https://github.com/SEU-Peter/All-in-WAN)

项目自身尚未声明开源许可证。SheetJS、JSZip、字体及兼容组件遵循各自许可证，见 [第三方资源授权](site/dist/vendor/licenses)。文档图标使用 [Lucide](https://github.com/lucide-icons/lucide)，原始授权见 [Lucide 许可证](docs/assets/licenses/Lucide.txt)。All in WAN 仓库目前为私有，访问需要相应账号权限。
