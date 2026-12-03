# Storybook Calendar Gift · 童话台历礼物

[English](README.en.md) · [Skill 入口](.agents/skills/storybook-calendar-gift/SKILL.md)

把一个人熟悉的小动作写进十二个月的童话，再排成可以翻阅、可以在日期格里盖章的台历。示例《借风的纸鸟》里，小穗总会把纸燕左边的翅尖再折一下。年初，这道折痕帮纸燕飞出窗外；到了年末，她凭它认出了朋友送回来的那只燕子。

![虚构样例《借风的纸鸟》的全年插画一览](examples/fictional/annual-2027/全年插画一览.jpg)

## 在 Codex 中使用

克隆仓库，用 Codex 打开仓库根目录。Skill 位于 `.agents/skills/storybook-calendar-gift/`。也可以把整个 Skill 文件夹复制到另一个项目的 `.agents/skills/` 下。

```text
用 $storybook-calendar-gift 做一本 2027 年的童话台历。先用虚构素材做一张月页：
主角喜欢收集落叶，习惯给捡到的叶子画地图。没有照片，生日也没有确认。
```

制作私人礼物时，只需告诉 Codex 想送给谁。它会从一件像对方的小事聊起，根据回答分轮补问，再和你核对人物小结与样页想法。在项目和 Git 工作树之外建立本地礼物目录，保存获准使用的照片、填好的问卷和成品。没有照片时可以先用物件或占位图；生日待确认就留空。

默认把主角写进童话奇幻故事，获准的照片用来保留本人神态。先看角色试画和一张带文案的月页，分别确认人物与画风，以及画里那件奇事和主角的反应。两方面都合意后再展开全年。也可明确指定生活写实方向。

委托整本时，每次回复后会沿用已有信息继续制作。看过样页后可以指出要修的细节，或确认展开十二个月；完成后可打开全年电子稿核对日期和版面。需要交印时，再按实物规格签样。

## 运行虚构样例

从仓库根目录执行。两个排版脚本只用 Python 3.9+ 标准库，生成带嵌入图片的单文件 HTML，可在浏览器离线打开。绘画是单独的创作步骤；这些命令使用随仓库提供的插画。

```sh
python -B .agents/skills/storybook-calendar-gift/scripts/month_page.py --check-year 2027
python -B .agents/skills/storybook-calendar-gift/scripts/month_page.py examples/no-photo/may.json examples/no-photo/preview.html --fictional
python -B .agents/skills/storybook-calendar-gift/scripts/year_book.py examples/fictional/annual-2027/book.json examples/fictional/annual-2027/preview.html --fictional
```

打开生成的 `preview.html`。第一份是无肖像、无生日标记的五月草样；第二份含封面和十二张月页。输出文件须与输入 JSON 同目录，并使用新文件名。`--fictional` 只用于完全虚构的材料。正式定制请在独立礼物目录运行，省略该参数。

## 自定义与验收

| 要做什么 | 从哪里开始 |
| --- | --- |
| 收集素材、确认授权和日期 | [空白问卷](.agents/skills/storybook-calendar-gift/references/intake.md) |
| 从爱好或习惯找到一个可画的情节 | [创意取材与选题](.agents/skills/storybook-calendar-gift/references/creative-direction.md) |
| 安排十二个月、记录人物参照、保留已认可的页面 | [全年故事模板](.agents/skills/storybook-calendar-gift/references/story-year.md) |
| 配置输入、校验日期、导出 PDF、试盖章 | [月页与交印核对清单](.agents/skills/storybook-calendar-gift/references/month-and-print.md) |

内置脚本生成周一开头的公历日期格，支持一项已确认生日及其印章。农历节日和其他纪念日须按目标年核对，另行加入礼物的日期层。浏览器可将全年 HTML 导出为电子 PDF；成品尺寸、出血、装订孔位和实物试盖仍需按印厂规格确认。
