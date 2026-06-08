import re

# Data for the 6 cards to generate them cleanly
stores = [
    {
        "id": "store1",
        "time": "08:00 AM",
        "ribbon": "green",
        "ribbon_text": "Top performer · ₹11,605 last May · Full credit available",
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
        "visits_pct": "75%",
        "visits_text": "24 / 32 done",
        "action_main": "Order booked",
        "action_class": "done",
        "address": "Shop 4, Kothrud Main Road, Pune",
        "map_args": "event,'Mahadev General Store','Kothrud','0.8 km','~3 min'"
    },
    {
        "id": "store2",
        "time": "08:30 AM",
        "ribbon": "red",
        "ribbon_text": "₹1,600 overdue · Collect ₹800 to unlock full credit",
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
        "visits_pct": "37%",
        "visits_text": "12 / 32 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "12 Pashan Main Market, Pune",
        "map_args": "event,'Dnyaneshwar Kirana','Pashan','1.4 km','~6 min'"
    },
    {
        "id": "store3",
        "time": "09:15 AM",
        "ribbon": "yellow",
        "ribbon_text": "47% of peer avg · Summer peak in 18 days",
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
        "visits_text": "16 / 32 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "Vitthal Niwas, Pashan Sus Road, Pune",
        "map_args": "event,'Vitthal Stores','Pashan','2.1 km','~8 min'"
    },
    {
        "id": "store4",
        "time": "09:45 AM",
        "ribbon": "orange",
        "ribbon_text": "Scheme S-001 eligibility disputed",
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
        "visits_pct": "40%",
        "visits_text": "13 / 32 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "Shop 12, Kothrud, Pune",
        "map_args": "event,'Shivshakti Traders','Kothrud','0.5 km','~2 min'"
    },
    {
        "id": "store5",
        "time": "10:20 AM",
        "ribbon": "blue",
        "ribbon_text": "New owner since Feb · 12% discount active",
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
        "visits_pct": "10%",
        "visits_text": "3 / 32 done",
        "action_main": "Take order",
        "action_class": "",
        "address": "Warje Malwadi, Pune",
        "map_args": "event,'Amol General Store','Warje','3.2 km','~12 min'"
    },
    {
        "id": "store6",
        "time": "10:45 AM",
        "ribbon": "gray",
        "ribbon_text": "Visited · ORS + electrolyte focus",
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
        "visits_pct": "80%",
        "visits_text": "26 / 32 done",
        "action_main": "Order booked",
        "action_class": "done",
        "address": "Kothrud Depot, Pune",
        "map_args": "event,'Sheetal Medical','Kothrud','0.3 km','~1 min'"
    }
]

insights = {
    "store1": '''<div class="insight-drawer" id="insight1">
        <div class="insight-row"><div class="insight-icon i-green">🏆</div><div class="insight-text"><strong>Best seasonal performer</strong> in Kothrud. Peak May order ₹11,605 — highest in territory. Owner self-directed, knows demand well.</div></div>
        <div class="insight-row"><div class="insight-icon i-green">✓</div><div class="insight-text">Credit clean · ₹15,000 available · Chiller unit present — push cold SKUs.</div></div>
        <div class="insight-suggest">"Mahadev bhai, summer peak 3 hafte mein aane wala hai — kya is baar bhi early stock karein?"</div>
      </div>''',
    "store2": '''<div class="insight-drawer" id="insight2">
        <div class="insight-row"><div class="insight-icon i-red">⚠️</div><div class="insight-text"><strong>₹1,600 overdue for 18 days.</strong> Available credit only ₹2,400. Collecting ₹800 unlocks full ₹4,000 credit for seasonal order.</div></div>
        <div class="insight-row"><div class="insight-icon i-yellow">🌡️</div><div class="insight-text">Owner complained last summer about 500ml juice stock-outs. Seasonal demand intent is there — clear payment first.</div></div>
        <div class="insight-suggest">"Ek kaam karte hain — ₹800 abhi settle kar lete hain, phir summer ka order bhi daal dete hain saath mein."</div>
      </div>''',
    "store3": '''<div class="insight-drawer" id="insight3">
        <div class="insight-row"><div class="insight-icon i-yellow">📊</div><div class="insight-text"><strong>Ordering 47% of peer average</strong> for summer beverages. Similar A-segment kiranas in Pashan are at 138 units — this outlet is at 65.</div></div>
        <div class="insight-row"><div class="insight-icon i-red">📦</div><div class="insight-text">Last April: ran out of 200ml juice mid-month, had to turn customers away. Owner objection: dead stock fear.</div></div>
        <div class="insight-suggest">"Last April aapne khud bola tha ki juice khatam hua — Pashan ki similar dukaanein 138 unit le rahi hain, aap 110 se start karo."</div>
      </div>''',
    "store4": '''<div class="insight-drawer" id="insight4">
        <div class="insight-row"><div class="insight-icon i-orange">📋</div><div class="insight-text"><strong>Owner believes he is not eligible</strong> for Scheme S-001 (Buy 12 Get 2 Free). He IS eligible — B-segment qualifies. Settlement pending 28 days.</div></div>
        <div class="insight-row"><div class="insight-icon i-red">📉</div><div class="insight-text">Last visit order dropped to ₹2,100 — owner said "I'll see what scheme I get first." Relationship strained.</div></div>
        <div class="insight-suggest">"Aapko scheme S-001 milti hai — B-segment eligible hai. Settlement 28 din mein hogi. Confirm karke phir order book karte hain."</div>
      </div>''',
    "store5": '''<div class="insight-drawer" id="insight5">
        <div class="insight-row"><div class="insight-icon i-blue">🆕</div><div class="insight-text"><strong>New owner since February.</strong> Only 2 months of data. Previous owner retired. New owner is cautious — needs 2-3 visits to build trust.</div></div>
        <div class="insight-row"><div class="insight-icon i-green">🎁</div><div class="insight-text">Eligible for S-004: 12% off first order (activated Feb). Similar Warje outlets avg 95 units summer beverages — start conservative at 40.</div></div>
        <div class="insight-suggest">"Is area ki similar dukaanein pichle summer mein 95 unit le rahi thi — aapke liye 40 se start karna safe rahega, aur pehle order pe 12% off bhi milega."</div>
      </div>''',
    "store6": '''<div class="insight-drawer" id="insight6">
        <div class="insight-row"><div class="insight-icon i-green">✅</div><div class="insight-text"><strong>Visit complete.</strong> ₹3,800 booked. Heavy ORS and electrolyte loading. Competitor pitching energy drinks — flagged to ASM.</div></div>
      </div>'''
}

