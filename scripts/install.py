#!/usr/bin/env python3
"""Install selected skill packs from this repository into a project's skill directory."""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
LICENSE = ROOT / "licenses/mattpocock-skills-MIT.txt"

PACK_ORDER = ("core", "upstream", "boundary", "notion")
PACK_DESCRIPTIONS = {
    "core": "Cav 通用核心技能（开源核心，默认安装，不依赖特定平台）",
    "upstream": "尚未改造的 Matt Pocock 原版英文技能（MIT 许可，按需安装）",
    "boundary": "边界待解耦技能（过渡桶，含 Notion/to-pm 耦合，待重构解耦）",
    "notion": "Notion 强绑定自用套件（团队/维护者自用，不推荐社区默认安装）",
}
MIT_PACKS = {"core", "upstream", "boundary"}


def discover_packs():
    packs = {}
    for pack in PACK_ORDER:
        pack_dir = SOURCE / pack
        if not pack_dir.is_dir():
            continue
        skills = sorted(
            p.parent.name
            for p in pack_dir.glob("*/SKILL.md")
            if p.is_file()
        )
        packs[pack] = skills
    return packs


def parse_packs(raw_packs):
    if not raw_packs:
        return ["core"]
    selected = []
    for item in raw_packs:
        for token in item.split(","):
            name = token.strip()
            if not name:
                continue
            if name == "all":
                for p in PACK_ORDER:
                    if p not in selected:
                        selected.append(p)
            elif name in PACK_ORDER:
                if name not in selected:
                    selected.append(name)
            else:
                valid = ", ".join((*PACK_ORDER, "all"))
                raise ValueError(f"未知技能包 {name!r}。可选值：{valid}")
    if not selected:
        raise ValueError("未指定有效技能包。")
    return selected


def collect_files(selected_packs):
    files = {}
    skill_count = 0
    for pack in selected_packs:
        pack_dir = SOURCE / pack
        if not pack_dir.is_dir():
            raise ValueError(f"技能包目录缺失：skills/{pack}")
        for skill_md in sorted(pack_dir.glob("*/SKILL.md")):
            skill_dir = skill_md.parent
            skill_name = skill_dir.name
            skill_count += 1
            for src in sorted(skill_dir.rglob("*")):
                if not src.is_file() or src.name == ".DS_Store" or "__pycache__" in src.parts:
                    continue
                rel = Path(skill_name) / src.relative_to(skill_dir)
                if rel in files:
                    raise ValueError(f"技能文件冲突：{rel}")
                files[rel] = src

    if not skill_count:
        raise ValueError("所选技能包不包含任何技能，请检查仓库完整性。")

    if any(pack in MIT_PACKS for pack in selected_packs):
        if not LICENSE.is_file():
            raise ValueError("缺少上游许可文件：licenses/mattpocock-skills-MIT.txt")
        files[Path("LICENSE-mattpocock-skills-MIT.txt")] = LICENSE

    return skill_count, files


def install(target, selected_packs, check_only):
    target = target.expanduser().resolve()
    if target == SOURCE or SOURCE in target.parents or target in SOURCE.parents:
        raise ValueError("请选择业务项目的技能目录，安装目标与技能源码重叠。")

    skill_count, files = collect_files(selected_packs)

    missing = []
    conflicts = []
    for rel, source in files.items():
        dest = target / rel
        if dest.resolve() != dest or (dest.exists() and not dest.is_file()):
            conflicts.append(str(rel))
        elif dest.is_file():
            if dest.read_bytes() != source.read_bytes():
                conflicts.append(str(rel))
        elif any(parent.exists() and not parent.is_dir() for parent in dest.parents):
            conflicts.append(str(rel))
        else:
            missing.append(rel)

    if conflicts:
        raise ValueError("以下路径已有不同内容或链接。请先比较并合并或备份移出：\n" + "\n".join(conflicts))
    if check_only and missing:
        raise ValueError("安装目录缺少以下文件：\n" + "\n".join(map(str, missing)))

    for rel in missing:
        dest = target / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        with files[rel].open("rb") as source:
            output = dest.open("xb")
            try:
                with output:
                    shutil.copyfileobj(source, output)
                shutil.copymode(files[rel], dest)
            except (OSError, KeyboardInterrupt):
                dest.unlink()
                raise

    pack_label = ", ".join(selected_packs)
    print(f"技能包：{pack_label}（{skill_count} 项技能，{len(files)} 个文件）")
    print(f"目标目录：{target}")
    if "notion" in selected_packs:
        print("提示：已包含 notion 团队自用套件（强依赖 Notion MCP 与团队布局）。")
    if check_only:
        print("全部文件均与当前技能库一致。")
    else:
        print(f"新增 {len(missing)} 个文件。请在 Agent 中打开目标项目。")


def print_list():
    packs = discover_packs()
    for pack in PACK_ORDER:
        skills = packs.get(pack, [])
        default_tag = " [默认]" if pack == "core" else ""
        print(f"- {pack}{default_tag} ({len(skills)} 项)：{PACK_DESCRIPTIONS[pack]}")
        if skills:
            print("  " + ", ".join(skills))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="按包把技能平铺安装到指定目录（默认仅安装开源核心 core），保留已有文件。"
    )
    parser.add_argument("target", nargs="?", type=Path, help="Agent 从中发现各个技能的目录，如 .dsh/skills 或 .agents/skills")
    parser.add_argument(
        "--pack",
        action="append",
        help="选择要安装的技能包，支持逗号分隔或重复传入：core（默认）、upstream、boundary、notion、all",
    )
    parser.add_argument("--check", action="store_true", help="仅核对已安装文件与当前源码")
    parser.add_argument("--list", action="store_true", help="列出可用技能包及其包含的技能")
    args = parser.parse_args()

    try:
        if args.list:
            print_list()
            sys.exit(0)
        if args.target is None:
            parser.error("请提供安装目标目录，或使用 --list 查看可用技能包。")
        selected = parse_packs(args.pack)
        install(args.target, selected, args.check)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
