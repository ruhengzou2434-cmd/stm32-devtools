"""配置管理 — 全局 + 项目级 YAML 配置读写。

加载优先级: 项目级 .stm32-config.yaml > 全局 ~/.stm32-config.yaml > 内置默认值
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

# ── 默认配置 ──────────────────────────────────────────────

DEFAULT_CONFIG: dict[str, Any] = {
    "build": {
        "toolchain": "arm-gcc",
        "generator": "makefile",
    },
    "flash": {
        "programmer": "stlink",
        "verify": True,
        "speed": 4000,
    },
    "serial": {
        "port": "auto",
        "baud": 115200,
        "data_bits": 8,
        "stop_bits": 1,
        "parity": "none",
        "flow_control": "none",
    },
}

GLOBAL_CONFIG_PATH = Path.home() / ".stm32-config.yaml"
PROJECT_CONFIG_NAME = ".stm32-config.yaml"


def _deep_merge(base: dict, override: dict) -> dict:
    """深度合并两个字典，override 覆盖 base。"""
    result = dict(base)
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def _load_yaml(path: Path) -> dict:
    """加载 YAML 文件，不存在则返回空字典。"""
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    return {}


def _save_yaml(path: Path, data: dict) -> None:
    """保存字典为 YAML 文件。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)


def _get_nested(d: dict, key_path: str) -> Any:
    """从嵌套字典中按点分隔路径取值，如 'build.toolchain'。"""
    keys = key_path.split(".")
    current = d
    for k in keys:
        if isinstance(current, dict) and k in current:
            current = current[k]
        else:
            raise KeyError(f"配置键不存在: {key_path}")
    return current


def _set_nested(d: dict, key_path: str, value: Any) -> None:
    """在嵌套字典中按点分隔路径设值。"""
    keys = key_path.split(".")
    current = d
    for k in keys[:-1]:
        if k not in current or not isinstance(current[k], dict):
            current[k] = {}
        current = current[k]
    # 尝试类型转换
    current[keys[-1]] = _coerce_value(value)


def _coerce_value(raw: str) -> Any:
    """将字符串转换为合适的类型。"""
    low = raw.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low == "none" or low == "null":
        return None
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        return float(raw)
    except ValueError:
        pass
    return raw


def load_config(project_root: Path | None = None) -> dict:
    """加载完整配置（默认 → 全局 → 项目）。"""
    config = dict(DEFAULT_CONFIG)
    global_cfg = _load_yaml(GLOBAL_CONFIG_PATH)
    config = _deep_merge(config, global_cfg)
    if project_root is not None:
        project_cfg = _load_yaml(Path(project_root) / PROJECT_CONFIG_NAME)
        config = _deep_merge(config, project_cfg)
    return config


def get(key_path: str, project_root: Path | None = None) -> Any:
    """获取配置值。"""
    config = load_config(project_root)
    return _get_nested(config, key_path)


def set_value(key_path: str, value: str, project_root: Path | None = None) -> None:
    """设置配置值（写入项目级配置文件）。"""
    target = Path(project_root) if project_root else Path.cwd()
    path = target / PROJECT_CONFIG_NAME
    current = _load_yaml(path)
    _set_nested(current, key_path, value)
    _save_yaml(path, current)


def show_config(project_root: Path | None = None) -> str:
    """返回格式化后的配置文本。"""
    config = load_config(project_root)
    return yaml.dump(config, allow_unicode=True, default_flow_style=False, sort_keys=False)