def generate_cards():
    html = ""
    for idx, s in enumerate(stores):
        idx_num = idx + 1
        
        # Build the HTML
        html += f'''
    <!-- ─ STORE {idx_num}: {s['id']} ─ -->
    <div class="store-card" onclick="handleCardTap(event,'{s['id']}')">
      <div class="ribbon ribbon-{s['ribbon']}"></div>
      <div class="ribbon-text ribbon-text-{s['ribbon']}" onclick="toggleInsight(event,'insight{idx_num}')">
        <span style="display:flex; align-items:center; gap:4px; flex:1; overflow:hidden; white-space:nowrap; text-overflow:ellipsis;">
          <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
          {s['ribbon_text']}
        </span>
        <span class="ribbon-status {s['status_class']}">{s['status']}</span>
      </div>
      {insights[s['id']]}
      <div class="card-body">
        
        <div class="card-top-row" style="display: flex; justify-content: space-between; align-items: flex-start; gap: 8px;">
          
          <!-- Left Part: Avatar, Name, Badges -->
          <div style="display: flex; align-items: flex-start; gap: 10px; flex: 1; min-width: 0;">
            <div class="store-avatar">{s['avatar']}</div>
            <div class="store-info">
              <div class="store-name-row">
                <div class="store-name">{s['name']}</div>
                <div class="seg-badge {s['seg_class']}">{s['seg']}</div>
              </div>
              <div class="store-meta">
                <span class="store-type-badge">
                   <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
                   {s['type']}
                </span>
                <span class="momentum {s['momentum_class']}">{s['momentum']}</span>
              </div>
            </div>
          </div>
          
          <!-- Right Part: Address, Button, Time -->
          <div style="display: flex; flex-direction: column; align-items: flex-end; flex-shrink: 0; max-width: 130px;">
            <div style="display: flex; align-items: flex-start; gap: 6px; text-align: right;">
              <div class="address-line-small" style="font-size: 10px; color: var(--gray-500); line-height: 1.2; padding-top: 2px;">
                 {s['address']}
              </div>
              <button class="btn-map" onclick="openDir({s['map_args']}); event.stopPropagation()">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="3 11 22 2 13 21 11 13 3 11"/></svg>
              </button>
            </div>
            <div class="visit-time" style="font-size: 10px; font-weight: 600; color: var(--blue-main); margin-top: 4px; padding-right: 2px;">
               {s['time']}
            </div>
          </div>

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
           <div class="v-lbl">Visits</div>
           <div class="v-track"><div class="v-fill" style="width:{s['visits_pct']}"></div></div>
           <div class="v-val">{s['visits_text']}</div>
        </div>

        <div class="card-actions">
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
        </div>

      </div>
    </div>
'''
    return html

