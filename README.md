# DeepSeek Harness 插件包

给想在 DSH 里接续旧对话、记住项目进度、用流程图和看板汇报工作的人。按 Windows x64 桌面版 0.3.0-rc.1 整理。共 23 项，含 11 个 Very12345 维护的版本和 12 个其他来源的插件。各插件归原作者所有，许可见对应仓库。

**第一次用？建议先装推荐组合。** 只要把本页链接发给朋友，无需传个人配置目录。

## 用 Quick Setup 安装

1. 在 DSH 插件管理中从 GitHub 安装 [Quick Setup 0.4.0](https://github.com/MR1ZK/dsh-quick-setup/tree/04ebf0582e4add4c71a959e4020381e38980b446)。也可以把下面这句发给 DSH。

   > 请使用插件管理工具安装 github:MR1ZK/dsh-quick-setup#04ebf0582e4add4c71a959e4020381e38980b446 ，只安装这一个插件，遇到构建授权先问我。

2. 重启 DSH，打开 **设置 → 快速安装**。下载下面选定的文件，保留原文件名，压缩包不用解压。
3. **选择文件 → 检查兼容性 → 安装选中的插件**。每次选一个文件。跳过已安装或不兼容的项目。安装需要联网，检查插件权限后再批准构建。

组合 | 下载 | 内容
---|---|---
⭐ 推荐 · 10 项 | ① [recommended.dshpack.tgz](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/recommended.dshpack.tgz) <br>② [recommended.plugins.txt](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/recommended.plugins.txt) | ① 技能管理、对话导入、导入压缩、跨会话协作 <br>② 市场、记忆、上下文、流程图、任务看板、搜索
轻量 · 3 项 | [lite.dshpack.tgz](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/lite.dshpack.tgz) | 技能管理、对话导入、导入压缩
开发 · 6 项 | [developer.dshpack.tgz](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/developer.dshpack.tgz) | 轻量版加 Git Bash、SSH 工作区、跨会话协作
Very12345 全集 · 11 项 | [full.dshpack.tgz](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/full.dshpack.tgz) | 仅下方 Very12345 维护的版本，含电脑操作、归档删除等，请按需勾选

各组合有重叠，任选一种即可。想要更完整的环境，可以选 **全集 + 推荐的第②份**，再按需加下面的扩展。

## 模型与工具接入（可选）

- **WorkBuddy 和 Codex 子智能体** · 导入 [models.plugins.txt](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/models.plugins.txt)，按需勾选。Codex 是子智能体，安装后不一定出现在主模型下拉框。
- **Our Free Model 3.1.0** · 在 DSH 里发送下方这句话。Quick Setup 的文本清单从 npm 获取插件，这个版本单独走 GitHub，以免装到同名旧版。
  
  > 请使用插件管理工具安装 github:Ebony-Vinyl/dsh-our-free-model#6361c6276b9658ae59b8d41f8077d1fdfe62094e ，核对版本为 3.1.0，暂不配置任何凭据。

- **余额查询** · 安装 Our Free Model 后再导入 [balance.plugins.txt](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/balance.plugins.txt)。
- **浏览器与 B 站扩展** · [extras.plugins.txt](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/extras.plugins.txt)，按需选择。浏览器控制需要额外组件。

这里分享的是插件代码或安装来源。模型权重、登录状态、密钥、聊天记录和个人设置均不随包分发。请自行登录，使用第三方模型渠道前确认数据去向。

插件 | 版本 | 来源
---|---|---
WorkBuddy 接入 | 5.39.0 | [dsh-connect-workbuddy](https://github.com/dingminhua/dsh-connect-workbuddy)
Codex 子智能体 | 0.3.0-rc.1 | [@deepseek-ai/dsh-subagent-codex](https://github.com/deepseek-ai/deepseek-harness)
Our Free Model · 第三方模型渠道 | 3.1.0 | [dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model/tree/6361c6276b9658ae59b8d41f8077d1fdfe62094e)
用量与余额，需先安装 Our Free Model | 1.1.1 | [dsh-our-free-model-balance-zxp](https://github.com/zengxiangpeng123/dsh-our-free-model-balance-zxp)
Browser Skill · 另需 bsk 和浏览器扩展 | 0.6.0 | [@wxg-prc-cpg/browser-skill-dsh-plugin](https://github.com/Tencent/BrowserSkill)
B 站自动浏览，启用前检查账号与定时设置 | 2.5.4 | [dsh-bili-scroll](https://github.com/c1overzz/dsh-bili-scroll)

## 装好后试试

> 请根据本次实际改动，用 Mermaid 画一张工作流程图，标明已完成、待验证和阻塞项。接着用三行写出下次接手所需的文件、决定和下一步。没有验证的结果请保留为待验证。

### 推荐组合中的社区插件

插件 | 版本 | 来源
---|---|---
插件市场 | 1.88.1 | [dshmarket](https://github.com/dsh-market/dsh-market)
项目记忆 | 0.60.2 | [@restregular/dsh-memory](https://github.com/RestRegular/dsh-memory)
上下文与编队 | 0.94.1 | [dsh-context](https://github.com/bowenliang123/dsh-context)
流程图 | 0.5.3 | [dsh-mermaid](https://github.com/MrmoLabs/dsh-mermaid)
任务看板 | 0.4.25 | [@linxin666/dsh-client-ui-task-board](https://github.com/zhu1090093659/dsh-web)
多引擎搜索 | 1.1.1 | [dsh-free-search](https://github.com/DDDMUC/dsh-free-search)

### Very12345 维护的版本

插件 | 版本 | 来源
---|---|---
归档管理 | 0.3.6 | [@very12345/dsh-archive-delete](https://github.com/Very12345/dsh-archive-delete/tree/445fbfb9cc9e998b2b698ed673f44739948960f4)
Git Bash | 0.2.6 | [@very12345/dsh-bash-windows](https://github.com/Very12345/dsh-bash-windows/tree/a30c548aded985783c32d5adcbc786faa540a565)
桌面宠物 | 0.5.7 | [@very12345/dsh-codex-pet](https://github.com/Very12345/dsh-codex-pet/tree/9566a1f41b9dc3c29c007361285a213dcd1b88c0)
Windows 电脑操作 | 0.6.6 | [@very12345/dsh-computer-use-windows](https://github.com/Very12345/dsh-computer-use-windows/tree/3fe4fd73e940c0a5482e3b2a8f02cfcbee0049e1)
飞书 / Lark | 0.6.0-webagent.13 | [@very12345/dsh-lark-link](https://github.com/Very12345/dsh-lark-link/tree/8d266f84960f3890f40edf4a7173e859b88cdbea)
技能管理 | 0.4.1 | [@very12345/dsh-skill-manager](https://github.com/Very12345/dsh-skill-manager/tree/0785d5fcb5eb33e98416acd0d2299d37d894350a)
SSH 工作区 | 0.1.13 | [@very12345/dsh-ssh-workspace](https://github.com/Very12345/dsh-ssh-workspace/tree/f91cbdec0d485e98efa638d468b2465f1317afaf)
对话导入 | 0.3.8-very12345.1 | [dsh-agent-session-import](https://github.com/Very12345/dsh-agent-session-import/tree/a0a7c11b50f980d6c4b3aa2ee7c1e0c229347ba0)
B 站搜索 | 0.1.2 | [dsh-bili-search](https://github.com/Very12345/dsh-bili-search/tree/d752d9c43907b2ad32ed850a4faefca3d30fc494)
跨会话协作 | 0.3.13 | [dsh-cross-session-approval](https://github.com/Very12345/dsh-cross-session-approval/tree/6fce22f52fae9d8af34c12022236e4a4ce05e719)
导入压缩 | 0.5.0 | [dsh-import-compact](https://github.com/Very12345/dsh-import-compact/tree/c4c91bbfa3146985b8d292f1d444ef939121f203)

<details>
<summary>界面预览 · 对话导入和桌面宠物</summary>

![导入面板](https://raw.githubusercontent.com/Very12345/dsh-agent-session-import/a0a7c11b50f980d6c4b3aa2ee7c1e0c229347ba0/docs/screenshots/import-panel.png)

![宠物设置](https://raw.githubusercontent.com/Very12345/dsh-codex-pet/9566a1f41b9dc3c29c007361285a213dcd1b88c0/assets/screenshots/pet-settings.png)
</details>

## 版本与更新

- [发布记录](../../releases) · [SHA256SUMS](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/SHA256SUMS) · [版本和安装来源](pack.json) · [文件白名单](files.json)
- GitHub Actions 每周检查上游，在 [检查报告](../../actions/workflows/check.yml) 的 Summary 中列出变化。维护者复核后修改 pack.json 的版本号、插件版本、提交和 spec，必要时调整 files.json。合入 main 后自动构建、用 Quick Setup 读取器测试并发布。旧版保留在 Releases。
- 下载链接指向最新发布。已安装的环境不会被远程更改。升级前自行备份，重新导入并核对差异。完整包由公开 GitHub 提交生成，文本清单锁定 npm 版本。读取测试不覆盖每台机器的安装、登录和运行情况。
