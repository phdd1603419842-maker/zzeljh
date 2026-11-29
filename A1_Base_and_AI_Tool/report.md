# A.1 网络环境、AI 开发工具、Linux 与 Git 配置

> 状态：🟡 进行中（仓库初始化与首个脚本已完成；WSL2 / Linux 部分待完成）
> 代码：`src/file_stats.py`
> 截图：`images/file_stats_run.png`

## 1. 学习目标

用自己的话写：本节要解决什么问题？为什么它是后面 B.1–E.1 的前置基础？
（提示：网络、Linux、虚拟环境、Git 四件事分别解决什么问题。）

## 2. 配置过程

### 2.1 宿主机网络与账号

- Clash Verge 配置与浏览器验证：
- GitHub 账号：
- DeepSeek API Key：已申请（不要贴明文 Key）

### 2.2 AI 开发工具接入

- 工具名称（Claude Code / Codex / OpenCode 等）：
- 接入方式（API Key / 模型名）：
- 验证结果（能否读写文件、执行命令）：

### 2.3 Linux 环境（待完成）

- 方案选择：WSL2 / 虚拟机 / 双系统，为什么选它？
- Ubuntu 版本：
- 终端网络验证：`curl -I https://github.com` 的结果：

### 2.4 Python 虚拟环境

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python A1_Base_and_AI_Tool\src\file_stats.py . --top 10 --csv stats.csv
```

- 创建与激活是否成功：
- 脚本运行结果概述：

### 2.5 Git 配置与提交

- `git config user.name`：
- 远程仓库：`https://github.com/phdd1603419842-maker/zzeljh.git`
- 提交记录：见仓库 commit 历史

## 3. 核心代码说明

自己写（5–10 行关键代码即可），按「输入 → 处理 → 输出」说明：

- 输入：
- 处理：
- 输出：

## 4. 运行结果

![文件统计脚本运行结果](images/file_stats_run.png)

## 5. 思考与总结

### 5.1 遇到的问题与解决方法

（记录真实踩坑，例如终端代理、虚拟环境激活、Git 推送认证等。）

### 5.2 AI 开发工具与网页对话 AI 的差异

（必须自己写，结合真实使用体验：能否直接读写本地文件、执行命令、形成「读代码—改代码—跑测试」闭环。）

## 6. 工作流程图（待补）

可用 draw.io / Excalidraw 画：自然语言指令 → AI 工具 → 读写文件 / 执行命令 → 返回结果。
