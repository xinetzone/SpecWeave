# XMNN Deploy Kit 离线交付包

面向客户的**完全独立**部署工具箱运行环境：解压即用，**无需联网、无需在宿主安装
Python、不依赖任何其他软件包**。容器内已内置 `xmnn_deploy_kit` 交付树（含 `xmsdk`
任务工具链、C++ 示例与离线资产），通过随包控制脚本一键管理。

> 👉 **第一次接触、完全不懂技术？** 先花 30 秒建立一个印象：
>
> - 这个交付包可以理解成**一台封装好的"软件电脑"**：里面已经装好 XMNN 部署工具箱
>   （`xmnn_deploy_kit` 目录树）、JupyterLab（网页版编程工具）和 SSH（远程登录通道），
>   你无需自己安装配置任何软件依赖。
> - "Podman"是运行这台"软件电脑"的**播放器**，就像视频文件需要播放器才能打开。
> - 你要做的只有一件事：把命令**逐条复制粘贴**到一个叫"终端"的窗口里按回车。
>   下文会讲终端怎么打开、每条命令成功时长什么样。
> - 全程不需要联网、不需要懂编程。**红字不一定是报错**（黄字是提醒；只有
>   `[ERR ]` 红字且命令提前结束才是失败），拿不准就截图问对接人员。

## 1. 系统要求

| 项 | 要求 |
|---|---|
| 容器运行时 | **Podman** 5.0+（推荐 Linux 客户；本交付以 Podman 为准） |
| 磁盘空间 | ≥ 9 GB 可用空间（底座 + 交付树各占数 GB） |
| 内存 | ≥ 4 GB |
| Windows 客户 | Windows 10/11 + **PowerShell 7.0+**（运行 `xmnnctl.ps1`），使用 Podman Machine |
| Linux / macOS 客户 | bash 4.0+（运行 `xmnnctl`） |

> 交付过程**不需要在宿主安装 Python**；Windows 上的 PowerShell 仅用于随包脚本。
>
> ⚠️ **关于 Docker**：控制脚本保留了 `--runtime docker` 选项，但**本交付仅在 Podman
> 上验证**，Docker-only 宿主不在支持范围内（见 §7 已知限制）。建议统一使用 Podman。

> **关于"派生构建"**：`load` 会在你的电脑上把随包载荷（`xmnn_deploy_kit` 交付树，
> 一个 `.tar.zst` 归档）解压装入底座镜像，因此容器运行时需要具备 **build（构建镜像）
> 能力**——Podman 默认自带，无需额外安装；这一步额外占用约 **1-3 分钟**与数 GB 磁盘
> （底座归档与交付树归档本身另占空间）。整个过程仍然**完全离线**。

### 开始前，你需要准备三样东西

