def update_feedback_css():
    with open('feedback.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update card body padding
    content = content.replace('padding:10px 12px', 'padding:8px 10px')
    
    # Update card-top-row align-items
    content = content.replace('align-items:flex-start', 'align-items:center')
    
    css_add = '''
.btn-reschedule { flex:1; padding:7px; background:white; color:var(--gray-600); border:1px solid var(--gray-200); border-radius:var(--r-sm); font-size:12px; font-weight:600; cursor:pointer; font-family:var(--font); display:flex; align-items:center; justify-content:center; gap:5px; }
.btn-map { display:flex; align-items:center; justify-content:center; padding:5px 8px; background:var(--blue-pale); color:var(--blue-main); border:1px solid var(--blue-light); border-radius:var(--r-sm); cursor:pointer; flex-shrink:0; }
'''
    if '.btn-map' not in content:
        content = content.replace('.btn-dir{', css_add + '\n.btn-dir{')
        
    with open('feedback.html', 'w', encoding='utf-8') as f:
        f.write(content)

update_feedback_css()
