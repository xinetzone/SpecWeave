# payload/Dockerfile —— XMNN Deploy Kit 载荷（交付树归档）派生构建入口【客户机执行】
# ------------------------------------------------------------
# 定位：底座镜像 localhost/xmnn-deploy-kit:base-<形态> **不含交付树**（只有 podman +
# podman-compose + zstd + 底座守卫脚本、以及保留在底座内的树守卫脚本）；客户拿到
# 交付包后由 xmnnctl load 用本文件把随包交付树归档 xmnn-deploy-kit.tar.zst 解压装入
# 底座，产出派生镜像 localhost/xmnn-deploy-kit:<交付版本>——该 tag 与 compose.yaml 的
# ${XMNN_VERSION} 逐字一致，故 compose 无需改动。
#
# 构建上下文 = 本目录（payload/）：只送交付树归档（约 1.4 GB），
# 绝不把同级 artifacts/ 的底座归档送进 build（避免无谓的上下文拷贝）。
# 由 xmnnctl 下发：--build-arg BASE_IMAGE=<底座 ref> --build-arg PAYLOAD_VERSION=<交付版本>；
# 产物 tag 由 xmnnctl 用 -t 指定，本文件不打 tag。
#
# 三条硬约束：
#   1) 完全离线：本载荷是**目录树归档**，不做任何 `pip install`（与 wheel 载荷产品不同，
#      故不涉及 wheel 载荷的 `--no-index --no-deps` 选项）——只解压归档，无外部依赖；
#   2) 不改 ENTRYPOINT/CMD/WORKDIR：派生只是"加一层载荷"，服务契约沿用底座
#      （tini -> entrypoint.sh -> supervisord）；
#   3) 失败即构建失败：树守卫（root + devuser 双身份）与依赖区间校验（pip check）任一
#      不过即中止——不产出 tag，客户机上不会出现半成品镜像。
#      ⚠️ pip check 的判据必须**限定在载荷相关冲突**上：底座的 conda 自身带有与载荷
#      无关的既有元数据冲突（真机实测 `conda 26.7.2 has requirement ruamel-yaml<0.19,
#      >=0.11.14, but you have ruamel-yaml 0.19.1`），若要求 pip check 整体 exit 0，
#      派生构建会在任何客户机上 100% 失败。故此处先完整打印全部冲突供人查阅，只有以
#      xmnn 开头的冲突行（＝载荷相关依赖在底座缺失或版本不符）才判定为交付失败。
# ------------------------------------------------------------

ARG BASE_IMAGE=localhost/xmnn-deploy-kit:base-cpu
FROM ${BASE_IMAGE}

# FROM 之前声明的 ARG 不能用于 LABEL/RUN，须在 FROM 之后重新声明
ARG BASE_IMAGE
ARG PAYLOAD_VERSION

LABEL org.specweave.component="xmnn-deploy-kit-payload" \
      org.specweave.layer="xmnn-deploy-kit-tree-payload" \
      org.specweave.payload-version="${PAYLOAD_VERSION}" \
      org.specweave.payload-abi="cp314t" \
      org.specweave.base-image="${BASE_IMAGE}"

# 交付树归档（payload/.gitignore 只放行本归档；交付流水线每次 stage 一个）
COPY xmnn-deploy-kit.tar.zst /tmp/payload/

# 解压交付树到 /opt/xmnn_deploy_kit + 双身份树守卫 + pip check
# 解压路径刻意选在 /opt（而非 /workspace）：compose 运行期把宿主 ./workspace 挂到
# /workspace，若把树烘焙在 /workspace 下会被该挂载遮蔽，容器内看不到交付树。
RUN /bin/bash -lc 'set -euo pipefail ; \
    ARC="$(ls /tmp/payload/xmnn-deploy-kit.tar.zst | head -1)" ; \
    echo "[payload] extracting delivery tree: $ARC" ; \
    mkdir -p /opt/xmnn_deploy_kit ; \
    zstd -dc "$ARC" | tar -xf - -C /opt/xmnn_deploy_kit ; \
    chmod -R a+rX /opt/xmnn_deploy_kit ; \
    rm -rf /tmp/payload ; \
    echo "[payload] tree smoke (root)" ; \
    /opt/conda/bin/python /opt/deploykit-smoke/_tree_smoke.py ; \
    echo "[payload] tree smoke (devuser)" ; \
    su -s /bin/bash devuser -c "cd /opt/deploykit-smoke && /opt/conda/bin/python _tree_smoke.py" ; \
    echo "[payload] dependency interval check (pip check)" ; \
    /opt/conda/bin/python -m pip check > /tmp/pipcheck.txt 2>&1 || true ; \
    cat /tmp/pipcheck.txt ; \
    if grep -Eq "^xmnn[[:space:]]" /tmp/pipcheck.txt ; then \
      echo "[payload] FAIL: 载荷声明的依赖未在底座满足（见上方 pip check 输出）" ; \
      exit 1 ; \
    fi ; \
    echo "[payload] no xmnn-related dependency conflict" ; \
    rm -f /tmp/pipcheck.txt ; \
    find /opt/deploykit-smoke -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null ; \
    find /opt/deploykit-smoke -type f -name "*.pyc" -delete 2>/dev/null ; \
    echo "########################################################################" ; \
    echo "# XMNN-DEPLOY-KIT PAYLOAD INSTALLED" ; \
    echo "# payload : $ARC" ; \
    echo "# treeroot: /opt/xmnn_deploy_kit" ; \
    echo "# version : ${PAYLOAD_VERSION}" ; \
    echo "# base    : ${BASE_IMAGE}" ; \
    echo "########################################################################"'
