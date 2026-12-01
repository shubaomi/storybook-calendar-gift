"""Assemble a local offline cover and twelve month pages from a single UTF-8 brief."""
import argparse
from html import escape
from pathlib import Path
from string import Template

from month_page import SKILL, image_uri, month_fields, render


MONTH_SHEET = Template("""
<article class="sheet month" id="m${month_num}" aria-labelledby="t${month_num}">
  <header class="running"><span>$book</span><span>$year 童话台历</span></header>
  <div class="spread">
    <div class="scene">$art
      <h2 id="t${month_num}">$title</h2>
      <p class="story">$story</p>
    </div>
    <div class="calendar">
      <div class="monthhead"><strong>$month_num</strong><span>月</span><i lang="en">$en_month</i></div>
      <table aria-label="$year 年 $month 月，周一至周日"><thead><tr>$weekdays</tr></thead><tbody>$rows</tbody></table>
    </div>
  </div>
  <footer><span>$status$notice</span><span>$month_num / 12</span></footer>
</article>""")


def make_book(data, directory, fictional):
    months = data["months"]
    if (not isinstance(months, list) or len(months) != 12 or
            any(item.get("month") != i for i, item in enumerate(months, 1))):
        raise ValueError("请按 1 至 12 月顺序提供完整的十二个月")
    shared = {key: data[key] for key in ("year", "book", "birthday", "stamp") if key in data}
    status = ("虚构礼物样本 · " if fictional else "") + "电子预览"
    pages = []
    for item in months:
        # The gift has one year, one birthday and one stamp across all twelve pages.
        page = {key: item[key] for key in ("month", "title", "story", "art", "art_alt") if key in item}
        fields = month_fields({**page, **shared}, directory, fictional)
        pages.append(MONTH_SHEET.substitute(fields, status=status))
    cover = image_uri(directory, data.get("cover_art"))
    cover_alt = data.get("cover_alt", "").strip()
    if cover and not cover_alt:
        raise ValueError("请填写封面插画的 cover_alt 描述")
    picture = f'<img src="{cover}" alt="{escape(cover_alt)}">' if cover else ""
    jumps = "".join(f'<a href="#m{i:02d}">{i}月</a>' for i in range(1, 13))
    cover_lines = "".join(f"<p>{escape(line)}</p>" for line in data.get("dedication", "").splitlines() if line.strip())
    template = Template((SKILL / "assets" / "book.html").read_text(encoding="utf-8"))
    return template.substitute(
        book=escape(data["book"]), year=data["year"], status=status, jumps=jumps,
        dedication=cover_lines, cover_art=picture, pages="\n".join(pages),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fictional", action="store_true", help="仅用于全册均为虚构素材的样本")
    args = parser.parse_args()
    try:
        render(args.input, args.output, args.fictional, build=make_book)
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
