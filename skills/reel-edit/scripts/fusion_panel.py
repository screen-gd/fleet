"""Fusion toolkit for explainer panels: a 1000x660 diagram placed in a 1080x1920 frame.

Build a scene with Comp (tools, splines, masks, text), the layer helpers (pill, arrow,
trees, streaks, rays, burst, cross), then place_panel() to frame it and write the
.comp file. Load the file onto a Fusion Composition clip with ImportFusionComp.
Coordinates are panel pixels from the top-left; animation keys are comp frames.

Example:
    c = Comp(last=599, out=Path('scene.comp'), data='SceneVersion = 1')
    chain = 'Sky'   # first tool added with c.add('Sky', 'Background', {...}, (0, 0))
    chain = pill(c, chain, 'Title', 'Water Cycle', 500, 42, 38, WHITE, NAVY, col=1, start=2)
    place_panel(c, chain, col=5, show=[(0, 0), (12, 1)], scale=[(0, 0.94), (12, 1)])
"""

from __future__ import annotations

import math
from pathlib import Path

FRAME_W, FRAME_H = 1080, 1920
W, H = 1000, 660                       # panel size
PANEL_TOP = 60                         # panel position in the frame

SKY_TOP, SKY_BOTTOM = '#6FC3F5', '#D6F0FC'
TREE, TRUNK = '#2F7D3A', '#7A5230'
STEP_GREEN, STEP_BLUE, LABEL_BG = '#1E9E6A', '#0E5BA8', '#FFFFFF'
OCEAN, WAVE = '#1E7BD0', '#8CCBF5'
LAND, MOUNTAIN, SNOW = '#6DBB5A', '#4F8A4C', '#F4F8FA'
SUN, GLOW = '#FFC531', '#FFE58F'
CLOUD, RAIN_CLOUD = '#FFFFFF', '#AEBCC9'
RAIN, RIVER = '#1F78D1', '#2F95EA'
NAVY, WHITE, RED = '#0D2A4A', '#FFFFFF', '#E0262B'


def rgb(value: str) -> tuple[float, float, float]:
    return tuple(int(value[i:i + 2], 16) / 255 for i in (1, 3, 5))


def pt(x: float, y: float) -> str:
    """Panel pixels to Fusion's normalized, bottom-up point."""
    return f'{{ {x / W:.4f}, {1 - y / H:.4f} }}'


def lua(value) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, float):
        return f'{value:.5g}'
    return str(value)


