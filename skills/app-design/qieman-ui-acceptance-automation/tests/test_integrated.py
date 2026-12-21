import json
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from audit import detect_missing_copy, screenshot_compare, issue_dedup, _one_issue
from reporting import render_payload, write_acceptance
from report_model import TEMPLATE_MARKERS, build_payload, normalize_issue, normalize_page

class QiemanAcceptanceTests(unittest.TestCase):
    def test_missing_copy(self):
        f={'texts':['投资规划','资金目标','2026-08-01','按设计稿进行投资规划']}
        p={'visible_text':'投资规划 资金目标'}
        self.assertEqual(detect_missing_copy(f,p,4,[r'^\d{4}-\d{2}-\d{2}$']),['按设计稿进行投资规划'])

    def test_visual_candidate_annotations(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/'a.png';b=Path(tmp)/'b.png';c=Path(tmp)/'annotated.png'
            Image.new('RGB',(200,200),'white').save(a)
            Image.new('RGB',(200,200),'#1B88EE').save(b)
            out=screenshot_compare(a,b,c,36)
            self.assertEqual(out['status'],'compared')
            self.assertGreater(out['different_pixel_ratio'],.9)
            self.assertTrue(c.exists())
            self.assertIn('Candidate only',out['remark'])

    def test_dedup_and_known_issue(self):
        row={'frame_key':'F::1','frontend_url':'https://test.example.com/planning',
             'figma_url':'https://figma.com/design/F?node-id=1','state_id':'s1'}
        x=_one_issue('responsive','P2','横向溢出',row,actual='overflow',expected='none',viewport='375',theme='light')
        y=_one_issue('responsive','P2','横向溢出',row,actual='overflow',expected='none',viewport='390',theme='dark')
        out=issue_dedup([x,y],{'issues':[{'fingerprint':x['fingerprint'],'id':'OLD-1'}]})
        self.assertEqual(len(out),1)
        self.assertEqual(out[0]['status'],'known_existing')
        self.assertEqual(len(out[0]['occurrences']),2)

    def test_template_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            summary=write_acceptance(tmp, {'task_id':'fixture'}, [], {'count':0}, {'count':0},
                {'issues':[],'captures':[],'gaps':[],'coverage':{'auto_candidate_count':0,'mapped_count':0,
                 'needs_review_count':0,'unmatched_count':0,'checked_browser_states':0,'browser_capture_failures':0,'demo':True},
                 'rules_metadata':{'status':'provisional'}}, ROOT/'templates/ui-acceptance-report.html')
            report=Path(tmp,'ui-acceptance-report.html').read_text()
            self.assertIn('且慢 UI 自动走查报告',report)
            self.assertIn('fixture',report)
            self.assertNotIn('{{REPORT_JSON}}',report)
            self.assertIn('AI UI 验收工作台',report)
            self.assertFalse(summary['is_fully_verified'])

    def test_priority_and_issue_type_aliases(self):
        pages = [normalize_page({'id': 'MAP-001', 'name': '首页', 'route': '/'}, 0, '.')]
        issue = normalize_issue({
            'page_id': 'MAP-001',
            'priority': '高',
            'type': '颜色体系',
            'title': '卡片背景色偏差（全局性问题）',
            'loc': '全部信息卡片',
            'expected': '#FFFFFF',
            'actual': '#F5F5F5',
            'fix': '改为 surface-card',
        }, pages, 0)
        self.assertEqual(issue['priority'], 'P1')
        self.assertEqual(issue['type'], '颜色')
        self.assertTrue(issue['shared'])
        self.assertEqual(normalize_issue({'priority': '中', 'type': '间距与边距'}, pages, 1)['priority'], 'P2')
        self.assertEqual(normalize_issue({'priority': '低', 'type': '图标样式'}, pages, 2)['type'], '图标')

    def test_project_info_meta_aliases(self):
        raw = {
            'meta': {
                'project': '且慢 App',
                'figma_url': 'https://www.figma.com/design/demo',
                'reviewer': '设计验收',
                'date': '2026-11-03',
            },
            'pages': [{'id': 'MAP-001', 'name': '首页', 'route': 'https://test.qieman.com/assets', 'platform': 'H5'}],
            'issues': [],
        }
        payload = build_payload(raw, '.', 'assets')
        meta = payload['meta']
        self.assertEqual(meta['project_name'], '且慢 App')
        self.assertEqual(meta['design_url'], 'https://www.figma.com/design/demo')
        self.assertEqual(meta['test_url'], 'https://test.qieman.com/assets')
        self.assertEqual(meta['platform'], 'Web')
        self.assertEqual(meta['reviewer'], '设计验收')
        self.assertEqual(meta['date'], '2026-11-03')

    def test_official_template_is_stable(self):
        template=(ROOT/'templates/ui-acceptance-report.html').read_text(encoding='utf-8')
        for mark in TEMPLATE_MARKERS:
            self.assertIn(mark, template)
        raw=json.loads((ROOT/'examples/report-data.demo.json').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as tmp:
            payload=build_payload(raw, tmp, 'template-fixture')
            first=render_payload(tmp, payload, ROOT/'templates/ui-acceptance-report.html')
            report=Path(tmp,'ui-acceptance-report.html').read_text(encoding='utf-8')
            self.assertEqual(first['issue_priority_counts']['P1'], 1)
            self.assertEqual(first['issue_priority_counts']['P3'], 1)
            self.assertEqual(first['issues_needs_review'], 1)
            self.assertEqual(first['fidelity_score'], 84)
            self.assertIn('AI UI 验收工作台', report)
            self.assertIn('id="projectInfo"', report)
            self.assertIn('一、基础项目信息', report)
            self.assertIn('项目名称', report)
            self.assertIn('验收平台', report)
            self.assertIn('id="drawer"', report)
            self.assertIn('首页标题字号偏大', report)
            self.assertNotIn('{{REPORT_JSON}}', report)
            other=dict(raw)
            other['issues']=[raw['issues'][1]]
            second_dir=Path(tmp)/'second'
            render_payload(second_dir, build_payload(other, second_dir, 'template-fixture'), ROOT/'templates/ui-acceptance-report.html')
            second= (second_dir/'ui-acceptance-report.html').read_text(encoding='utf-8')
            self.assertEqual(_shell(report), _shell(second))

def _shell(html):
    style=html.split('<style>',1)[1].split('</style>',1)[0]
    engine=html.split('const REPORT =',1)[1]
    engine=engine.split(';',1)[1]
    return style + engine

if __name__ == '__main__': unittest.main()
