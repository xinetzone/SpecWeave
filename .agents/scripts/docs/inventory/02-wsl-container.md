---
id: "scripts-inventory-wsl-container"
title: "WSL与容器运维（13）"
source: "README.md"
x-toml-ref: "../../../../.meta/toml/.agents/scripts/docs/inventory/02-wsl-container.toml"
---
# WSL与容器运维（13）


| 脚本 | 职责 |
|---|---|
| `bundle-project.ps1` | 项目打包（排除临时/依赖目录） |
| `cleanup-trae-cache.ps1` | Trae IDE 缓存清理 |
| `compact-vhdx-with-baseline.ps1` | WSL VHDX 压缩（带前后体积基线） |
| `compress-wsl-vhdx.ps1` | WSL VHDX 压缩（需管理员权限） |
| `deploy-trae-server.ps1` | Trae Server 远程部署 |
| `deploy-vscode-server.ps1` | VS Code Server 远程部署 |
| `docker-cache.ps1` | Docker 镜像缓存管理 |
| `docker-save-to-wsl-rootfs.py` | ⚠️  **仅供学习参考 — 不推荐生产使用** ⚠️ |
| `podman-remote-lock-audit.ps1` | Podman 远程锁诊断 |
| `Restart-WslDockerGpu.ps1` | 重启 WSL + Docker + GPU 透传栈 |
| `restore-wsl-from-cache.ps1` | 从缓存恢复 WSL 发行版 |
| `setup-wsl-docker-gpu.sh` | WSL + Docker + GPU 环境初始化 |
| `Verify-FileIntegrity.ps1` | 文件完整性校验 |
