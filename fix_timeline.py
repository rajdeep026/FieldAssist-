import re

stores = [
    {
        "id": "store1",
        "time": "08:00 AM",
        "ribbon": "green",
        "ribbon_text": "Top performer · ₹11,605 last May",
        "status": "Done ✓",
        "status_class": "rt-done",
        "avatar": "🏪",
        "name": "Mahadev General Store",
        "seg": "A",
        "seg_class": "seg-a",
        "type": "High Kirana",
        "momentum": "↑ Trending up",
        "momentum_class": "up",
        "last_visit": "3 days",
        "due": "₹0",
        "due_class": "good",
        "target": "₹5,800",
        "visits_pct": "37.5%",
        "visits_text": "3 / 8 done",
        "action_main": "Order booked",
        "action_class": "done",
        "address": "Shop 4, Kothrud Main Road",
        "map_args": "event,'Mahadev General Store','Kothrud','0.8 km','~3 min'"
    },
    {
        "id": "store2",
        "time": "08:30 AM",
        "ribbon": "red",
        "ribbon_text": "₹1,600 overdue · Collect ₹800",
        "status": "Current",
        "status_class": "rt-current",
        "avatar": "🛒",
        "name": "Dnyaneshwar Kirana",
        "seg": "C",
        "seg_class": "seg-c",
        "type": "Small Kirana",
        "momentum": "→ Flat",
        "momentum_class": "flat",
        "last_visit": "12 days",
        "due": "₹1,600",
        "due_class": "overdue",
        "target": "₹1,500",
        "visits_pct": "20%",
        "visits_text": "1 / 5 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "12 Pashan Main Market",
        "map_args": "event,'Dnyaneshwar Kirana','Pashan','1.4 km','~6 min'"
    },
    {
        "id": "store3",
        "time": "09:15 AM",
        "ribbon": "yellow",
        "ribbon_text": "47% of peer avg · Summer peak",
        "status": "Pending",
        "status_class": "rt-pending",
        "avatar": "🏪",
        "name": "Vitthal Stores",
        "seg": "A",
        "seg_class": "seg-a",
        "type": "High Kirana",
        "momentum": "→ Flat",
        "momentum_class": "flat",
        "last_visit": "6 days",
        "due": "₹0",
        "due_class": "good",
        "target": "₹3,700",
        "visits_pct": "50%",
        "visits_text": "5 / 10 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "Vitthal Niwas, Pashan Sus Road",
        "map_args": "event,'Vitthal Stores','Pashan','2.1 km','~8 min'"
    },
    {
        "id": "store4",
        "time": "09:45 AM",
        "ribbon": "orange",
        "ribbon_text": "Scheme eligibility disputed",
        "status": "Pending",
        "status_class": "rt-pending",
        "avatar": "🛒",
        "name": "Shivshakti Traders",
        "seg": "B",
        "seg_class": "seg-b",
        "type": "Kirana",
        "momentum": "↓ Trending down",
        "momentum_class": "down",
        "last_visit": "14 days",
        "due": "₹3,200",
        "due_class": "overdue",
        "target": "₹2,200",
        "visits_pct": "33%",
        "visits_text": "2 / 6 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "Shop 12, Kothrud",
        "map_args": "event,'Shivshakti Traders','Kothrud','0.5 km','~2 min'"
    },
    {
        "id": "store5",
        "time": "10:20 AM",
        "ribbon": "blue",
        "ribbon_text": "New owner since Feb",
        "status": "Pending",
        "status_class": "rt-pending",
        "avatar": "🛍️",
        "name": "Amol General Store",
        "seg": "B",
        "seg_class": "seg-b",
        "type": "Kirana",
        "momentum": "→ Flat",
        "momentum_class": "flat",
        "last_visit": "18 days",
        "due": "₹0",
        "due_class": "good",
        "target": "₹1,800",
        "visits_pct": "0%",
        "visits_text": "0 / 5 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "Warje Malwadi",
        "map_args": "event,'Amol General Store','Warje','3.2 km','~12 min'"
    },
    {
        "id": "store6",
        "time": "10:45 AM",
        "ribbon": "gray",
        "ribbon_text": "Visited · ORS focus",
        "status": "Done ✓",
        "status_class": "rt-done",
        "avatar": "💊",
        "name": "Sheetal Medical",
        "seg": "A",
        "seg_class": "seg-a",
        "type": "Chemist",
        "momentum": "↑ Trending up",
        "momentum_class": "up",
        "last_visit": "Today",
        "due": "₹0",
        "due_class": "good",
        "target": "₹3,800",
        "visits_pct": "66%",
        "visits_text": "8 / 12 done",
        "action_main": "Order booked",
        "action_class": "done",
        "address": "Kothrud Depot",
        "map_args": "event,'Sheetal Medical','Kothrud','0.3 km','~1 min'"
    }
]

