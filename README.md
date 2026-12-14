# DeepSeek Harness 全量插件清单

**一个链接，一份清单。** 以 Windows x64 桌面版 DSH 0.3.0-rc.1 的已安装插件为准，包含 11 个 Very12345 维护的版本和 14 个其他来源的插件。仅分享插件来源和代码，不含个人配置、密钥、聊天记录或模型权重。

## 复制给 DSH 的一句话

> 请读取 https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/pack.json ，按 presets.all 的顺序，用 DSH 插件管理工具逐项检查并安装全部插件，使用每项的 spec 固定来源与版本。没有 Quick Setup 也可以直接安装。跳过已安装或不兼容项，单项失败继续，不覆盖配置、不自动降级，涉及授权、凭据或重启先问我，最后列出已安装、跳过和失败的插件及原因。

[下载全量清单](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/pack.json) · [查看安装来源](pack.json) · [发布记录](https://github.com/Very12345/dsh-plugin-pack/releases)

如果 AI 无法读取下载附件，可将 pack.json 作为文件发给它。插件管理工具可直接按 spec 安装，无需预装 Quick Setup。已用这一方式安装的插件无需重复导入。

## 手动安装同一份清单

[Quick Setup 0.4.0](https://github.com/MR1ZK/dsh-quick-setup/tree/04ebf0582e4add4c71a959e4020381e38980b446) 的文本导入仅适用于 npm。手动操作时分三步完成同一份清单。

先让 DSH 安装 `github:MR1ZK/dsh-quick-setup#04ebf0582e4add4c71a959e4020381e38980b446`，重启后打开 **设置 → 快速安装**。文件无需解压，导入时先检查兼容性，再确认所选插件。

步骤 | 安装来源 | 数量
---|---|---:
1 | 用 Quick Setup 导入 [maintainer.dshpack.tgz](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/maintainer.dshpack.tgz) | 11
2 | 让 DSH 从 `github:Ebony-Vinyl/dsh-our-free-model#6361c6276b9658ae59b8d41f8077d1fdfe62094e` 安装 Our Free Model 3.1.0，先于余额插件安装 | 1
3 | 用 Quick Setup 导入 [all.plugins.txt](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/all.plugins.txt)，联网从 npm 获取 | 13

**安装注意** · Qoder 在参考环境中存在兼容性问题，NTR 曾加载超时。请保留检查结果，遇到问题跳过该项。若 Our Free Model 未装成功，请跳过余额插件。Codex 属于子智能体。电脑控制、SSH、删除归档和浏览器自动化等功能请确认权限再启用，外部服务需自行登录。

## 全部 25 项

插件 | 版本 | 仓库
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
插件市场 | 1.88.1 | [dshmarket](https://github.com/dsh-market/dsh-market)
项目记忆 | 0.60.2 | [@restregular/dsh-memory](https://github.com/RestRegular/dsh-memory)
上下文与编队 | 0.94.1 | [dsh-context](https://github.com/bowenliang123/dsh-context)
流程图 | 0.5.3 | [dsh-mermaid](https://github.com/MrmoLabs/dsh-mermaid)
任务看板 | 0.4.25 | [@linxin666/dsh-client-ui-task-board](https://github.com/zhu1090093659/dsh-web)
多引擎搜索 | 1.1.1 | [dsh-free-search](https://github.com/DDDMUC/dsh-free-search)
WorkBuddy 接入 | 5.39.0 | [dsh-connect-workbuddy](https://github.com/dingminhua/dsh-connect-workbuddy)
Codex 子智能体 | 0.3.0-rc.1 | [@deepseek-ai/dsh-subagent-codex](https://github.com/deepseek-ai/deepseek-harness)
Our Free Model · 第三方模型渠道 | 3.1.0 | [dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model/tree/6361c6276b9658ae59b8d41f8077d1fdfe62094e)
用量与余额，需先安装 Our Free Model | 1.1.1 | [dsh-our-free-model-balance-zxp](https://github.com/zengxiangpeng123/dsh-our-free-model-balance-zxp)
Browser Skill · 另需 bsk 和浏览器扩展 | 0.6.0 | [@wxg-prc-cpg/browser-skill-dsh-plugin](https://github.com/Tencent/BrowserSkill)
B 站自动浏览，启用前检查账号与定时设置 | 2.5.4 | [dsh-bili-scroll](https://github.com/c1overzz/dsh-bili-scroll)
Qoder 接入（需检查兼容性） | 1.27.1 | [@dmh2002/dsh-connect-qoder](https://github.com/dingminhua/dsh-connect-qoder)
NTR · ACP 客户端（需检查加载状态） | 0.6.1 | [dsh-ntr](https://github.com/GDWhisper/dsh-ntr)

各插件归原作者所有，许可见对应仓库。

<details>
<summary>界面预览 · 对话导入和桌面宠物</summary>

![导入面板](https://raw.githubusercontent.com/Very12345/dsh-agent-session-import/a0a7c11b50f980d6c4b3aa2ee7c1e0c229347ba0/docs/screenshots/import-panel.png)

![宠物设置](https://raw.githubusercontent.com/Very12345/dsh-codex-pet/9566a1f41b9dc3c29c007361285a213dcd1b88c0/assets/screenshots/pet-settings.png)
</details>

## 版本与更新

- [发布记录](https://github.com/Very12345/dsh-plugin-pack/releases) · [SHA256SUMS](https://github.com/Very12345/dsh-plugin-pack/releases/latest/download/SHA256SUMS) · [版本和安装来源](pack.json) · [文件白名单](files.json)
- GitHub Actions 每周检查上游，在 [检查报告](https://github.com/Very12345/dsh-plugin-pack/actions/workflows/check.yml) 的 Summary 中列出变化。维护者复核后修改 pack.json 的版本号、插件版本、提交和 spec，必要时调整 files.json。合入 main 后自动构建、用 Quick Setup 读取器测试并发布。旧版保留在 Releases。
- 下载链接指向最新发布。已安装的环境不会被远程更改。升级前自行备份，重新导入并核对差异。完整包由公开 GitHub 提交生成，文本清单锁定 npm 版本。读取测试不覆盖每台机器的安装、登录和运行情况。
