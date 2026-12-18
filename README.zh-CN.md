# just-dev

[English](README.md) · [动手试用](tests/scenarios/README.md) · [工作流说明](docs/workflows.md) · [v0.2.0](CHANGELOG.md) · [MIT 许可](LICENSE)

**一套技能，五种编程助手，按任务选择开发流程。**

告诉助手你希望得到什么结果。修筛选条件，先复现再补测试。做跨团队批量删除，先明确权限。只要求审查，就给出证据并保留代码原样。

## 选择你的编程助手

五种客户端共用同一份 [dev 技能](skills/dev/SKILL.md)。调用方式由客户端决定。如果输入快捷指令后没有选中技能，请从客户端的技能列表里选择 `dev`。

| 客户端与官方文档 | 调用方式 | 离线脚本的项目目录 | 离线脚本的用户级目录 |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$dev` | `.agents/skills/dev` | `~/.agents/skills/dev` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/dev` | `.claude/skills/dev` | `~/.claude/skills/dev` |
| [Cursor](https://cursor.com/docs/context/skills) | 输入 `/` 后选择 `dev` | `.agents/skills/dev` | `~/.cursor/skills/dev` |
| [OpenCode](https://opencode.ai/docs/skills/) | `@dev` | `.agents/skills/dev` | `~/.config/opencode/skills/dev` |
| [GitHub Copilot（VS Code）](https://code.visualstudio.com/docs/agent-customization/agent-skills) | 输入 `/` 后选择 `dev` | `.github/skills/dev` | `~/.copilot/skills/dev` |

## 安装到项目

在目标项目中**只运行对应的一行**。[Skills CLI](https://github.com/vercel-labs/skills) 需要 Node.js 和网络连接。安装前先检查是否已有同名技能。Skills CLI 1.11.0 为 Claude Code 以外的四个目标共用 `.agents/skills/dev`，同一路径只需安装一次。

```sh
npx skills add AlfieLyu6/just-dev --skill dev -a codex
npx skills add AlfieLyu6/just-dev --skill dev -a claude-code
npx skills add AlfieLyu6/just-dev --skill dev -a cursor
npx skills add AlfieLyu6/just-dev --skill dev -a opencode
npx skills add AlfieLyu6/just-dev --skill dev -a github-copilot
```

**VS Code Copilot** 如果没有识别共享目录，可通过离线脚本的 `--agent github-copilot` 安装到[原生项目目录](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) `.github/skills/dev`。避免同时保留两份可见的同名技能。

离线安装时，先下载仓库，再用 Python 3.9 或更高版本从仓库根目录执行以下命令。替换项目路径，客户端标识沿用上面命令中 `-a` 后的名称。

```sh
python3 scripts/install.py --project /path/to/project --agent claude-code
```

用户级安装请用 `--user` **替换** `--project DIR`。离线脚本遇到已有目标会停止。省略 `--agent` 时沿用 v0.1 的 Codex 默认目录。OpenCode 的用户级安装会读取 `XDG_CONFIG_HOME`。详见[更新与卸载](docs/customization.md)。

## 试用

在目标项目中新开会话，选择 `dev`，然后描述任务。下面用三种调用方式演示同一个[筛选问题](examples/bug-fix.md)。

```text
$dev 修复 --active no 返回所有任务的问题。不传参数时仍然返回全部。
/dev 修复 --active no 返回所有任务的问题。不传参数时仍然返回全部。
@dev 修复 --active no 返回所有任务的问题。不传参数时仍然返回全部。
```

[示例 CLI](tests/scenarios/tasks.py) 把“明确传入否”和“没有传参数”混在了一起。验收脚本会实际运行命令，逐项检查三种返回结果。

| 参数 | 修复前的任务 ID | 修复后应返回 |
| --- | --- | --- |
| `--active no` | 1, 2, 3, 4 | **2, 4** |
| `--active yes` | 1, 3 | 1, 3 |
| 不传参数 | 1, 2, 3, 4 | 1, 2, 3, 4 |

还可以试试[新增功能](examples/feature.md)、[只做重构方案](examples/refactoring.md)或[只审查导出逻辑](examples/code-review.md)。遇到相互依赖的关键决策时，just-dev 会优先复用当前客户端可用的 `grill-me`，缺失时自行逐个追问。仓库不附带第三方访谈技能。

## 验证范围

[兼容性检查](docs/compatibility.md) 覆盖五个平台的安装，并分别说明客户端识别和模型行为的验证范围。实际分流和可用工具受客户端、版本与权限影响。请使用隔离数据验证高风险操作并检查最终差异。调用技能本身不会授予推送、发布或部署权限。

[设计原则](docs/philosophy.md) · [致谢 Matt Pocock 与 poteto](docs/inspirations.md) · [贡献与测试](CONTRIBUTING.md)