insights = {
    "store1": '''<div class="insight-drawer" id="insight1"><div class="insight-row"><div class="insight-icon i-green">🏆</div><div class="insight-text">Best seasonal performer.</div></div></div>''',
    "store2": '''<div class="insight-drawer" id="insight2"><div class="insight-row"><div class="insight-icon i-red">⚠️</div><div class="insight-text">₹1,600 overdue for 18 days.</div></div></div>''',
    "store3": '''<div class="insight-drawer" id="insight3"><div class="insight-row"><div class="insight-icon i-yellow">📊</div><div class="insight-text">Ordering 47% of peer avg.</div></div></div>''',
    "store4": '''<div class="insight-drawer" id="insight4"><div class="insight-row"><div class="insight-icon i-orange">📋</div><div class="insight-text">Scheme disputed.</div></div></div>''',
    "store5": '''<div class="insight-drawer" id="insight5"><div class="insight-row"><div class="insight-icon i-blue">🆕</div><div class="insight-text">New owner.</div></div></div>''',
    "store6": '''<div class="insight-drawer" id="insight6"><div class="insight-row"><div class="insight-icon i-green">✅</div><div class="insight-text">Visit complete.</div></div></div>'''
}

def generate_cards():
    html = ""
    for idx, s in enumerate(stores):
        idx_num = idx + 1
        html += f'''
    <!-- ─ TIMELINE ITEM {idx_num}: {s['id']} ─ -->
    <div class="timeline-item">
      <div class="timeline-left">
        <div class="time-label">{s['time']}</div>
        <div class="timeline-dot"></div>
        <div class="timeline-line"></div>
      </div>
      
      <div class="store-card" onclick="handleCardTap(event,'{s['id']}')">
        <div class="ribbon ribbon-{s['ribbon']}"></div>
        <div class="ribbon-text ribbon-text-{s['ribbon']}" onclick="toggleInsight(event,'insight{idx_num}')">
          <span style="display:flex; align-items:center; gap:4px; flex:1; overflow:hidden; white-space:nowrap; text-overflow:ellipsis;">
            <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
            {s['ribbon_text']}
          </span>
          <span class="ribbon-status {s['status_class']}">{s['status']}</span>
        </div>
        {insights[s['id']]}
        <div class="card-body">
          
          <div class="card-top-row">
            <div class="store-avatar">{s['avatar']}</div>
            <div class="store-info">
              <div class="store-name-row">
                <div class="store-name">{s['name']}</div>
                <div class="seg-badge {s['seg_class']}">{s['seg']}</div>
                <button class="btn-map" onclick="openDir({s['map_args']}); event.stopPropagation()">
                  <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="3 11 22 2 13 21 11 13 3 11"/></svg>
                </button>
              </div>
              <div class="store-meta">
                <span class="store-type-badge">
                   <svg width="8" height="8" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
                   {s['type']}
                </span>
                <span class="momentum {s['momentum_class']}">{s['momentum']}</span>
              </div>
            </div>
          </div>

          <div class="address-line">
             <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
             {s['address']}
          </div>

          <div class="metrics-grid">
             <div class="m-box">
                <div class="m-val">{s['last_visit']}</div>
                <div class="m-lbl">LAST VISIT</div>
             </div>
             <div class="m-box">
                <div class="m-val {s['due_class']}">{s['due']}</div>
                <div class="m-lbl">DUE AMOUNT</div>
             </div>
             <div class="m-box">
                <div class="m-val">{s['target']}</div>
                <div class="m-lbl">TARGET ORDER</div>
             </div>
          </div>

          <div class="visits-bar-wrap">
             <div class="v-lbl">Monthly Visits</div>
             <div class="v-track"><div class="v-fill" style="width:{s['visits_pct']}"></div></div>
             <div class="v-val">{s['visits_text']}</div>
          </div>

          <div class="card-actions">
            <button class="btn-order {s['action_class']}" onclick="event.stopPropagation()">
              {'<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>' if s['action_class'] == 'done' else ''}
              {s['action_main']}
            </button>
            <button class="btn-reschedule" onclick="event.stopPropagation(); window.location.href='retailer.html?reschedule=true'">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
              Reschedule
            </button>
          </div>

        </div>
      </div>
    </div>
'''
    return html