class Comp:
    """Collects tools and splines, then writes them as one Fusion comp file."""

    def __init__(self, last: int, out: Path, data: str):
        self.last = last      # last comp frame
        self.out = out
        self.data = data      # CustomData fields, as Lua table entries
        self.tools: list[str] = []
        self.col = 0

    def add(self, name: str, kind: str, inputs: dict, pos: tuple[float, float], extra: str = ''):
        lines = []
        for key, value in inputs.items():
            if isinstance(value, tuple) and value[0] == 'link':
                lines.append(f'\t\t\t\t{key} = Input {{ SourceOp = "{value[1]}", Source = "{value[2]}", }},')
            elif isinstance(value, tuple) and value[0] == 'expr':
                lines.append(f'\t\t\t\t{key} = Input {{ Value = {lua(value[2])}, Expression = "{value[1]}", }},')
            else:
                lines.append(f'\t\t\t\t{key} = Input {{ Value = {lua(value)}, }},')
        self.tools.append(
            f'\t\t{name} = {kind} {{\n{extra}\t\t\tInputs = {{\n' + '\n'.join(lines) +
            f'\n\t\t\t}},\n\t\t\tViewInfo = OperatorInfo {{ Pos = {{ {pos[0]:.0f}, {pos[1]:.0f} }} }},\n\t\t}},')

    def spline(self, name: str, keys: list[tuple[float, float]], ease: bool = True) -> tuple:
        """Animation curve; eased keys use flat Bezier handles for a smooth start and stop."""
        rows = []
        for i, (frame, value) in enumerate(keys):
            parts = [lua(float(value))]
            if ease and i > 0:
                prev = keys[i - 1]
                parts.append(f'LH = {{ {frame - (frame - prev[0]) / 3:.3f}, {lua(float(value))} }}')
            if ease and i < len(keys) - 1:
                nxt = keys[i + 1]
                parts.append(f'RH = {{ {frame + (nxt[0] - frame) / 3:.3f}, {lua(float(value))} }}')
            if not ease:
                parts.append('Flags = { Linear = true }')
            rows.append(f'\t\t\t\t[{frame}] = {{ ' + ', '.join(parts) + ' },')
        self.tools.append(f'\t\t{name} = BezierSpline {{\n\t\t\tSplineColor = {{ Red = 220, Green = 180, Blue = 60 }},\n'
                          f'\t\t\tKeyFrames = {{\n' + '\n'.join(rows) + '\n\t\t\t},\n\t\t},')
        return ('link', name, 'Value')

    def path(self, name: str, xs: list, ys: list) -> tuple:
        """Animated point from separate X and Y curves (panel pixels)."""
        x = self.spline(name + 'X', [(f, v / W) for f, v in xs])
        y = self.spline(name + 'Y', [(f, 1 - v / H) for f, v in ys])
        self.tools.append(f'\t\t{name} = XYPath {{\n\t\t\tInputs = {{\n'
                          f'\t\t\t\tX = Input {{ SourceOp = "{x[1]}", Source = "Value", }},\n'
                          f'\t\t\t\tY = Input {{ SourceOp = "{y[1]}", Source = "Value", }},\n\t\t\t}},\n\t\t}},')
        return ('link', name, 'Value')

    def underlay(self, name: str, label: str, x: float, y: float, w: float, h: float, color: str):
        r, g, b = rgb(color)
        self.tools.append(
            f'\t\t{name} = Underlay {{\n\t\t\tNameSet = true,\n\t\t\tInputs = {{\n'
            f'\t\t\t\tComments = Input {{ Value = "{label}", }},\n\t\t\t}},\n'
            f'\t\t\tViewInfo = UnderlayInfo {{ Pos = {{ {x:.0f}, {y:.0f} }}, Size = {{ {w:.0f}, {h:.0f} }} }},\n'
            f'\t\t\tColors = {{ TileColor = {{ R = {r:.3f}, G = {g:.3f}, B = {b:.3f} }}, }},\n\t\t}},')

    # Image tools -----------------------------------------------------------------

    def fill(self, name: str, color: str, pos, mask: str | None = None, width=W, height=H,
             color_keys: list[tuple[int, str]] | None = None, alpha: float = 1):
        inputs = {'GlobalOut': self.last, 'Width': width, 'Height': height, 'UseFrameFormatSettings': 0,
                  '["Gamut.SLogVersion"]': 'FuID { "SLog2" }', 'TopLeftAlpha': alpha}
        for channel, value in zip(('Red', 'Green', 'Blue'), rgb(color)):
            inputs['TopLeft' + channel] = value
        if color_keys:
            for i, channel in enumerate(('Red', 'Green', 'Blue')):
                inputs['TopLeft' + channel] = self.spline(
                    f'{name}{channel}', [(f, rgb(c)[i]) for f, c in color_keys])
        if mask:
            inputs['EffectMask'] = ('link', mask, 'Mask')
        self.add(name, 'Background', inputs, pos)
        return name

    def mask_base(self, width=W, height=H) -> dict:
        return {'Filter': 'FuID { "Fast Gaussian" }', 'MaskWidth': width, 'MaskHeight': height,
                'PixelAspect': '{ 1, 1 }', 'ClippingMode': 'FuID { "None" }'}

    def rect_mask(self, name, x, y, w, h, pos, radius=0.0, angle=0, soft=0.0, chain=None,
                  center=None, level=None, width=W, height=H):
        inputs = self.mask_base(width, height)
        inputs.update({'Center': center or pt(x, y), 'Width': w / width, 'Height': h / height,
                       'CornerRadius': radius, 'Angle': angle, 'SoftEdge': soft})
        if level is not None:
            inputs['Level'] = level
        if chain:
            inputs['EffectMask'] = ('link', chain, 'Mask')
        self.add(name, 'RectangleMask', inputs, pos)
        return name

    def ellipse_mask(self, name, x, y, d, pos, soft=0.0, chain=None, size=None, center=None,
                     level=None, height_ratio=1.0):
        inputs = self.mask_base()
        inputs.update({'Center': center or pt(x, y), 'Width': size or d / W,
                       'Height': ('expr', f'Width*{height_ratio}', d / W * height_ratio) if size else d / W * height_ratio,
                       'SoftEdge': soft})
        if level is not None:
            inputs['Level'] = level
        if chain:
            inputs['EffectMask'] = ('link', chain, 'Mask')
        self.add(name, 'EllipseMask', inputs, pos)
        return name

    def polygon_mask(self, name, points, pos, closed=True, border=None, write=None, chain=None):
        """Points are panel pixels; X and Y are stored as fractions of width and height from the center."""
        rows = ', '.join(f'{{ Linear = true, X = {x / W - 0.5:.4f}, Y = {0.5 - y / H:.4f} }}'
                         for x, y in points)
        inputs = self.mask_base()
        inputs['Polyline'] = f'Polyline {{ Closed = {"true" if closed else "false"}, Points = {{ {rows} }} }}'
        if border:
            inputs.update({'Solid': 0, 'BorderWidth': border})
        if write:
            inputs['WriteLength'] = write
        if chain:
            inputs['EffectMask'] = ('link', chain, 'Mask')
        self.add(name, 'PolylineMask', inputs, pos, extra='\t\t\tDrawMode = "ClickAppend",\n')
        return name

    def text(self, name, content, x, y, px, color, pos, style='ExtraBold', size=None, font='Montserrat'):
        inputs = {'GlobalOut': self.last, 'Width': W, 'Height': H, 'UseFrameFormatSettings': 0,
                  '["Gamut.SLogVersion"]': 'FuID { "SLog2" }', 'StyledText': f'"{content}"',
                  'Font': f'"{font}"', 'Style': f'"{style}"', 'Size': size or px / W * 1.54,
                  'Center': pt(x, y), 'VerticalJustificationNew': 3, 'HorizontalJustificationNew': 3}
        for channel, value in zip(('Red1', 'Green1', 'Blue1'), rgb(color)):
            inputs[channel] = value
        self.add(name, 'TextPlus', inputs, pos)
        return name

    def merge(self, name, background, foreground, pos, blend=None, extra_inputs=None):
        inputs = {'Background': ('link', background, 'Output'),
                  'Foreground': ('link', foreground, 'Output'), 'PerformDepthMerge': 0}
        if blend is not None:
            inputs['Blend'] = blend
        inputs.update(extra_inputs or {})
        self.add(name, 'Merge', inputs, pos)
        return name

    def write(self, output: str):
        body = '\n'.join(self.tools)
        self.out.write_text(f'''Composition {{
	CurrentTime = 0,
	RenderRange = {{ 0, {self.last} }},
	GlobalRange = {{ 0, {self.last} }},
	CustomData = {{ {self.data}, Frames = {self.last + 1} }},
	Tools = ordered() {{
{body}
		MediaOut1 = Saver {{
			Inputs = {{
				Index = Input {{ Value = "0", }},
				Input = Input {{ SourceOp = "{output}", Source = "Output", }},
			}},
			ViewInfo = OperatorInfo {{ Pos = {{ {self.col * 110 + 220:.0f}, 0 }} }},
		}},
	}},
	Prefs = {{
		Comp = {{
			FrameFormat = {{ Width = {FRAME_W}, Height = {FRAME_H}, Rate = 30, GuideRatio = 0.5625, }},
		}},
	}},
}}
''', encoding='utf-8')


