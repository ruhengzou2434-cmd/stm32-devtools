"""CLI entry point for stm32-devtools."""

import click

from stm32_devtools import __version__


@click.group()
@click.version_option(__version__, prog_name="stm32-devtools")
def cli():
    """STM32 嵌入式开发效率工具。"""
    pass


# ── project ──

@cli.group()
def project():
    """项目模型与配置管理。"""
    pass

@project.command()
@click.argument("path", type=click.Path(exists=True), default=".")
def init(path):
    """从 .ioc 文件初始化项目模型。"""
    click.echo(f"[project] init from: {path} (V0.1-05 待实现)")

@project.command()
def status():
    """显示当前项目概要。"""
    click.echo("(V0.1-10 待实现)")

@project.command()
def files():
    """列出文件树及类型标注。"""
    click.echo("(V0.1-10 待实现)")


# ── ioc ──

@cli.group()
def ioc():
    """.ioc 文件解析与操作。"""
    pass

@ioc.command()
def parse():
    """解析 .ioc 内容。"""
    click.echo("(V0.1-05 待实现)")

@ioc.command()
@click.argument("old")
@click.argument("new")
def diff(old, new):
    """对比两次 .ioc 差异。"""
    click.echo(f"[ioc] diff {old} vs {new} (V0.4-12 待实现)")


# ── build ──

@cli.group(invoke_without_command=True)
@click.option("--toolchain", default="arm-gcc", help="arm-gcc | cubeide | keil | iar")
@click.option("--generator", default="makefile", help="makefile | cmake")
@click.option("--project", "project_path", default=".", help="项目路径")
@click.option("--verbose", is_flag=True)
@click.option("--clean", is_flag=True)
@click.pass_context
def build(ctx, toolchain, generator, project_path, verbose, clean):
    """编译 STM32 项目 (多工具链)。"""
    if ctx.invoked_subcommand is None:
        click.echo(f"[build] toolchain={toolchain} generator={generator} path={project_path}")
        click.echo("(V0.1-18 待实现)")

@build.command()
def size():
    """仅显示固件体积。"""
    click.echo("(V0.1-22 待实现)")


# ── flash ──

@cli.group(invoke_without_command=True)
@click.option("--programmer", default="stlink", help="stlink | jlink | daplink | dfu")
@click.option("--verify", is_flag=True, help="烧录后校验")
@click.option("--speed", type=int, default=4000, help="SWD 时钟频率 (kHz)")
@click.pass_context
def flash(ctx, programmer, verify, speed):
    """烧录固件到目标芯片。"""
    if ctx.invoked_subcommand is None:
        click.echo(f"[flash] programmer={programmer} verify={verify}")
        click.echo("(V0.1-28 待实现)")

@flash.command()
def options():
    """读取 Option Bytes。"""
    click.echo("(V0.1-30 待实现)")


# ── serial ──

@cli.group(invoke_without_command=True)
@click.option("--port", default="auto", help="COM3 或 auto")
@click.option("--baud", type=int, default=115200)
@click.option("--output", default=None, help="日志输出文件")
@click.pass_context
def serial(ctx, port, baud, output):
    """串口抓取与日志解析。"""
    if ctx.invoked_subcommand is None:
        click.echo(f"[serial] port={port} baud={baud}")
        click.echo("(V0.1-33 待实现)")

@serial.command()
@click.argument("logfile", type=click.Path(exists=True))
def parse(logfile):
    """解析已有日志文件。"""
    click.echo(f"[serial] parse {logfile} (V0.4-10 待实现)")


# ── diagnose ──

@cli.group()
def diagnose():
    """硬件故障诊断。"""
    pass

@diagnose.command()
def fault():
    """触发一次故障诊断（需 SWD）。"""
    click.echo("(V0.2-07 待实现)")

@diagnose.command()
def stack():
    """检查任务栈使用情况。"""
    click.echo("(V0.2-09 待实现)")


# ── monitor ──

@cli.group()
def monitor():
    """运行时监控。"""
    pass

@monitor.command()
@click.option("--os", "os_name", default="freertos", help="freertos | zephyr")
def rtos(os_name):
    """实时显示 RTOS 任务状态。"""
    click.echo(f"[monitor] os={os_name} (V0.3-18 待实现)")

@monitor.command()
def reset_cause():
    """读取上次复位原因。"""
    click.echo("(V0.3-19 待实现)")


# ── resources ──

@cli.group()
def resources():
    """外设资源冲突检测。"""
    pass

@resources.command()
def check():
    """检测外设资源冲突。"""
    click.echo("(V0.3-12 待实现)")


# ── compat ──

@cli.group()
def compat():
    """中间件兼容性矩阵。"""
    pass

@compat.command()
@click.argument("chip")
@click.argument("middlewares", nargs=-1)
def check(chip, middlewares):
    """验证中间件兼容性。"""
    click.echo(f"[compat] chip={chip} mw={list(middlewares)} (V0.2-14 待实现)")

@compat.command()
@click.argument("chip")
def list(chip):
    """列出芯片已验证的中间件。"""
    click.echo(f"[compat] list {chip} (V0.2-15 待实现)")


# ── config ──

@cli.group()
def config():
    """全局与项目配置管理。"""
    pass

@config.command()
@click.option("--project", "project_path", default=".", help="项目路径")
def show(project_path):
    """显示当前配置（默认→全局→项目逐层合并）。"""
    import os
    from stm32_devtools.config import show_config, GLOBAL_CONFIG_PATH, PROJECT_CONFIG_NAME

    target = os.path.abspath(project_path)
    click.echo(f"全局配置: {GLOBAL_CONFIG_PATH}")
    click.echo(f"项目配置: {target}\\{PROJECT_CONFIG_NAME}")
    click.echo("─" * 40)
    click.echo(show_config(Path(target)))

@config.command()
@click.argument("key")
@click.argument("value")
@click.option("--project", "project_path", default=".", help="项目路径")
def set(key, value, project_path):
    """修改配置项，写入项目级 .stm32-config.yaml。
    
    \b
    示例:
      stm32 config set build.toolchain arm-gcc
      stm32 config set flash.verify true
      stm32 config set serial.baud 921600
    """
    import os
    from stm32_devtools.config import set_value, PROJECT_CONFIG_NAME

    target = os.path.abspath(project_path)
    set_value(key, value, Path(target))
    click.echo(f"[config] {key} = {value}  →  {target}\\{PROJECT_CONFIG_NAME}")

from pathlib import Path