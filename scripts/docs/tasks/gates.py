"""CI 质量门任务——封装 scripts/docs/ 下的检查脚本为 invoke 任务。

在 docs/ 目录下用法::

    invoke --search-root ../scripts/docs gates.utf8
    invoke --search-root ../scripts/docs gates.toctrees
    invoke --search-root ../scripts/docs gates.frontmatter
    invoke --search-root ../scripts/docs gates.all
"""
from pathlib import Path

from invoke import task

SCRIPTS = Path(__file__).resolve().parent.parent  # scripts/docs/tasks/gates.py → scripts/docs/
DOCS_ROOT = SCRIPTS.parents[1] / "docs"


@task
def utf8(c, self_test: bool = False):
    """检查 docs/ 下所有 Markdown 文件的 UTF-8 有效性。"""
    flag = " --self-test" if self_test else ""
    with c.cd(DOCS_ROOT):
        c.run(f"python {SCRIPTS / 'check-utf8.py'}{flag}")


@task
def toctrees(c, self_test: bool = False):
    """检查 docs/ 的 index.md/toctree 导航完整性。"""
    flag = " --self-test" if self_test else ""
    with c.cd(DOCS_ROOT):
        c.run(f"python {SCRIPTS / 'check-toctrees.py'}{flag}")


@task
def frontmatter(c, self_test: bool = False):
    """检查 docs/ 下 Markdown 文件的 frontmatter 合规性。"""
    flag = " --self-test" if self_test else ""
    with c.cd(DOCS_ROOT):
        c.run(f"python {SCRIPTS / 'check-frontmatter.py'}{flag}")


@task(default=True)
def all(c):
    """运行全部 CI 质量门（utf8 + toctrees + frontmatter）。"""
    with c.cd(DOCS_ROOT):
        c.run(f"python {SCRIPTS / 'check-utf8.py'}")
        c.run(f"python {SCRIPTS / 'check-toctrees.py'}")
        c.run(f"python {SCRIPTS / 'check-frontmatter.py'}")