def fade(c: Comp, name: str, start: int, length: int = 12, end: int | None = None) -> tuple:
    """Opacity curve: 0 before start, 1 after start + length, optionally fading out at end."""
    keys = [(start, 0), (start + length, 1)]
    if end is not None:
        keys += [(end, 1), (end + 10, 0)]
    return c.spline(name, keys)


def loop(start: int, period: int, offset: int) -> str:
    """Fusion expression for 0..1 progress that repeats every period frames."""
    s = start + offset
    return f'(time-{s})/{period}-floor((time-{s})/{period})'


def pill(c: Comp, chain: str, name: str, label: str, x: float, y: float, px: float, fg: str, bg: str,
         col: int, start: int, end: int | None = None) -> str:
    """Rounded label that pops in (overshoots, then settles) and optionally fades out at end."""
    x0 = col * 110
    width, height = len(label) * px * 0.66 + px * 1.4, px * 1.8
    c.text(name + 'Text', label, x, y, px, fg, (x0, -66))
    shape = c.rect_mask(name + 'Shape', x, y, width, height, (x0 + 55, -198), radius=1)
    c.fill(name + 'Back', bg, (x0 + 55, -132), shape)
    c.merge(name + 'Pill', name + 'Back', name + 'Text', (x0 + 55, -66))
    c.add(name + 'PopIn', 'Transform', {
        'Input': ('link', name + 'Pill', 'Output'), 'Pivot': pt(x, y),
        'Size': c.spline(name + 'Pop', [(start, 0.4), (start + 6, 1.12), (start + 11, 1)]),
    }, (x0 + 110, -66))
    return c.merge(name + 'Merge', chain, name + 'PopIn', (x0 + 110, 0), blend=fade(c, name + 'Fade', start, 4, end=end))


