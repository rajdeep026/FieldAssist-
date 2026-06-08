import re

with open('apply_custom_redesign.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace button HTML
old_buttons = r'''<div class="card-actions">
          <button class="btn-order {s['action_class']}" onclick="event.stopPropagation()">
            {'<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>' if s['action_class'] == 'done' else ''}
            {s['action_main']}
          </button>
          <button class="btn-reschedule" onclick="event.stopPropagation(); window.location.href='retailer.html?reschedule=true'">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            Reschedule
          </button>
        </div>'''

new_buttons = r'''<div class="card-actions">
          <button class="btn-cta btn-take-order {s['action_class']}" onclick="event.stopPropagation(); window.location.href='order.html?store=' + encodeURIComponent('{s['id']}')">
            {'<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>' if s['action_class'] == 'done' else ''}
            {s['action_main']}
          </button>
          <button class="btn-cta btn-reschedule-cta" onclick="event.stopPropagation(); handleReschedule(this, '{s['id']}')">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            Reschedule
          </button>
          <button class="btn-cta btn-view-info" onclick="event.stopPropagation(); window.location.href='retailer.html?store=' + encodeURIComponent('{s['id']}')">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
            View info
          </button>
        </div>'''

code = code.replace(old_buttons, new_buttons)

# Fix the card onclick
code = code.replace(
    r'<div class="store-card" onclick="handleCardTap(event,\'{s[\'id\']}\')">',
    r'<div class="store-card" onclick="window.location.href=\'retailer.html?store=\' + encodeURIComponent(\'{s[\'id\']}\')">'
)

# Update CSS for buttons
css_old = r'''.card-actions { display: flex; gap: 8px; }
.btn-order { flex: 2; padding: 12px 10px; background: var(--white); color: var(--gray-800); border: 1px solid var(--gray-300); border-radius: var(--radius-sm); font-size: 14px; font-weight: 600; cursor: pointer; text-align: center; display:flex; justify-content:center; align-items:center; gap:6px; }
.btn-order.done { background: var(--green); color: white; border: none; }
.btn-reschedule { flex: 1; padding: 12px 10px; background: var(--white); color: var(--gray-800); border: 1px solid var(--gray-300); border-radius: var(--radius-sm); font-size: 13px; font-weight: 600; cursor: pointer; display:flex; align-items:center; justify-content:center; gap:6px; }'''

css_new = r'''.card-actions { display: flex; gap: 6px; flex-wrap: wrap; }
.btn-cta { flex: 1; min-width: 25%; padding: 10px 4px; border-radius: var(--radius-sm); font-size: 12px; font-weight: 600; cursor: pointer; text-align: center; display:flex; justify-content:center; align-items:center; gap:4px; }
.btn-take-order { background: var(--blue-main); color: white; border: none; }
.btn-take-order.done { background: var(--green); color: white; border: none; }
.btn-reschedule-cta { background: white; color: #D97706; border: 1px solid #FDE68A; }
.btn-view-info { background: white; color: var(--gray-600); border: 1px solid var(--gray-300); }'''

code = re.sub(r'\.card-actions \{ display: flex; gap: 8px; \}\n\.btn-order \{[\s\S]*?\}\n\.btn-order\.done \{[\s\S]*?\}\n\.btn-reschedule \{[\s\S]*?\}', css_new, code)

with open('apply_custom_redesign.py', 'w', encoding='utf-8') as f:
    f.write(code)

import os
os.system('python apply_custom_redesign.py')

# Now inject the javascript function into route.html
with open('route.html', 'r', encoding='utf-8') as f:
    html = f.read()

js_code = '''
  function handleReschedule(btn, storeId) {
    const reason = prompt("Enter reschedule reason:");
    if (reason === null) return;
    const feedback = prompt("Enter any feedback:");
    
    const card = btn.closest('.store-card');
    const orderBtn = card.querySelector('.btn-take-order');
    if (orderBtn) {
        orderBtn.innerHTML = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg> Rescheduled';
        orderBtn.style.background = '#F59E0B';
        orderBtn.style.color = 'white';
        orderBtn.style.border = 'none';
        // prevent it from behaving like "take order"
        orderBtn.onclick = function(e){ e.stopPropagation(); };
    }
    const statusSpan = card.querySelector('.ribbon-status');
    if (statusSpan) {
        statusSpan.textContent = "Rescheduled";
        statusSpan.style.background = '#FEF3C7';
        statusSpan.style.color = '#B45309';
    }
  }
</script>'''

html = html.replace('</script>', js_code, 1)

with open('route.html', 'w', encoding='utf-8') as f:
    f.write(html)