css_code = '''
/* REDESIGNED STORE CARD CSS */
.store-card { background: white; border-radius: var(--radius-sm); border: 1px solid var(--gray-200); margin-bottom: 12px; overflow: hidden; position: relative; cursor: pointer; }
.card-body { padding: 12px 14px 14px; }
.ribbon-text { display: flex; justify-content: space-between; align-items: center; padding: 6px 12px; font-size: 11px; font-weight: 500; border-bottom: 1px solid var(--gray-100); }
.ribbon-status { padding: 2px 6px; border-radius: 12px; font-size: 9px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; }
.rt-done { background: #DCFCE7; color: #15803D; }
.rt-current { background: var(--blue-main); color: white; }
.rt-pending { background: var(--gray-200); color: var(--gray-600); }

.card-top-row { margin-bottom: 12px; }
.store-avatar { width: 44px; height: 44px; background: #E8F0FD; border-radius: var(--radius-sm); display: flex; align-items: center; justify-content: center; font-size: 20px; flex-shrink: 0; }
.store-info { flex: 1; min-width: 0; }
.store-name-row { display: flex; align-items: center; gap: 6px; margin-bottom: 4px; }
.store-name { font-size: 15px; font-weight: 600; color: var(--gray-800); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.seg-badge { padding: 2px 5px; font-size: 10px; border-radius: 4px; font-weight: 700; }
.btn-map { width: 28px; height: 28px; border-radius: 4px; background: var(--blue-main); color: white; border: none; display: flex; align-items: center; justify-content: center; cursor: pointer; flex-shrink: 0; }

.store-meta { display: flex; align-items: center; gap: 6px; font-size: 11px; flex-wrap: wrap; }
.momentum { white-space: nowrap; }
.store-type-badge { display: inline-flex; align-items: center; gap: 4px; padding: 2px 6px; background: var(--gray-100); color: var(--gray-600); border-radius: 4px; font-weight: 500; }

.metrics-grid { display: flex; gap: 6px; margin-bottom: 12px; }
.m-box { flex: 1; background: var(--gray-50); border-radius: var(--radius-sm); padding: 8px 4px; text-align: center; }
.m-val { font-size: 13px; font-weight: 600; color: var(--gray-800); margin-bottom: 2px; }
.m-val.overdue { color: var(--red); }
.m-val.good { color: var(--green); }
.m-lbl { font-size: 9px; font-weight: 500; color: var(--gray-400); text-transform: uppercase; letter-spacing: 0.5px; }

.visits-bar-wrap { display: flex; align-items: center; gap: 8px; margin-bottom: 12px; }
.v-lbl, .v-val { font-size: 10px; color: var(--gray-500); font-weight: 500; }
.v-track { flex: 1; height: 4px; background: var(--blue-main); border-radius: 2px; overflow: hidden; position: relative; }
.v-track::before { content: ''; position: absolute; inset: 0; background: var(--gray-200); }
.v-fill { position: absolute; left: 0; top: 0; height: 100%; background: var(--blue-main); border-radius: 2px; z-index: 1; }

.card-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.btn-cta { padding: 10px 8px; border-radius: var(--radius-sm); font-size: 13px; font-weight: 600; cursor: pointer; text-align: center; display:flex; justify-content:center; align-items:center; gap:6px; white-space: nowrap; }
.btn-take-order { flex: 1; min-width: 100%; background: var(--blue-main); color: white; border: none; }
.btn-take-order.done { background: var(--green); color: white; border: none; }
.btn-reschedule-cta { flex: 1; min-width: calc(50% - 4px); background: white; color: #D97706; border: 1px solid #FDE68A; }
.btn-view-info { flex: 1; min-width: calc(50% - 4px); background: white; color: var(--gray-600); border: 1px solid var(--gray-300); }
'''

def apply_to_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the store list div
    start_tag = '<div class="store-list" id="storeList">'
    if filepath == 'feedback.html':
        start_tag = '<div class="store-list-wrap">'
    
    start_idx = content.find(start_tag)
    
    end_str = '</div><!-- end store-list -->'
    if filepath == 'feedback.html':
        end_str = '</div>\\n  </div>'
        
    end_idx = content.find(end_str, start_idx)

    if start_idx != -1 and end_idx != -1:
        import re
        content = re.sub(r'/\* REDESIGNED STORE CARD CSS \*/[\s\S]*?</style>', '</style>', content)
        new_content = content[:start_idx + len(start_tag)] + "\n" + generate_cards() + "\n  " + content[end_idx:]
        
        # Inject CSS
        new_content = new_content.replace('</style>', css_code + '\n</style>')
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")
    else:
        print(f"Could not find injection points in {filepath}")

apply_to_file('route.html')