def arrow(c: Comp, chain: str, name: str, points: list, color: str, col: int, start: int, draw: int = 24,
          width: float = 0.006, end: int | None = None, strength: float = 1) -> str:
    """Line drawn along points over `draw` frames, with an arrowhead that lands when it finishes."""
    x0 = col * 110
    reveal = c.spline(name + 'Draw', [(start, 0), (start + draw, 1)])
    c.fill(name + 'Line', color, (x0, -66),
           c.polygon_mask(name + 'Path', points, (x0, -132), closed=False, border=width, write=reveal))
    (x1, y1), (x2, y2) = points[-2], points[-1]
    length = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    size = 9 + width * 1400
    head = [(x2 + ux * size * 0.7, y2 + uy * size * 0.7),
            (x2 - ux * size - uy * size * 0.8, y2 - uy * size + ux * size * 0.8),
            (x2 - ux * size + uy * size * 0.8, y2 - uy * size - ux * size * 0.8)]
    c.fill(name + 'Head', color, (x0 + 55, -66), c.polygon_mask(name + 'HeadShape', head, (x0 + 55, -132)))
    c.merge(name + 'Arrow', name + 'Line', name + 'Head', (x0 + 55, -198),
            blend=c.spline(name + 'HeadIn', [(start + draw - 3, 0), (start + draw, 1)]))
    keys = [(start, 0), (start + 2, strength)] + ([(end, strength), (end + 10, 0)] if end else [])
    return c.merge(name + 'Merge', chain, name + 'Arrow', (x0 + 110, 0), blend=c.spline(name + 'Fade', keys))


