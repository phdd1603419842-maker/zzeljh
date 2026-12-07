# A.1 网络环境、AI 开发工具、Linux 与 Git 配置

> 状态：✅ 已完成（环境、AI 工具、脚本、报告）
> 代码：`src/file_stats.py`
> 截图：`images/02_uv_venv.png`、`images/05_opencode.png`、`images/file_stats_run.png`

## 1. 学习目标

本节解决的是后面所有任务的基础环境：能稳定访问 GitHub 和模型 API；有一个可用的 Linux 环境；能用虚拟环境隔离 Python 依赖；能用 Git 管理代码。这四件事分别对应网络、Linux、环境隔离和版本管理，缺一个，后面的 OpenCV、YOLO、ROS 2 都会卡住。

## 2. 配置过程

### 2.1 宿主机网络与账号

- 代理：使用 **Clash for Windows**（不是 Clash Verge），系统代理 `127.0.0.1:4980`
- 虚拟机通过 Windows 上的转发 `192.168.201.1:4981` 使用宿主机代理
- GitHub 账号：`phdd1603419842-maker`
- DeepSeek API：已申请，账户 `182****25`，API 余额可用

### 2.2 AI 开发工具接入

- 先安装 **Codex CLI 0.174.0**，但 ChatGPT 免费账号不支持 Codex 模型，报错：
  `The 'gpt-5.1-codex' model is not supported when using Codex with a ChatGPT account.`
- 改用 **OpenCode 2.4.5**，通过 `/connect` 接入 DeepSeek API
- 使用模型：`DeepSeek V4.1 Flash 1017`
- 验证：让它创建一个 `hello.py` 打印当前时间并运行，成功输出
  `当前时间: 2026-12-07 18:04:12`（见 `images/05_opencode.png`）

### 2.3 Linux 环境

- 方案：**VMware 虚拟机**，而不是 WSL2。原因是机器上已有 Ubuntu 虚拟机，并且已经装好 ROS 2 Humble，可直接复用，不需要重复搭建
- Ubuntu 版本：22.04.5 LTS
- 网络：VMware NAT（虚拟机 IP `192.168.201.128`）
- 验证：`curl -I https://github.com` 返回 HTTP 200；访问 `chatgpt.com` 时通过宿主机转发代理

### 2.4 Python 虚拟环境

- 工具：**uv 0.13.10**（没有用 conda）
- 创建与激活：

```bash
cd ~/zzeljh
uv venv
source .venv/bin/activate
uv pip install numpy
```

- 脚本运行结果：统计到 21 个文件、7 种类型，输出表格并保存 CSV（见 `images/02_uv_venv.png`）

### 2.5 Git 配置与提交

- `git config user.name`：`phdd1603419842-maker`
- 远程仓库：`https://github.com/phdd1603419842-maker/zzeljh.git`
- 提交记录：见仓库 commit 历史（D.1、A.1 等多次提交）

## 3. 核心代码说明

`file_stats.py` 的逻辑：

- **输入**：要统计的目录路径、`--top` 显示条数、可选 `--csv` 输出路径
- **处理**：用 `os.walk` 遍历目录，跳过 `.git`、`.venv`、`datasets` 等目录；用 `defaultdict` 按扩展名累加文件数量和字节数；按总大小排序
- **输出**：在终端打印“类型 / 数量 / 大小 / 占比”表格；传入 `--csv` 时额外导出 UTF-8-SIG 编码的 CSV

## 4. 运行结果

![uv 虚拟环境与脚本运行](images/02_uv_venv.png)

![OpenCode 接入 DeepSeek 并运行 hello.py](images/05_opencode.png)

![Windows 下的脚本运行结果](images/file_stats_run.png)

## 5. 思考与总结

### 5.1 遇到的问题与解决方法

- **虚拟机连不上宿主机代理**：Clash 默认只监听 `127.0.0.1:4980`，虚拟机访问不到。改为在 Windows 上起一个只监听 `192.168.201.1:4981` 的转发，并放行防火墙，虚拟机再用这个端口作代理
- **Codex CLI 配置 DeepSeek 失败**：0.174 版本移除了 `wire_api = "chat"`，只支持 Responses 接口，而 DeepSeek 只提供 Chat Completions，最终改用 OpenCode
- **ChatGPT 免费账号不能用 Codex 模型**：需要 Plus/Pro 套餐，培训没必要为此付费

### 5.2 AI 开发工具与网页对话 AI 的差异

网页版 DeepSeek 只能给我文字回答和代码片段，代码要我自己复制、粘贴、保存，再手动运行，报错了再把信息贴回去。OpenCode 直接在终端里操作当前项目：它能读取工作目录、创建 `hello.py`、请求执行 `python hello.py`，我看到时间输出后才知道真的跑通了。两者最大的差别是，网页版停留在“说”，工程级工具能落到“改文件 + 执行命令 + 看结果”的闭环。用的时候也要注意，它请求执行命令时要确认，改完的文件要自己看一眼，不能完全盲信。

## 6. 工作流程图

![AI 开发工具工作流程](images/workflow.png)
