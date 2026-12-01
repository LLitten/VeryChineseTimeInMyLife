"""Simple diagrams for lesson pages, drawn as inline SVG.

Use one in a lesson (lessons/*.md or grammar/*.md) with a line inside a section or sub-section:
    visual: compass
It is drawn after the explanation, before the word list. Colors come from the page's CSS
variables, so diagrams follow light and dark mode. Labels are characters with pinyin and no
English: the picture carries the meaning. Every label must be a word in vocab.csv.

To add a diagram: write a function returning (svg_body, viewBox, caption, alt) and add it to VISUALS.
"""
import html


def esc(s):
    return html.escape(s, quote=True)


def label(x, y, zh, py, cls=""):
    """Characters with pinyin underneath, centered on x; y is the characters' baseline."""
    return (f'<text class="vz{cls}" x="{x}" y="{y}">{esc(zh)}</text>'
            f'<text class="vp" x="{x}" y="{y + 17}">{esc(py)}</text>')


def tag(x, y, zh, py):
    """An accent-colored annotation: characters and pinyin on one line."""
    return (f'<text class="vt" x="{x}" y="{y}">{esc(zh)}<tspan class="vtp" dx="4">{esc(py)}</tspan></text>')


def arrow(x1, y1, x2, y2, mid):
    return f'<line class="va" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#{mid})"/>'


def marker(mid):
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path class="vhl" d="M0 0 L10 5 L0 10 z"/></marker></defs>')


def compass():
    m = "ah-compass"
    body = [marker(m),
            '<circle class="vl" cx="150" cy="130" r="70"/>',
            '<line class="vl" x1="150" y1="60" x2="150" y2="200"/><line class="vl" x1="80" y1="130" x2="220" y2="130"/>',
            '<path class="vhl" d="M150 72 L140 130 L160 130 z"/><path class="vmf" d="M150 188 L140 130 L160 130 z"/>',
            label(150, 32, "北", "běi"), label(150, 226, "南", "nán"),
            label(252, 134, "东", "dōng"), label(48, 134, "西", "xī")]
    return body, "0 0 300 255", "The four directions. Chinese lists them as 东南西北 (east, south, west, north).", \
        "Compass: 北 north at the top, 南 south at the bottom, 东 east on the right, 西 west on the left."


def box_positions():
    body = ['<rect class="vbx" x="120" y="110" width="100" height="80" rx="4"/>',
            '<circle class="vhl" cx="170" cy="134" r="8"/>',
            '<text class="vz sm" x="170" y="168">里面</text><text class="vp" x="170" y="183">lǐmiàn</text>',
            '<circle class="vhl" cx="170" cy="100" r="8"/>', label(170, 64, "上面", "shàngmiàn"),
            '<circle class="vhl" cx="170" cy="200" r="8"/>', label(170, 232, "下面", "xiàmiàn"),
            '<circle class="vhl" cx="100" cy="150" r="8"/>', label(52, 148, "左边", "zuǒbiān"),
            '<circle class="vhl" cx="240" cy="150" r="8"/>', label(288, 148, "右边", "yòubiān"),
            '<circle class="vhl" cx="290" cy="40" r="8"/>', label(290, 76, "外面", "wàimiàn")]
    return body, "0 0 340 260", "Each dot's place compared with the box.", \
        "A box with dots: inside it 里面, on top 上面, under it 下面, left 左边, right 右边, and away from it 外面."


def facing():
    m = "ah-facing"
    body = [marker(m),
            '<ellipse class="vbx" cx="150" cy="146" rx="42" ry="16"/>',
            '<circle class="vsoft" cx="150" cy="140" r="18"/>',
            '<path class="vhl" d="M150 114 L143 125 L157 125 z"/>',
            arrow(150, 108, 150, 62, m), arrow(150, 168, 150, 212, m),
            arrow(104, 146, 66, 146, m), arrow(196, 146, 234, 146, m),
            label(150, 30, "前面", "qiánmiàn"), label(150, 238, "后面", "hòumiàn"),
            label(34, 144, "左边", "zuǒbiān"), label(266, 144, "右边", "yòubiān")]
    return body, "0 0 300 262", "Seen from above: the person faces 前面.", \
        "A person seen from above, facing up. Ahead is 前面, behind is 后面, their left is 左边, their right is 右边."