def trees(c: Comp, chain: str, name: str, spots: list, col: int, crown_keys=None) -> str:
    """Simple pine trees: spots are (x, ground y, height) in panel pixels."""
    x0 = col * 110
    crowns = trunks = None
    for i, (tx, gy, h) in enumerate(spots):
        crowns = c.polygon_mask(f'{name}Crown{i + 1}', [(tx, gy - h), (tx - h * 0.36, gy - h * 0.2),
                                                        (tx + h * 0.36, gy - h * 0.2)],
                                (x0 + (i % 3) * 55, -198 - 66 * (i // 3)), chain=crowns)
        trunks = c.rect_mask(f'{name}Trunk{i + 1}', tx, gy - h * 0.1, h * 0.12, h * 0.22,
                             (x0 + (i % 3) * 55, -330 - 66 * (i // 3)), chain=trunks)
    c.fill(name + 'Trunks', TRUNK, (x0 + 165, -264), trunks)
    c.fill(name + 'Crowns', TREE, (x0 + 165, -132), crowns, color_keys=crown_keys)
    c.merge(name + 'All', name + 'Trunks', name + 'Crowns', (x0 + 165, -66))
    return c.merge(name + 'Merge', chain, name + 'All', (x0 + 165, 0))


def streaks(c: Comp, chain: str, name: str, spots: list, col: int, start: int, end: int,
            color: str = WHITE, length: float = 70, speed: float = 120) -> str:
    """Wind lines that slide right and fade, looping between start and end."""
    x0 = col * 110
    mask = None
    for i, (sx, sy) in enumerate(spots):
        q = loop(start, 26, i * 7)
        center = ('expr', f'Point({sx / W:.4f}+{speed / W:.4f}*({q}), {1 - sy / H:.4f})', pt(sx, sy))
        level = ('expr', f'iif(time<{start + i * 7},0,sin(({q})*3.1416))', 1)
        mask = c.rect_mask(f'{name}{i + 1}', sx, sy, length, 6, (x0 + (i % 3) * 55, -132 - 66 * (i // 3)),
                           radius=1, chain=mask, center=center, level=level)
    c.fill(name + 'Fill', color, (x0, -66), mask)
    return c.merge(name + 'Merge', chain, name + 'Fill', (x0 + 55, 0), blend=fade(c, name + 'Fade', start, 6, end=end))


def rays(c: Comp, chain: str, name: str, cx: float, cy: float, radius: float, color: str, col: int,
         size_keys: list) -> str:
    """Eight sun rays that turn slowly and scale with the sun."""
    x0 = col * 110
    mask = None
    for i in range(8):
        a = i * math.pi / 4
        mask = c.rect_mask(f'{name}Ray{i + 1}', cx + math.cos(a) * radius, cy - math.sin(a) * radius, 9, 30,
                           (x0 + (i % 4) * 55, -132 - 66 * (i // 4)), radius=1, angle=math.degrees(a) - 90,
                           chain=mask)
    c.fill(name + 'Fill', color, (x0, -66), mask)
    c.add(name + 'Turn', 'Transform', {
        'Input': ('link', name + 'Fill', 'Output'), 'Pivot': pt(cx, cy),
        'Angle': c.spline(name + 'Angle', [(0, 0), (c.last, 90)], ease=False),
        'Size': c.spline(name + 'Size', size_keys),
    }, (x0 + 55, -66))
    return c.merge(name + 'Merge', chain, name + 'Turn', (x0 + 55, 0))


def burst(c: Comp, chain: str, name: str, cx: float, cy: float, color: str, col: int, start: int, end: int) -> str:
    """Short impact lines fanning out from a point, popping out at start."""
    x0 = col * 110
    mask = None
    for i in range(6):
        a = math.pi + (i - 2.5) * math.pi / 7      # fan opening to the left, away from the cliff
        mask = c.rect_mask(f'{name}Line{i + 1}', cx + math.cos(a) * 46, cy - math.sin(a) * 46, 7, 26,
                           (x0 + (i % 3) * 55, -132 - 66 * (i // 3)), radius=1, angle=math.degrees(a) - 90,
                           chain=mask)
    c.fill(name + 'Fill', color, (x0, -66), mask)
    c.add(name + 'Pop', 'Transform', {
        'Input': ('link', name + 'Fill', 'Output'), 'Pivot': pt(cx, cy),
        'Size': c.spline(name + 'Size', [(start, 0.3), (start + 6, 1.15), (start + 12, 1)]),
    }, (x0 + 55, -66))
    return c.merge(name + 'Merge', chain, name + 'Pop', (x0 + 55, 0), blend=fade(c, name + 'Fade', start, 3, end=end))


def cross(c: Comp, chain: str, name: str, cx: float, cy: float, color: str, col: int, start: int,
          end: int | None = None) -> str:
    """Red X that pops in at start."""
    x0 = col * 110
    mask = c.rect_mask(name + 'Bar1', cx, cy, 64, 13, (x0, -132), radius=1, angle=45)
    mask = c.rect_mask(name + 'Bar2', cx, cy, 64, 13, (x0 + 55, -132), radius=1, angle=-45, chain=mask)
    c.fill(name + 'Fill', color, (x0, -66), mask)
    c.add(name + 'Pop', 'Transform', {
        'Input': ('link', name + 'Fill', 'Output'), 'Pivot': pt(cx, cy),
        'Size': c.spline(name + 'Size', [(start, 0.2), (start + 6, 1.2), (start + 11, 1)]),
    }, (x0 + 55, -66))
    return c.merge(name + 'Merge', chain, name + 'Pop', (x0 + 55, 0), blend=fade(c, name + 'Fade', start, 3, end=end))

def place_panel(c: Comp, chain: str, col: int, show: list, scale: list) -> None:
    """Rounded, shadowed panel at the top of the 1080x1920 frame; writes the comp.

    show and scale are (frame, value) keys for the panel's opacity and size.
    """
    group_start = col
    x = col * 110
    center_y = 1 - (PANEL_TOP + H / 2) / FRAME_H
    canvas = {'GlobalOut': c.last, 'Width': FRAME_W, 'Height': FRAME_H, 'UseFrameFormatSettings': 0,
              '["Gamut.SLogVersion"]': 'FuID { "SLog2" }', 'TopLeftAlpha': 0}
    c.add('FrameCanvas', 'Background', canvas, (x, 132))
    shadow_mask = c.rect_mask('PanelShadowMask', 0, 0, W, H, (x, 264), radius=0.06, soft=0.012,
                              center=f'{{ 0.5, {center_y - 10 / FRAME_H:.4f} }}', width=FRAME_W, height=FRAME_H)
    c.fill('PanelShadow', '#000000', (x + 55, 198), shadow_mask, width=FRAME_W, height=FRAME_H, alpha=1)
    c.merge('ShadowOnCanvas', 'FrameCanvas', 'PanelShadow', (x + 55, 132), blend=0.35)
    x += 220
    corners = c.rect_mask('PanelCorners', 0, 0, W, H, (x, 66), radius=0.06,
                          center=f'{{ 0.5, {center_y:.4f} }}', width=FRAME_W, height=FRAME_H)
    c.add('PanelOnCanvas', 'Merge', {
        'Background': ('link', 'ShadowOnCanvas', 'Output'), 'Foreground': ('link', chain, 'Output'),
        'Center': f'{{ 0.5, {center_y:.4f} }}', 'PerformDepthMerge': 0,
        'EffectMask': ('link', corners, 'Mask'),
    }, (x, 0))
    c.add('PanelFade', 'Transform', {
        'Input': ('link', 'PanelOnCanvas', 'Output'), 'Pivot': f'{{ 0.5, {center_y:.4f} }}',
        'Size': c.spline('PanelScale', scale),
    }, (x + 110, 0))
    c.merge('PanelOpacity', 'FrameCanvas', 'PanelFade', (x + 220, 0), blend=c.spline('PanelShow', show))
    c.underlay('PlacementGroup', 'Panel placement: top of the 1080x1920 frame', group_start * 110 - 40, -40,
               x + 330 - group_start * 110 + 20, 340, '#555555')
    c.col = x // 110 + 3
    c.write('PanelOpacity')