css_code = '''
/* TIMELINE AND COMPRESSED CARD CSS FIX */
.store-list { display: flex; flex-direction: column; padding-top: 6px; padding-bottom: 20px; }
.timeline-item { display: flex; gap: 8px; position: relative; }
.timeline-left { width: 50px; display: flex; flex-direction: column; align-items: center; position: relative; flex-shrink: 0; padding-top: 24px; }
.time-label { font-size: 9px; font-weight: 700; color: var(--blue-main); text-align: center; margin-bottom: 6px; font-family: var(--mono); background: var(--blue-pale); padding: 3px 4px; border-radius: 4px; white-space: nowrap; }
.timeline-dot { width: 10px; height: 10px; background: var(--blue-main); border-radius: 50%; border: 2px solid white; box-shadow: 0 0 0 1px var(--blue-light); z-index: 2; }
.timeline-line { position: absolute; top: 60px; bottom: -24px; left: 50%; transform: translateX(-50%); width: 2px; background: var(--blue-light); z-index: 1; }
.timeline-item:last-child .timeline-line { display: none; }

.store-card { flex: 1; min-width: 0; background: white; border-radius: var(--radius-sm); border: 1px solid var(--gray-200); margin-bottom: 16px; overflow: hidden; cursor: pointer; box-shadow: 0 1px 3px rgba(0,0,0,0.02); }
.card-body { padding: 8px 10px; }
.ribbon-text { display: flex; justify-content: space-between; align-items: center; padding: 4px 10px; font-size: 10px; font-weight: 500; border-bottom: 1px solid var(--gray-100); }
.ribbon-status { padding: 1px 5px; border-radius: 12px; font-size: 8px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; }
.rt-done { background: #DCFCE7; color: #15803D; }
.rt-current { background: var(--blue-main); color: white; }
.rt-pending { background: var(--gray-200); color: var(--gray-600); }

.card-top-row { display: flex; align-items: flex-start; gap: 8px; margin-bottom: 6px; }
.store-avatar { width: 34px; height: 34px; background: #E8F0FD; border-radius: var(--radius-sm); display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0; }
.store-info { flex: 1; min-width: 0; }
.store-name-row { display: flex; align-items: center; gap: 4px; margin-bottom: 2px; }
.store-name { font-size: 13px; font-weight: 600; color: var(--gray-800); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.seg-badge { padding: 1px 4px; font-size: 9px; border-radius: 4px; font-weight: 700; }
.btn-map { width: 24px; height: 24px; border-radius: 4px; background: var(--blue-main); color: white; border: none; display: flex; align-items: center; justify-content: center; margin-left: auto; cursor: pointer; flex-shrink: 0; }

.store-meta { display: flex; align-items: center; gap: 6px; font-size: 10px; }
.store-type-badge { display: inline-flex; align-items: center; gap: 3px; padding: 1px 5px; background: var(--gray-100); color: var(--gray-600); border-radius: 4px; font-weight: 500; }

.address-line { display: flex; align-items: center; gap: 4px; font-size: 10px; color: var(--gray-500); margin-bottom: 8px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.metrics-grid { display: flex; gap: 4px; margin-bottom: 8px; }
.m-box { flex: 1; background: var(--gray-50); border-radius: var(--radius-sm); padding: 6px 2px; text-align: center; }
.m-val { font-size: 11px; font-weight: 600; color: var(--gray-800); margin-bottom: 1px; }
.m-val.overdue { color: var(--red); }
.m-val.good { color: var(--green); }
.m-lbl { font-size: 7px; font-weight: 600; color: var(--gray-400); text-transform: uppercase; letter-spacing: 0.2px; }

.visits-bar-wrap { display: flex; align-items: center; gap: 6px; margin-bottom: 10px; }
.v-lbl, .v-val { font-size: 9px; color: var(--gray-500); font-weight: 600; }
.v-track { flex: 1; height: 4px; background: var(--blue-main); border-radius: 2px; overflow: hidden; position: relative; }
.v-track::before { content: ''; position: absolute; inset: 0; background: var(--gray-200); }
.v-fill { position: absolute; left: 0; top: 0; height: 100%; background: var(--blue-main); border-radius: 2px; z-index: 1; }

.card-actions { display: flex; gap: 6px; }
.btn-order { flex: 2; padding: 6px; background: var(--white); color: var(--gray-800); border: 1px solid var(--gray-300); border-radius: var(--radius-sm); font-size: 12px; font-weight: 600; cursor: pointer; text-align: center; display:flex; justify-content:center; align-items:center; gap:4px; }
.btn-order.done { background: var(--green); color: white; border: none; }
.btn-reschedule { flex: 1; padding: 6px; background: var(--white); color: var(--gray-800); border: 1px solid var(--gray-300); border-radius: var(--radius-sm); font-size: 12px; font-weight: 600; cursor: pointer; display:flex; align-items:center; justify-content:center; gap:4px; }
'''