1. **播放器（Podman）**
   - Windows：推荐安装 [Podman Desktop](https://podman.io/docs/installation)（自带 Podman Machine）；安装后**先启动一次**，等后台图标显示为运行状态。
   - Linux：按 [Podman 官方指引](https://podman.io/docs/installation)用系统包管理器安装。
   - 不确定装没装？在终端执行 `podman --version`，能显示版本号即可；提示找不到命令就先安装。
2. **PowerShell 7（仅 Windows 需要）**：Windows 自带的旧版 PowerShell 5.1 不能用。安装 [PowerShell 7](https://github.com/PowerShell/PowerShell#get-powershell) 后，开始菜单里会出现 **PowerShell 7**。自检：在终端执行 `$PSVersionTable.PSVersion`，主版本号显示 **7** 即正确。
3. **解压后的交付包**：用系统"全部解压缩"或 7-Zip 解压到一个**路径不含空格和中文**的文件夹（例如 `D:\xmnn-deploy-kit\`）。⚠️ 不要直接在压缩包窗口里双击运行；解压后若出现两层同名文件夹（`xmnn-deploy-kit\xmnn-deploy-kit\`），请进入最内层。

## 2. 五分钟上手

> **执行位置**：以下命令均在**交付包根目录**（本 README 所在目录）执行；
> 判别标志——该目录含 `xmnnctl.ps1`、`artifacts/` 与 `payload/`（`workspace/`
> 首次 `up` 时自动创建，刚解压时可能还没有）。
> **SpecWeave 开发仓库**内厂商侧入口是 `apps/containers/offline-delivery` 的
> `bin/relpack`（负责暂存交付树、构建镜像、打包与冒烟）；
> 在 `release/` 目录内仍按客户方式执行 `./xmnnctl <命令>`。

### 第 0 步：在正确的文件夹里打开终端（最容易出错）

1. 进入解压后的交付包，找到**能直接看到 `xmnnctl.ps1`（Windows）或 `xmnnctl`（Linux/macOS）文件**的那一层，这就是"交付包根目录"；它旁边应有 `artifacts` 文件夹（`workspace` 首次执行命令时自动创建）。
2. Windows：在文件夹空白处 **按住 Shift 点右键** → 选"在终端中打开"（Win11）或"在此处打开 PowerShell 窗口"；也可点击文件夹地址栏，清空后输入 `pwsh` 回车。macOS：可在"系统设置 → 键盘 → 键盘快捷键 → 服务"中开启"新建位于文件夹位置的终端窗口"，然后在文件夹右键→服务中打开。
3. 核对位置：在终端执行 `dir`（Linux/macOS 为 `ls`），输出列表中能看到 `xmnnctl.ps1` 即正确；看不到说明目录不对，回到第 1 步。
4. Windows 还需确认 **Podman Machine 已经启动**（任务栏托盘图标处于运行状态）。

> 📋 **终端操作小常识**：粘贴命令通常用**鼠标右键**或 `Ctrl+Shift+V`——注意终端里 `Ctrl+C` 的含义是"终止当前命令"，不是复制。每次只粘贴**一条**命令，按回车，等它执行完再粘贴下一条。

### Windows（PowerShell 7）

```powershell
# 如提示执行策略被拦截：
# pwsh -ExecutionPolicy Bypass -File .\xmnnctl.ps1 <命令>
.\xmnnctl.ps1 init      # 生成 .env，自动创建登录密码与 Jupyter Token（请保存输出）
.\xmnnctl.ps1 load      # 导入底座镜像并把随包交付树解压装进去（约 1-6 分钟），构建内自动跑守卫
.\xmnnctl.ps1 up        # 启动服务，就绪后自动打印访问地址
```

### Linux / macOS

```bash
chmod +x xmnnctl        # 仅首次需要：赋予脚本可执行权限（执行一次即可）
./xmnnctl init          # 生成 .env 与随机凭证（请保存输出）
./xmnnctl load          # 导入底座镜像并装入随包交付树，构建内自动跑守卫
./xmnnctl up            # 启动服务，就绪后打印访问地址
```

**每条命令执行后，正常情况下你会看到：**

| 命令 | 预期输出与耗时（看到这些就是成功） |
|---|---|
| `init` | 绿字 `[ OK ] 初始化完成`，紧接着打印 **SSH 登录密码（16 位）** 和 **Jupyter Token（32 位）**——立即复制保存。重复执行只提示"已存在，跳过初始化"，不会覆盖 |
| `load` | 分两段，都会逐条打印进度：① 绿字"完整性校验通过：底座归档"→ 底座导入进度条（约数 GB，约 **1-5 分钟**，硬盘持续读写是正常现象）；② 绿字"完整性校验通过：载荷树归档"→"派生构建载荷镜像"（约 **1-3 分钟**，日志末尾逐项列出**交付树守卫结果**）。最后绿字"载荷已装入 localhost/xmnn-deploy-kit:<版本>"即成功。**任一步失败都会红字中止且不产出镜像，可直接重跑**（已导入的部分会自动跳过） |
| `up` | 自动创建 `workspace` 文件夹并在后台启动；提示"等待 Jupyter 就绪（冷启动约需 1-3 分钟）"；**最后打印一个 `====` 横线包围的方框**，里面写着访问地址，即代表成功 |
| 任意命令 | 蓝底 `[xmnn]` 是进度，绿色 `[ OK ]` 是成功，黄色 `[WARN]` 是提醒，红色 `[ERR ]` 才是出错 |

启动成功后访问：

| 服务 | 地址 | 凭证 |
|---|---|---|
| **JupyterLab** | http://localhost:8894 | `.env` 中的 `JUPYTER_TOKEN`；新建笔记本时内核选择 **Python 3.14 (xmnn deploy kit)** |
| **SSH** | `ssh -p 2226 devuser@localhost` | `.env` 中的 `USER_PASSWORD` |

> 如端口 8894/2226 已被占用，`up` 会在启动前直接拦截并指出占用进程，
> 按报错提示处理即可；也可自行修改 `.env` 中的 `XMNN_JUPYTER_PORT` /
> `XMNN_SSH_PORT` 后重新 `up`。**特别注意**：Podman 与 Docker 的容器互不
> 可见，但共享同一组本机端口——若你之前用另一个运行时启动过本服务，
> 请先到原交付目录执行 `./xmnnctl -r <另一运行时> down` 再切换。

**第一次打开 JupyterLab**：浏览器地址栏输入 `http://localhost:8894`（"localhost"
就是"本机"，不需要联网）→ 页面要求输入 Token 时，用记事本打开同目录 `.env`
文件，复制 `JUPYTER_TOKEN=` 后面那一长串字符粘贴；也可直接访问
`http://localhost:8894/lab?token=粘贴你的Token`。交付树已内置，位于容器内
`/opt/xmnn_deploy_kit`，可直接在其中执行 `xmsdk` 任务（见交付树自身 `README.md`）。

## 3. 常用命令

| 操作 | Windows | Linux / macOS |
|---|---|---|
| 初始化配置与凭证 | `.\xmnnctl.ps1 init` | `./xmnnctl init` |
| 导入底座并装入交付树 | `.\xmnnctl.ps1 load` | `./xmnnctl load` |
| 启动 | `.\xmnnctl.ps1 up` | `./xmnnctl up` |
| 停止（保留工作区与凭证） | `.\xmnnctl.ps1 down` | `./xmnnctl down` |
| 查看状态 | `.\xmnnctl.ps1 ps` | `./xmnnctl ps` |
| 查看日志 | `.\xmnnctl.ps1 logs` | `./xmnnctl logs` |
| 运行交付树守卫 | `.\xmnnctl.ps1 smoke` | `./xmnnctl smoke` |
| 查看交付版本与底座/载荷摘要 | `.\xmnnctl.ps1 version` | `./xmnnctl version` |

重新生成凭证：`init --force`（需随后 `down` 再 `up` 生效）。

### `load` 到底做了什么（一个命令，四步，可反复执行）

1. **预检**：确认容器运行时后台（Podman Machine）已启动；
2. **读清单**：核对 `artifacts/release.json` 与 `.env` 的 `XMNN_VERSION`，两者
   不一致会直接拒绝执行并告诉你该填哪个版本；
3. **底座镜像**：本机若已有与清单完全一致（镜像 Id 相同）的底座，**跳过导入**；
   否则先校验归档 sha256 再导入，导入后再次比对 Id（防止归档与清单不配套）；
4. **载荷**：校验 `payload/` 内交付树归档的 sha256 → 离线派生构建，把交付树解压
   装进底座（装入 `/opt/xmnn_deploy_kit`），**构建过程内跑交付树守卫与依赖校验**
   ——任一不过即中止且不产出镜像。

派生出的镜像 tag 就是 `.env` 里的版本号（`localhost/xmnn-deploy-kit:<版本>`），
`up` 启动、`smoke` 体检用的都是它。整个流程**幂等**：中断或失败后重新执行
`load` 即可，已经完成的步骤会自动跳过，不会重复解压数 GB 归档。

### 更新交付（只换交付树）

交付方只升级 `xmnn_deploy_kit` 交付树（底座镜像不变）时，**不需要重新传数 GB 的
底座归档**：

1. 用新归档替换 `payload\` 目录内的旧文件——目录内**同时只应有一个**
   `xmnn-deploy-kit.tar.zst`（旧的要删掉，避免误装）；
2. 记事本打开 `.env`，把 `XMNN_VERSION=` 改成交付方给的新版本号
   （`load` 会与交付清单核对，不一致直接报错并提示正确值）；
3. 执行 `.\xmnnctl.ps1 load`（Linux/macOS：`./xmnnctl load`）——脚本发现本机
   底座与清单 Id 一致，**跳过归档导入**，只做交付树校验与派生构建（约 1-3 分钟）；
4. 执行 `up` 重启服务，即以新交付树的镜像重建容器；`workspace\` 内文件与
   凭证都不受影响。

> 若交付方同时更新了底座（`artifacts\` 内的归档也会换成新版），把新版
> `artifacts\` 与 `payload\` 一起替换后再执行 `load` 即可——脚本检测到底座
> Id 变化时会自动导入新归档。

### 选择容器运行时（Podman / Docker）

默认 `auto`：自动探测，优先 Podman、其次 Docker。需要强制指定时，用
`--runtime`（Windows：`-Runtime`，均可用简写 `-r`）参数，取值
`podman|docker|auto`，参数可放在命令前后：

```bash
./xmnnctl --runtime podman up     # 强制 Podman
./xmnnctl -r podman up             # 等价写法
```

```powershell
.\xmnnctl.ps1 -Runtime podman up
```

也可设置环境变量 `XMNN_RUNTIME=podman|docker|auto`。优先级：命令行参数
> 环境变量 > `auto` 自动探测。显式指定了未安装的运行时时脚本会直接报错，
不会静默回退到另一个运行时。

> ⚠️ 本交付**仅在 Podman 上验证**；`docker` 选项保留但不在支持范围内（见 §7）。
> **切换运行时 ≠ 迁移实例**：两个运行时各自维护容器（互不可见），但共享
> 同一组本机端口和同一个 `workspace/` 目录。从 A 运行时换到 B 之前，应先在
> A 侧执行 `down`；否则 B 侧 `up` 会因端口被占用在预检阶段被拦截。若确实需要
> 两套实例长期并存，请把交付包**整个解压/复制到另一个目录**，在新目录的 `.env`
> 中同时更换 `XMNN_SSH_PORT`、`XMNN_JUPYTER_PORT` 和 `XMNN_CONTAINER_NAME`。

## 4. 数据与目录

| 目录 / 文件 | 说明 |
|---|---|
| `workspace/` | 持久工作区，映射到容器内 `/workspace`；你的输入输出请放此处，`down` 不删除 |
| `.env` | 配置与凭证（版本、端口、密码、Token）；请妥善保管，勿随日志外发 |
| `artifacts/` | 底座镜像归档 `xmnn-deploy-kit-base-<形态>.tar.gz` 与交付清单 `release.json` |
| `payload/` | 交付树归档 `xmnn-deploy-kit.tar.zst` 与派生构建用的 `Dockerfile`；**请勿改动或删除 Dockerfile** |
| 容器内 `/opt/xmnn_deploy_kit` | 交付树解压后的落位（含 `xmsdk`、`cpp_examples/`、`doc/`、`xmflow_assets/`）；**不是** `workspace` 挂载，`up` 后仍在 |

## 5. 完整性校验

`load` 在导入与构建前会分别比对两份大制品的 **SHA256** 与
`artifacts/release.json` 中记录的摘要：底座归档（`archive.sha256`）与交付树归档
（`payload.sha256`）。任一不一致即拒绝继续（文件可能在拷贝中损坏，请重新获取
交付包）。

如需手工校验：

```powershell
# Windows（底座归档；交付树归档同理，替换文件名即可）
(Get-FileHash .\artifacts\xmnn-deploy-kit-base-*.tar.gz -Algorithm SHA256).Hash.ToLower()
```

```bash
# Linux / macOS
sha256sum artifacts/xmnn-deploy-kit-base-*.tar.gz   # 或 shasum -a 256
```

## 6. 离线与网络说明

- 启动与运行**全程不访问网络**：脚本已设置禁止镜像在线拉取；如误删本地
  镜像，请重新执行 `load`。
- 服务默认仅绑定本机回环地址。需要对局域网开放时，请通过宿主防火墙/反向
  代理自行管控。

## 7. 排障

| 现象 | 处理 |
|---|---|
| 报"术语 'xmnnctl' 不会被识别为 cmdlet" | 当前目录不对：先确认当前目录是否含 `xmnnctl.ps1`，没有就进入含本 README 的交付包根目录再执行；SpecWeave 开发仓库内如需在交付目录外操作，改用 `offline-delivery/bin/relpack`（见 §2 执行位置） |
| 报 `Cannot connect to Podman` / `unable to connect to Podman socket` | Podman 后台虚拟机未启动：执行 `podman machine start`（或打开 Podman Desktop 等待托盘就绪）后重试原命令。新版脚本会在导入前直接拦截并给出同样提示 |
| `load` 提示 sha256 不符（底座归档或交付树归档） | 文件在拷贝中损坏：重新拷贝/获取交付包后再试；若 `payload/` 内归档是手工替换的，请向交付方索取完整文件 |
| 紧连接失败后又提示"导入的镜像中没有/版本不符" | 这是旧版脚本的**误导性次生报错**，真因是后台没连上；先按上一行启动机器并重试，不要改版本号 |
| `load` 报"版本不一致：.env 的 XMNN_VERSION=… 交付清单 version=…" | 这是**保护性拦截**：交付清单才是权威版本。按报错中的"修法"把 `.env` 的 `XMNN_VERSION` 改成清单里的版本后重试 |
| `load` 报"派生构建失败" | 构建全程离线，与网络无关。① 先看报错上方是否磁盘空间不足（派生镜像另需数 GB），清理后重跑 `load`（幂等）；② "载荷声明的依赖未在底座满足"＝构建日志里出现了以 `xmnn` 开头的 `pip check` 冲突行，属**底座与载荷制品不匹配**（交付方问题），把报错原文反馈给对接人员。注：不以 `xmnn` 开头的冲突行（如底座自带 conda 自身的元数据冲突）与本次交付无关，构建会照常继续 |
| `load` 报"交付包与镜像不匹配…Id 不一致" | `artifacts/` 内的归档与 `release.json` 不是同一批：重新完整获取交付包（两者必须成套） |
| `load` 后 `up` 仍起不来，报找不到镜像 | 核对 `.env` 的 `XMNN_VERSION` 与 `./xmnnctl version` 打印的"交付版本"是否一致；不一致时先改 `.env` 再 `load` |
| `up` 后 Jupyter 暂时打不开 | 首次启动约需 1 分钟初始化，脚本会自动等待；超时可用 `logs` 查看进度 |
| 忘记密码 / Token | 查看 `.env`；或 `init --force` 后 `down`、`up` |
| 端口被占用（`up` 预检拦截，或报 `bind: address already in use`） | 脚本会指出占用进程并给出处理方式：切换运行时所致 → 先在原运行时 `./xmnnctl -r <另一运行时> down`；其他程序占用或确需并存 → 修改 `.env` 的 `XMNN_SSH_PORT`/`XMNN_JUPYTER_PORT`（并存还需改 `XMNN_CONTAINER_NAME` 并使用独立目录与 `workspace/`）后重新 `up`。手工排查：`ss -ltnp \| grep ':2226'`（Windows：`Get-NetTCPConnection -LocalPort 2226 -State Listen`） |
| Podman 提示找不到 compose | 脚本会自动尝试 `~/.local/bin`（pipx/pip --user 安装位置）；仍失败时按报错提示安装 `podman-compose`（推荐 `pipx install podman-compose`）。WSL 非登录 shell 可先执行 `export PATH="$HOME/.local/bin:$PATH"` |
| Linux/macOS 执行报 `'bash\r': No such file or directory` | 脚本在拷贝中被改成了 Windows 行尾：Linux/WSL 执行 `sed -i 's/\r$//' xmnnctl`（macOS 用 `sed -i '' 's/\r$//' xmnnctl`），重新 `chmod +x xmnnctl` 后再试；或重新获取交付包 |
| SSH 客户端提示主机指纹不符 | 通常因在其他机器使用过同端口；确认安全后执行 `ssh-keygen -R "[localhost]:2226"` |
| **Docker-only 宿主**（只装了 Docker、没有 Podman） | **已知限制，不在支持范围**：本交付仅在 Podman 上验证。请在本机安装 Podman（含 `podman machine`）后再使用；控制脚本的 `--runtime docker` 选项仅作兼容保留，不保证可用 |

## 8. Windows 使用注意

- 请始终使用 `xmnnctl.ps1`；**不要**在 Git Bash 中运行同名 bash 脚本
  （路径转换会导致容器参数错误）。
- 建议交付包放置在**不含空格与中文**的路径下。
- 使用 Podman Machine 时，请确保对应后台程序已启动。

## 9. 小白词典与常见问题

### 9.1 名词小词典

| 你看到的词 | 人话解释 |
|---|---|
| 终端 / PowerShell | 输入文字命令的窗口；PowerShell 是 Windows 上的终端程序，本包要求 7.0 以上 |
| 命令 | 粘贴进终端、按回车执行的一句话，例如 `.\xmnnctl.ps1 up` |
| 容器 | "软件电脑"运行起来后的实例；可以启动（up）、停止（down），停止不影响你的文件 |
| 镜像 | "软件电脑"的模板；`load` 先把**底座模板**（不含交付树的空壳）导入 Podman，再把**载荷**装进去 |
| 底座 / 载荷 | 底座＝只有系统与依赖的"空壳模板"（约数 GB 归档）；载荷＝`xmnn_deploy_kit` 交付树（一个 `.tar.zst` 归档）。两者合成后才是能用的"软件电脑" |
| 交付树 | `xmnn_deploy_kit` 工具箱目录（含 `xmsdk` 任务工具、C++ 示例与离线资产）；装入后位于容器内 `/opt/xmnn_deploy_kit` |
| 派生镜像 | 底座装好交付树后生成的镜像，名字就是 `.env` 里的版本号（`localhost/xmnn-deploy-kit:<版本>`）；`up` 启动与 `smoke` 体检用的都是它 |
| `.env` | 一个普通文本配置文件，存着版本、端口、登录密码和 Token，记事本即可打开 |
| `workspace` 文件夹 | 交付包里的普通文件夹，等同于容器内的 `/workspace`；你的数据请放这里，`down` 不删除 |
| localhost 与端口（8894） | localhost 指"你自己这台电脑"，8894 是门牌号；浏览器访问 `localhost:8894` 即访问本机上的该服务 |
| Token | 一长串随机字符，相当于网页服务的入场密码 |
| 交付守卫（smoke） | 自动体检，逐项确认交付树各组件已正确落位 |

### 9.2 高频问题

- **出现红字/黄字是不是失败了？** 黄字 `[WARN]` 是提醒（如"请保存凭证"），可继续；只有红字 `[ERR ]` 且命令提前结束才是失败，对照 §7 排障表处理。
- **`load` 卡住、进度条几分钟不动？** 分两段：底座导入约数 GB，1-5 分钟正常；随后"派生构建载荷镜像"约 1-3 分钟（这一步没有进度条，只在结束时出现构建日志）。期间勿关终端；超过 10 分钟毫无变化再截图询问对接人员。
- **命令跑完后能关终端窗口吗？** 可以。服务在后台运行，关窗口不受影响；下次操作时重新在该文件夹打开终端即可。
- **电脑关机/重启后还要重做哪几步？** 先启动 Podman Machine，在交付包目录执行 `up` 一条命令即可；**不需要**重新 `init` 或 `load`（除非你删掉了导入的镜像）。
- **浏览器打不开 http://localhost:8894？** 先执行 `ps`，看到容器状态为 `Up`；首次启动请等待 1-3 分钟；仍打不开按 §7 用 `logs` 查看进度。
- **交付树在哪里？怎么用？** 已内置在容器内 `/opt/xmnn_deploy_kit`（与 `workspace` 挂载互不影响）；进入容器后在该目录按其自带 `README.md` 使用 `xmsdk`。
- **密码/Token 没保存怎么办？** 记事本打开 `.env` 即可查到；想换新的执行 `init --force`，随后依次执行 `down`、`up` 生效。
- **提示"执行策略"被拦截？** 复制代码块上方注释里的替代命令：`pwsh -ExecutionPolicy Bypass -File .\xmnnctl.ps1 <命令>`。这是一次性放行，不修改系统设置。
- **Linux 提示 Permission denied？** 先执行一次 `chmod +x xmnnctl`（仅需一次），再重新执行原命令。
- **报 `Cannot connect to Podman` 怎么办？** 后台虚拟机关着：执行 `podman machine start`，等待提示 started 后重新执行原命令；`init` 不需要后台，`load`/`up` 需要。电脑重启后通常也要先做这一步。
