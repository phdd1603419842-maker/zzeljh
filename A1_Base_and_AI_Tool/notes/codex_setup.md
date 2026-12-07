# Codex CLI 在 Ubuntu 虚拟机中的安装与联网备忘

> 记录时间：2026-12-07
> 环境：VMware Workstation + Ubuntu 22.04.5，Windows 11 宿主机
> 结论：免费版 ChatGPT 账号无法使用 Codex 模型，最终改用 DeepSeek API（见文末）。

## 1. 网络链路

宿主机 Clash 只监听 `127.0.0.1:4980`，虚拟机无法直接使用，因此加一层只对 VMnet8 开放的转发：

```text
Ubuntu (192.168.201.128)
   └─ HTTP/HTTPS 代理 → 192.168.201.1:4981（Windows 转发）
        └─ 127.0.0.1:4980（Clash）
```

### Windows 侧

1. 启动转发（DSH 关闭后需重新运行）：

   ```powershell
   python D:\dsh_work\tools\lan_relay.py
   ```

2. 首次使用需放行防火墙（管理员 PowerShell）：

   ```powershell
   New-NetFirewallRule -DisplayName "DSH Relay 4981" -Direction Inbound -Protocol TCP -LocalPort 4981 -Action Allow
   ```

### Ubuntu 侧

终端临时代理：

```bash
export https_proxy=http://192.168.201.1:4981
export http_proxy=http://192.168.201.1:4981
```

浏览器 / GNOME 应用的系统代理：

```bash
gsettings set org.gnome.system.proxy mode 'manual'
gsettings set org.gnome.system.proxy.http host '192.168.201.1'
gsettings set org.gnome.system.proxy.http port 4981
gsettings set org.gnome.system.proxy.https host '192.168.201.1'
gsettings set org.gnome.system.proxy.https port 4981
```

验证：

```bash
curl -I https://chatgpt.com
```

## 2. 安装 Node.js 22

```bash
cd /tmp
wget -q https://registry.npmmirror.com/-/binary/node/latest-v22.x/node-v22.20.0-linux-x64.tar.xz
sudo mkdir -p /usr/local/lib/nodejs
sudo tar -xJf node-v22.20.0-linux-x64.tar.xz -C /usr/local/lib/nodejs
sudo ln -sf /usr/local/lib/nodejs/node-v22.20.0-linux-x64/bin/node /usr/local/bin/node
sudo ln -sf /usr/local/lib/nodejs/node-v22.20.0-linux-x64/bin/npm /usr/local/bin/npm
sudo ln -sf /usr/local/lib/nodejs/node-v22.20.0-linux-x64/bin/npx /usr/local/bin/npx
node -v   # v22.20.0
```

## 3. 安装 Codex CLI

```bash
mkdir -p ~/.npm-global
npm config set prefix ~/.npm-global
echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc
source ~/.bashrc

npm install -g --registry=https://registry.npmmirror.com @openai/codex
codex --version   # codex-cli 0.174.0
```

## 4. 登录

```bash
codex login
```

浏览器会打开授权页，登录 ChatGPT 后显示 “Signed in to Codex”。

## 5. 已知问题：免费账号不支持 Codex 模型

报错：

```text
The 'gpt-5.1-codex' model is not supported when using Codex with a ChatGPT account.
```

原因：Codex 模型需要 ChatGPT Plus / Pro / Business 等付费套餐，Free 账号不可用。
处理：改用 DeepSeek API（见下）。

## 6. 改用 DeepSeek API（在 0.174 上已失效）

> **重要**：Codex CLI 0.174 已移除 `wire_api = "chat"`，只支持 OpenAI 的 Responses 接口。
> 运行会报：
>
> ```text
> Error: `wire_api = "chat"` is no longer supported.
> How to fix: set `wire_api = "responses"` in your provider config.
> ```
>
> 而 DeepSeek 只提供 Chat Completions，没有 Responses 接口，因此 **Codex + DeepSeek 在当前版本不可行**。
> 若要继续用 Codex，只能：① 升级 ChatGPT Plus 使用官方模型；② 降级 Codex 到仍支持 chat 的旧版本（不保证稳定）。
> 本次最终改用 **OpenCode 2.4.5 + DeepSeek V4.1 Flash**，见 `report.md` 第 2.2 节。

以下配置仅作记录，当前版本不可用：

`~/.codex/config.toml`：

```toml
model = "deepseek-chat"
model_provider = "deepseek"

[model_providers.deepseek]
name = "DeepSeek"
base_url = "https://api.deepseek.com/v1"
env_key = "DEEPSEEK_API_KEY"
wire_api = "chat"
```

终端：

```bash
export DEEPSEEK_API_KEY="sk-..."
unset https_proxy http_proxy   # DeepSeek 国内可直连，不需要代理
codex
```

## 7. 常用命令

| 操作 | 命令 |
| --- | --- |
| 启动 | `codex` |
| 查看版本 | `codex --version` |
| 换模型 | `/model` |
| 退出 | `Ctrl + C` 或 `/quit` |
| 重新登录 | `codex login` |