def apply_to_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find boundaries using regex to be completely sure we overwrite the whole list
    if filepath == 'route.html':
        pattern = r'(<div class="store-list" id="storeList">)[\s\S]*?(<!-- ── DIRECTION MINI PANEL ── -->)'
    else:
        # For feedback.html
        pattern = r'(<div class="store-list-wrap">)[\s\S]*?(<!-- ── OPTIMIZE ACTION ── -->)'

    def replace_func(match):
        start = match.group(1)
        end = match.group(2)
        if filepath == 'route.html':
            return start + "\n" + generate_cards() + "\n  </div><!-- end store-list -->\n\n  " + end
        else:
            return start + "\n" + generate_cards() + "\n  </div>\n\n  " + end

    new_content = re.sub(pattern, replace_func, content)
    
    # Strip any old injected CSS
    new_content = re.sub(r'/\* TIMELINE AND COMPRESSED CARD CSS \*/[\s\S]*?</style>', '</style>', new_content)
    new_content = re.sub(r'/\* TIMELINE AND COMPRESSED CARD CSS FIX \*/[\s\S]*?</style>', '</style>', new_content)
    new_content = re.sub(r'/\* REDESIGNED STORE CARD CSS \*/[\s\S]*?</style>', '</style>', new_content)
    
    # Inject new CSS
    new_content = new_content.replace('</style>', css_code + '\n</style>')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"Fixed {filepath}")

apply_to_file('route.html')
apply_to_file('feedback.html')
