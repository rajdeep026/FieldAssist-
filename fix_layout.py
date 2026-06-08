import re

with open('apply_custom_redesign.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update CSS for .store-meta and .momentum
css_meta_old = r'\.store-meta \{ display: flex; align-items: center; gap: 6px; font-size: 11px; \}'
css_meta_new = r'.store-meta { display: flex; align-items: center; gap: 6px; font-size: 11px; flex-wrap: wrap; }\n.momentum { white-space: nowrap; }'
code = re.sub(css_meta_old, css_meta_new, code)

# 2. Update card-actions and btn-cta CSS
css_old = r'''\.card-actions \{ display: flex; gap: 6px; flex-wrap: wrap; \}
\.btn-cta \{ flex: 1; min-width: 25%; padding: 10px 4px; border-radius: var\(--radius-sm\); font-size: 12px; font-weight: 600; cursor: pointer; text-align: center; display:flex; justify-content:center; align-items:center; gap:4px; \}
\.btn-take-order \{ background: var\(--blue-main\); color: white; border: none; \}
\.btn-take-order\.done \{ background: var\(--green\); color: white; border: none; \}
\.btn-reschedule-cta \{ background: white; color: #D97706; border: 1px solid #FDE68A; \}
\.btn-view-info \{ background: white; color: var\(--gray-600\); border: 1px solid var\(--gray-300\); \}'''

css_new = r'''.card-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.btn-cta { padding: 10px 8px; border-radius: var(--radius-sm); font-size: 13px; font-weight: 600; cursor: pointer; text-align: center; display:flex; justify-content:center; align-items:center; gap:6px; white-space: nowrap; }
.btn-take-order { flex: 1; min-width: 100%; background: var(--blue-main); color: white; border: none; }
.btn-take-order.done { background: var(--green); color: white; border: none; }
.btn-reschedule-cta { flex: 1; min-width: calc(50% - 4px); background: white; color: #D97706; border: 1px solid #FDE68A; }
.btn-view-info { flex: 1; min-width: calc(50% - 4px); background: white; color: var(--gray-600); border: 1px solid var(--gray-300); }'''

code = re.sub(css_old, css_new, code)

with open('apply_custom_redesign.py', 'w', encoding='utf-8') as f:
    f.write(code)

import os
os.system('python apply_custom_redesign.py')
