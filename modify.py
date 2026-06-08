import re

with open('route.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Header CSS
html = re.sub(
    r'\.header \{\n  background: var\(--blue-main\);\n  padding: 8px 16px 0;\n  position: relative;\n  overflow: hidden;\n  flex-shrink: 0;\n\}',
    '.header {\\n  background: var(--blue-main);\\n  padding: 8px 16px 8px;\\n  position: relative;\\n  overflow: hidden;\\n  flex-shrink: 0;\\n}',
    html
)

# 2. Update Header-Top CSS
html = re.sub(
    r'\.header-top \{\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  margin-bottom: 4px;\n  position: relative;\n  z-index: 2;\n\}',
    '.header-top {\\n  display: flex;\\n  align-items: center;\\n  justify-content: center;\\n  margin-bottom: 0;\\n  position: relative;\\n  z-index: 2;\\n}',
    html
)

# 3. Update Profile-Btn CSS
html = re.sub(
    r'\.profile-btn \{\n  width: 36px; height: 36px;\n  border-radius: 50%;\n  background: rgba\(255,255,255,0\.2\);\n  border: 1\.5px solid rgba\(255,255,255,0\.3\);\n  display: flex; align-items: center; justify-content: center;\n  cursor: pointer;\n  color: white;\n  font-size: 14px;\n  font-weight: 600;\n  font-family: var\(--font\);\n\}',
    '.profile-btn {\\n  position: absolute;\\n  left: 0;\\n  width: 26px; height: 26px;\\n  border-radius: 50%;\\n  background: rgba(255,255,255,0.2);\\n  border: 1.5px solid rgba(255,255,255,0.3);\\n  display: flex; align-items: center; justify-content: center;\\n  cursor: pointer;\\n  color: white;\\n  font-size: 11px;\\n  font-weight: 600;\\n  font-family: var(--font);\\n}',
    html
)

# 4. Update Target Section CSS
target_css_new = '''/* ── TARGET BAR ── */
.target-section {
  background: white;
  border-bottom: 1px solid var(--gray-200);
  padding: 12px 16px;
  position: relative;
  z-index: 2;
  flex-shrink: 0;
}

.target-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 8px;
}

.target-left .t-label {
  font-size: 11px;
  color: var(--gray-500);
  margin-bottom: 2px;
  font-weight: 500;
}

.target-left .t-vals {
  display: flex;
  align-items: baseline;
  gap: 6px;
}

.target-left .t-sold {
  font-size: 20px;
  font-weight: 600;
  color: var(--gray-800);
  font-family: var(--font-mono);
}

.target-left .t-of {
  font-size: 12px;
  color: var(--gray-400);
}

.target-left .t-target {
  font-size: 13px;
  color: var(--gray-600);
  font-family: var(--font-mono);
}

.target-right {
  text-align: right;
}

.target-right .t-pct {
  font-size: 22px;
  font-weight: 600;
  color: var(--blue-main);
  font-family: var(--font-mono);
}

.target-right .t-pct-label {
  font-size: 11px;
  color: var(--gray-500);
}

.progress-track {
  height: 6px;
  background: var(--gray-200);
  border-radius: 3px;
  overflow: hidden;
  margin-bottom: 12px;
}

.progress-fill {
  height: 100%;
  border-radius: 3px;
  background: linear-gradient(90deg, #34D399, #10B981);
  transition: width 0.8s ease;
}

.target-stats {
  display: flex;
  gap: 10px;
}

.stat-box {
  flex: 1;
  background: var(--gray-50);
  border: 1px solid var(--gray-200);
  border-radius: 8px;
  padding: 8px 12px;
  display: flex;
  flex-direction: column;
}

.stat-box .s-lbl {
  font-size: 10px;
  color: var(--gray-500);
  text-transform: uppercase;
  letter-spacing: 0.3px;
  font-weight: 600;
}

.stat-box .s-val {
  font-size: 15px;
  font-weight: 700;
  color: var(--gray-800);
  margin-top: 2px;
}'''

html = re.sub(r'/\* ── TARGET BAR ── \*/[\s\S]*?\.progress-fill \{[\s\S]*?\}', target_css_new, html)

# 5. Extract target section HTML, remove notif-btn from header HTML, remove day-summary and sort-bar
# Look for header HTML
header_match = re.search(r'  <!-- ── HEADER ── -->\n  <div class="header">([\s\S]*?)  </div>', html)
if header_match:
    header_content = header_match.group(1)
    
    # Extract target section HTML
    target_match = re.search(r'    <div class="target-section">([\s\S]*?)    </div>\n', header_content)
    target_html = ''
    if target_match:
        target_html = '  <!-- ── TARGET BAR ── -->\n  <div class="target-section">\n' + target_match.group(1) + '''    <div class="target-stats">
      <div class="stat-box">
        <div class="s-lbl">Stores Assigned</div>
        <div class="s-val">32</div>
      </div>
      <div class="stat-box">
        <div class="s-lbl">Stores Visited</div>
        <div class="s-val">1</div>
      </div>
    </div>
  </div>\n'''
    
    # Remove notif-btn
    new_header_content = re.sub(r'      <button class="notif-btn" onclick="openNotif\(\)">[\s\S]*?</button>\n', '', header_content)
    
    # Remove target section from header
    new_header_content = re.sub(r'    <div class="target-section">[\s\S]*?    </div>\n', '', new_header_content)
    
    # Rebuild header HTML
    new_header = '  <!-- ── HEADER ── -->\n  <div class="header">\n' + new_header_content + '  </div>\n'
    if target_html:
        new_header += '\n' + target_html
        
    html = html.replace(header_match.group(0), new_header)

# 6. Remove day-summary and sort-bar
html = re.sub(r'  <!-- ── DAY SUMMARY ── -->\n  <div class="day-summary">[\s\S]*?  </div>\n', '', html)
html = re.sub(r'  <!-- ── SORT BAR ── -->\n  <div class="sort-bar">[\s\S]*?  </div>\n', '', html)

with open('route.html', 'w', encoding='utf-8') as f:
    f.write(html)