def street():
    def bld(x, y, zh, py, cls="vbx"):
        return f'<rect class="{cls}" x="{x}" y="{y}" width="90" height="62" rx="4"/>' + label(x + 45, y + 30, zh, py)
    body = [tag(65, 24, "旁边", "pángbiān"), tag(180, 24, "中间", "zhōngjiān"),
            bld(20, 36, "银行", "yínháng"), bld(135, 36, "商店", "shāngdiàn", "vbx vsoft"), bld(250, 36, "医院", "yīyuàn"),
            '<rect class="vroad" x="0" y="114" width="296" height="48"/>',
            '<line class="vdash" x1="8" y1="138" x2="290" y2="138"/>',
            '<line class="vend" x1="298" y1="108" x2="298" y2="168"/>',
            label(330, 134, "尽头", "jìntóu", " sm"),
            bld(135, 178, "超市", "chāoshì"),
            tag(180, 266, "对面", "duìmiàn")]
    return body, "0 0 360 280", "Compared with the tinted 商店: 银行 is beside it (旁边), 超市 is across from it (对面), and 商店 is in the middle (中间).", \
        "A street. Top row: 银行, 商店, 医院. 商店 is in the middle (中间); 银行 is beside it (旁边). " \
        "Across the road from 商店 is 超市 (对面). The road ends at the right (尽头)."


def me(x, y):
    """The speaker: an accent circle with 我 in it."""
    return f'<circle class="vhl" cx="{x}" cy="{y}" r="16"/><text class="vme" x="{x}" y="{y + 6}">我</text>'


def go_arrow(x1, y1, x2, y2, mid, toward):
    """Solid accent arrow for 来 (toward the speaker), dashed grey for 去 (away)."""
    cls = "va" if toward else "va vaway"
    return f'<line class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-end="url(#{mid}{"" if toward else "g"})"/>'


def markers(mid):
    return (marker(mid) + f'<defs><marker id="{mid}g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path class="vmf" d="M0 0 L10 5 L0 10 z"/></marker></defs>')


def come_go():
    m = "ah-comego"
    body = [markers(m), me(60, 110),
            label(60, 158, "这里", "zhèlǐ"),
            '<line class="vend" x1="300" y1="88" x2="300" y2="134"/><path class="vhl" d="M300 88 L326 97 L300 106 z"/>',
            label(305, 158, "那里", "nàlǐ"),
            go_arrow(282, 80, 92, 80, m, True), label(187, 54, "来", "lái"),
            go_arrow(92, 140, 282, 140, m, False), label(187, 172, "去", "qù")]
    return body, "0 0 360 200", "来 comes toward the speaker (我). 去 goes away from them. Solid arrows are 来, dashed are 去.", \
        "The speaker 我 stands at 这里 (here) on the left; a flag marks 那里 (there) on the right. " \
        "A solid arrow from there to the speaker is 来; a dashed arrow from the speaker to there is 去."


def trip():
    m = "ah-trip"
    body = [marker(m),
            '<path class="vbx" d="M28 88 L70 52 L112 88 L112 148 L28 148 z"/>', label(70, 118, "家", "jiā"),
            '<rect class="vbx" x="250" y="62" width="84" height="86" rx="4"/>', label(292, 108, "学校", "xuéxiào"),
            arrow(118, 82, 242, 82, m), tag(180, 70, "去", "qù"),
            '<circle class="vhl" cx="250" cy="82" r="6"/>', tag(292, 50, "到", "dào"),
            f'<path class="va vcurve" d="M250 156 Q180 206 118 156" marker-end="url(#{m})"/>', tag(184, 206, "回", "huí")]
    return body, "0 0 360 218", "去学校 (set off for school), 到学校 (arrive), 回家 (go back home).", \
        "A house 家 on the left and a school 学校 on the right. An arrow from home to school is 去; " \
        "a dot where it reaches the school is 到; a curved arrow back home is 回."


def two_panels(name, panels, caption, alt):
    """Two stacked scenes that differ only in where the speaker stands."""
    body = [markers(name)]
    for i, draw in enumerate(panels):
        body.append(f'<g transform="translate(0 {i * 170})">' + "".join(draw(name)) + "</g>")
    body.append('<line class="vl" x1="10" y1="165" x2="350" y2="165" stroke-dasharray="4 6"/>')
    return body, "0 0 360 335", caption, alt


