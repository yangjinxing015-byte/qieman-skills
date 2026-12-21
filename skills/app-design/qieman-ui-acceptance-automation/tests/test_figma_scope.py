import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engines" / "mapper" / "scripts"))
from figma_agent import collect_frames


def _node(nid, name, ntype, width, height, children=None):
    return {
        "id": nid, "name": name, "type": ntype,
        "absoluteBoundingBox": {"width": width, "height": height},
        "children": children or [],
    }


class FigmaNodeScopeTests(unittest.TestCase):
    def setUp(self):
        inner = _node("inner", "按钮", "FRAME", 80, 32)
        screens = [
            _node("24:10596", "活动主页", "INSTANCE", 375, 1285, [inner]),
            _node("24:10590", "我的主页", "INSTANCE", 375, 1287),
            _node("24:10591", "活动详情", "INSTANCE", 375, 1901),
            _node("24:10592", "活动规则", "INSTANCE", 375, 1912),
            _node("24:10593", "弹窗", "INSTANCE", 375, 812),
            _node("24:10594", "礼品", "INSTANCE", 375, 995),
            _node("24:10589", "积分明细", "INSTANCE", 375, 812),
        ]
        canvas = _node("23:298", "L3 测试", "CANVAS", 0, 0, screens)
        self.data = {"name": "file", "document": {"type": "DOCUMENT", "children": [canvas]}}
        self.ids = [n["id"] for n in screens]

    def test_canvas_link_exports_each_placed_screen(self):
        url = "https://www.figma.com/design/FILE/x?node-id=23-298"
        frames = collect_frames(self.data, "FILE", url, {})
        self.assertEqual([f["frame_id"] for f in frames], self.ids)
        self.assertTrue(all(f["width"] == 375 for f in frames))

    def test_single_screen_link_does_not_export_inner_layers(self):
        url = "https://www.figma.com/design/FILE/x?node-id=24-10596"
        frames = collect_frames(self.data, "FILE", url, {})
        self.assertEqual([f["frame_id"] for f in frames], ["24:10596"])


if __name__ == "__main__":
    unittest.main()
