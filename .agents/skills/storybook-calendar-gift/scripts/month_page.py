"""Render a local, self-contained story calendar proof. Python 3.9+."""
import argparse
import base64
import calendar
import json
import re
from datetime import date, timedelta
from html import escape
from pathlib import Path
from string import Template

SKILL = Path(__file__).resolve().parents[1]
PROJECT = SKILL.parents[2] if SKILL.parent.parts[-2:] == (".agents", "skills") else SKILL
WEEK = calendar.Calendar(firstweekday=calendar.MONDAY)
WEEKDAYS = "一二三四五六日"
MONTHS = "January February March April May June July August September October November December".split()


def check_year(year):
    if type(year) is not int or not 2 <= year <= 9998:
        raise ValueError("年份须为 2 至 9998 的整数")
    previous = date(year - 1, 12, 31)
    count = 0
    for month in range(1, 13):
        for week in WEEK.monthdayscalendar(year, month):
            for column, day in enumerate(week):
                if not day:
                    continue
                current = date(year, month, day)
                if current != previous + timedelta(days=1) or current.isoweekday() != column + 1:
                    raise ValueError("星期或相邻日期不连续")
                previous = current
                count += 1
        if (previous + timedelta(days=1)).day != 1:
            raise ValueError("月末不完整")
    if previous + timedelta(days=1) != date(year + 1, 1, 1):
        raise ValueError("年末不完整")
    return count


def confirmed_birthday(info, year):
    status = info.get("status")
    if status == "unknown":
        return None
    value = info.get("month_day")
    if status != "confirmed" or not isinstance(value, str) or not re.fullmatch(r"[0-9]{2}-[0-9]{2}", value):
        raise ValueError("确认生日须填写准确的 MM-DD；未确认请用 unknown")
    return date.fromisoformat(f"{year:04d}-{value}")


def image_uri(directory, name):
    if not name:
        return ""
    relative = Path(name)
    path = (directory / relative).resolve()
    if relative.is_absolute() or not path.is_relative_to(directory):
        raise ValueError("图片须在输入文件所在目录内，用相对路径")
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(path.suffix.lower())
    if not mime:
        raise ValueError("图片格式须为 PNG、JPEG 或 WebP")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def month_rows(year, month, birthday, stamp):
    rows = []
    for week in WEEK.monthdayscalendar(year, month):
        cells = []
        for day in week:
            if not day:
                cells.append('<td class="empty"></td>')
                continue
            current = date(year, month, day)
            seal = f'<img class="seal" src="{stamp}" alt="生日印章">' if current == birthday and stamp else ""
            cells.append(f'<td>{seal}<time datetime="{current.isoformat()}">{day}</time></td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return "\n".join(rows)


def month_fields(data, directory, fictional):
    year, month = data["year"], data["month"]
    check_year(year)
    if type(month) is not int or not 1 <= month <= 12:
        raise ValueError("月份须为 1 至 12 的整数")
    birthday = confirmed_birthday(data.get("birthday", {"status": "unknown"}), year)
    art = image_uri(directory, data.get("art"))
    alt = data.get("art_alt", "").strip()
    if art and not alt:
        raise ValueError("请填写插画的 art_alt 描述")
    picture = (f'<img class="art" src="{art}" alt="{escape(alt, quote=True)}">' if art else
               '<div class="placeholder"><span>插画占位</span><small>无肖像草样</small></div>')
    stamp = ""
    notice = ""
    if birthday and birthday.month == month:
        stamp = image_uri(directory, data.get("stamp"))
        if not stamp:
            notice = " · 待补原印章"
    fields = {}
    for key in ("book", "title", "story"):
        value = data[key]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"请填写 {key}")
        fields[key] = escape(value.strip())
    return dict(
        **fields, art=picture, year=year, month=month, month_num=f"{month:02d}",
        en_month=MONTHS[month - 1], weekdays="".join(f'<th scope="col">{w}</th>' for w in WEEKDAYS),
        rows=month_rows(year, month, birthday, stamp), notice=notice,
        edition="虚构试跑 · " if fictional else "",
    )


def make_page(data, directory, fictional):
    template = Template((SKILL / "assets" / "month.html").read_text(encoding="utf-8"))
    return template.substitute(month_fields(data, directory, fictional))


def render(source, output, fictional, build=make_page):
    directory = source.resolve().parent
    output = output.resolve()
    if output.parent != directory or output.suffix.lower() != ".html":
        raise ValueError("请把 .html 新文件保存在输入文件同目录")
    if directory.is_relative_to(SKILL):
        raise ValueError("素材和作品须保存在 Skill 目录之外")
    if not fictional and (directory.is_relative_to(PROJECT) or
                          any((p / ".git").exists() for p in (directory, *directory.parents))):
        raise ValueError("真实礼物须使用项目及 Git 工作树之外的独立本地目录")
    data = json.loads(source.read_text(encoding="utf-8-sig"))
    page = build(data, directory, fictional)
    with output.open("x", encoding="utf-8") as dest:
        dest.write(page)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument("output", nargs="?", type=Path)
    parser.add_argument("--fictional", action="store_true", help="只用于完全虚构的示例")
    parser.add_argument("--check-year", type=int, metavar="YEAR")
    args = parser.parse_args()
    try:
        if args.check_year is not None and args.input is None and args.output is None:
            count = check_year(args.check_year)
            print(f"{args.check_year}: {count} days, 12 month ends, year boundaries and weekdays OK")
        elif args.input and args.output and args.check_year is None:
            render(args.input, args.output, args.fictional)
        else:
            parser.error("请指定 --check-year YEAR 或者 输入.json 输出.html")
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
