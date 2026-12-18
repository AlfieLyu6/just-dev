# just-dev

[English](README.md) · [动手试用](tests/scenarios/README.md) · [工作流说明](docs/workflows.md) · [MIT 许可](LICENSE)

**在 Codex 里用一个 `$dev` 入口，按任务选择开发流程。**

修筛选条件，先复现再补测试。做批量删除，先弄清谁能删谁的数据。只要求审查，就给出证据，保留代码原样。

```text
$dev 修复 --active no 返回所有任务的问题。不传参数时仍然返回全部。
```

仓库里的[示例 CLI](tests/scenarios/tasks.py) 可以复现这个问题。修复时要区分“明确传入否”和“没有传参数”，还要检查原本正常的两种调用。

| 命令 | 修复前的任务 ID | 修复后应返回 |
| --- | --- | --- |
| `python3 tasks.py --active no` | 1, 2, 3, 4 | **2, 4** |
| `python3 tasks.py --active yes` | 1, 3 | 1, 3 |
| `python3 tasks.py` | 1, 2, 3, 4 | 1, 2, 3, 4 |

## 安装

任选一种方式即可。如果已经有名为 `dev` 的技能，请先检查来源，避免同时出现两个同名入口。技能本身只包含 Markdown 和 YAML，无需额外服务或单独的 API 密钥。

### 下载后离线安装

在解压后的仓库根目录运行以下命令，需要 Python 3.9 或更高版本。把示例路径换成已有的目标项目目录。

```sh
python3 scripts/install.py --project /path/to/project
```

希望所有项目都能用时，改用 `python3 scripts/install.py --user`。脚本只把 [skills/dev](skills/dev) 复制到项目根目录或用户主目录下的 `.agents/skills/dev`，遇到已有目标会停止。也可以手动复制该文件夹。详见 [Codex 技能目录说明](https://developers.openai.com/codex/skills/)。

### 从 GitHub 安装

在目标项目目录里运行，把 `OWNER` 换成托管此仓库的 GitHub 账号或组织名。[Skills CLI](https://github.com/vercel-labs/skills) 需要 Node.js 和网络连接。

```sh
npx skills add OWNER/just-dev --skill dev -a codex
```

在 Codex 中打开目标项目并选择 `$dev`。如果列表里还没有它，请新开会话并核对安装路径。显式写出 `$dev` 最直接，省略时能否自动选中取决于宿主和任务描述。

## 怎么用

| 你的要求 | 预期行为 |
| --- | --- |
| `$dev 修正帮助信息里的拼写错误` | 直接修改并检查帮助输出 |
| [修复 Bug](examples/bug-fix.md) | 复现问题、补回归测试、重新运行原始输入 |
| [新增参数](examples/feature.md) | 一次交付一个能从外部验证的行为 |
| [只做重构方案](examples/refactoring.md) | 查找调用方和必须保留的行为，给出方案后停止 |
| [只审查导出逻辑](examples/code-review.md) | 构造跨团队反例，给证据，不改代码 |
| `$dev 降低导入任务的峰值内存` | 先测基线，使用同一份输入对照资源消耗和输出 |

遇到相互依赖的关键决策时，`$dev` 会优先复用已有的 `$grill-me`。未安装时会自行逐个追问。仓库不附带第三方访谈技能。参见[可选集成与定制](docs/customization.md)。

## 使用边界

工作流由模型按上下文执行，分流结果可能不同，技能本身也无法强制执行权限控制。请用隔离数据验证高风险变更并检查最终差异。只要求分析、规划或审查时，项目应保持原样。推送、部署和发布仍需相应授权。

[设计原则](docs/philosophy.md) · [致谢 Matt Pocock 与 poteto](docs/inspirations.md) · [贡献与测试](CONTRIBUTING.md)
