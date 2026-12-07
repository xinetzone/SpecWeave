"""Mermaid 修复器模块。"""

from .base import BaseDiagramFixer
from .vscode_compat import VscodeCompatFixer
from .flowchart import FlowchartFixer
from .state_diagram import StateDiagramFixer
from .sequence_diagram import SequenceDiagramFixer
from .class_diagram import ClassDiagramFixer
from .er_diagram import ErDiagramFixer
from .mindmap import MindmapFixer
from .generic import PieFixer, GanttFixer, GenericFixer

__all__ = [
    "BaseDiagramFixer",
    "VscodeCompatFixer",
    "FlowchartFixer",
    "StateDiagramFixer",
    "SequenceDiagramFixer",
    "ClassDiagramFixer",
    "ErDiagramFixer",
    "MindmapFixer",
    "PieFixer",
    "GanttFixer",
    "GenericFixer",
]