def up_down():
    def scene(speaker_up):
        def draw(m):
            out = ['<rect class="vbx" x="20" y="14" width="130" height="136" rx="4"/>',
                   '<line class="vl" x1="20" y1="82" x2="150" y2="82"/>',
                   label(62, 46, "楼上", "lóushàng"), label(62, 114, "楼下", "lóuxià"),
                   me(122, 48 if speaker_up else 116),
                   go_arrow(190, 140, 190, 22, m, speaker_up), go_arrow(275, 22, 275, 140, m, not speaker_up)]
            out += [label(232, 76, "上来" if speaker_up else "上去", "shànglái" if speaker_up else "shàngqù"),
                    label(318, 76, "下去" if speaker_up else "下来", "xiàqù" if speaker_up else "xiàlái")]
            return out
        return draw
    return two_panels("ah-updown", [scene(True), scene(False)],
                      "Top: 我 is upstairs. Bottom: 我 is downstairs. Solid arrows (来) move toward 我, dashed (去) away.",
                      "Two scenes of a two-floor building. When the speaker is upstairs, going up is 上来 and going down "
                      "is 下去. When the speaker is downstairs, going up is 上去 and coming down is 下来.")


def in_out():
    def scene(speaker_in):
        def draw(m):
            out = ['<path class="vbx" d="M150 46 L150 14 L20 14 L20 150 L150 150 L150 118"/>',
                   label(72, 128, "里面", "lǐmiàn"),
                   label(318, 138, "外面", "wàimiàn") if not speaker_in else label(250, 138, "外面", "wàimiàn"),
                   me(80, 60) if speaker_in else me(318, 82),
                   go_arrow(290, 56, 112, 56, m, speaker_in), go_arrow(112, 108, 290, 108, m, not speaker_in)]
            out += [tag(205, 44, "进来" if speaker_in else "进去", "jìnlái" if speaker_in else "jìnqù"),
                    tag(205, 96, "出去" if speaker_in else "出来", "chūqù" if speaker_in else "chūlái")]
            return out
        return draw
    return two_panels("ah-inout", [scene(True), scene(False)],
                      "Top: 我 is inside. Bottom: 我 is outside. Solid arrows (来) move toward 我, dashed (去) away.",
                      "Two scenes of a room with an open door. When the speaker is inside, entering is 进来 and leaving "
                      "is 出去. When the speaker is outside, entering is 进去 and coming out is 出来.")


VISUALS = {"compass": compass, "box-positions": box_positions, "facing": facing, "street": street,
           "come-go": come_go, "trip": trip, "up-down": up_down, "in-out": in_out}

CSS = """
.vis { margin: 10px 0 12px; padding: 10px 8px 6px; background: var(--surface); border: 1.5px solid var(--line); border-radius: 12px; }
.vis svg { display: block; width: 100%; max-width: 380px; height: auto; margin: 0 auto; }
.vis figcaption { margin: 4px 4px 0; font-size: 13px; color: var(--muted); text-align: center; }
.vis .vz { font: 700 22px var(--serif); fill: var(--ink); text-anchor: middle; }
.vis .vz.sm { font-size: 18px; }
.vis .vp { font: 12px var(--sans); fill: var(--muted); text-anchor: middle; }
.vis .vt { font: 700 17px var(--serif); fill: var(--accent); text-anchor: middle; }
.vis .vtp { font: 400 12px var(--sans); }
.vis .vl { fill: none; stroke: var(--muted); stroke-width: 2; }
.vis .va { stroke: var(--accent); stroke-width: 3; }
.vis .va.vaway { stroke: var(--muted); stroke-dasharray: 7 5; }
.vis .vcurve { fill: none; }
.vis .vme { font: 700 17px var(--serif); fill: var(--accent-ink); text-anchor: middle; }
.vis .vhl { fill: var(--accent); }
.vis .vmf { fill: var(--muted); }
.vis .vbx { fill: var(--surface); stroke: var(--ink); stroke-width: 2; }
.vis .vsoft { fill: var(--accent-soft); stroke: var(--accent); stroke-width: 2; }
.vis .vroad { fill: var(--line); }
.vis .vdash { stroke: var(--surface); stroke-width: 2; stroke-dasharray: 10 8; }
.vis .vend { stroke: var(--ink); stroke-width: 4; }
"""


def render(name):
    if name not in VISUALS:
        raise SystemExit(f"Unknown visual: {name!r}. Known: {', '.join(VISUALS)}")
    body, box, caption, alt = VISUALS[name]()
    return (f'<figure class="vis"><svg viewBox="{box}" role="img" aria-label="{esc(alt)}" xmlns="http://www.w3.org/2000/svg">'
            + "".join(body) + f'</svg><figcaption>{esc(caption)}</figcaption></figure>')
