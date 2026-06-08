import re

with open('route.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find the start of store-list
start_idx = html.find('<div class="store-list" id="storeList">')
if start_idx == -1:
    print("Error: Could not find store-list")
    exit(1)

# Find the start of notif-list
notif_idx = html.find('<div class="notif-list">')
if notif_idx == -1:
    print("Error: Could not find notif-list")
    exit(1)

top_html = html[:start_idx]
bottom_html = html[notif_idx:]

# We need 10 store cards. We will generate them.
stores = [
    {
        "id": "store1", "name": "Mahadev General Store", "seg": "A", "seg_class": "seg-a",
        "type": "High Kirana", "momentum": "↑ Trending up", "momentum_class": "up",
        "address": "Shop 4, Kothrud Main Road, Pune", "time": "08:00 AM",
        "last_visit": "3 days", "due": "₹0", "due_class": "good", "target": "₹5,800",
        "visits_pct": 75, "visits_text": "24 / 32 done",
        "ribbon": "green", "ribbon_text": "Top performer · ₹11,605 last May · Full credit available", "status": "Done ✓", "status_class": "rt-done",
        "insight_icon1": "🏆", "insight_color1": "i-green", "insight_text1": "<strong>Best seasonal performer</strong> in Kothrud. Peak May order ₹11,605 — highest in territory.",
        "insight_icon2": "✓", "insight_color2": "i-green", "insight_text2": "Credit clean · ₹15,000 available · Chiller unit present — push cold SKUs.",
        "suggest": "\"Mahadev bhai, summer peak 3 hafte mein aane wala hai — kya is baar bhi early stock karein?\"",
        "action_main": "Order booked", "action_class": "done"
    },
    {
        "id": "store2", "name": "Dnyaneshwar Kirana", "seg": "C", "seg_class": "seg-c",
        "type": "Small Kirana", "momentum": "→ Flat", "momentum_class": "flat",
        "address": "12 Pashan Main Market, Pune", "time": "08:30 AM",
        "last_visit": "12 days", "due": "₹1,600", "due_class": "overdue", "target": "₹1,500",
        "visits_pct": 37, "visits_text": "3 / 8 done",
        "ribbon": "red", "ribbon_text": "₹1,600 overdue · Collect ₹800 to unlock full credit", "status": "Current", "status_class": "rt-current",
        "insight_icon1": "⚠️", "insight_color1": "i-red", "insight_text1": "<strong>₹1,600 overdue for 18 days.</strong> Available credit only ₹2,400.",
        "insight_icon2": "🌡️", "insight_color2": "i-yellow", "insight_text2": "Owner complained last summer about 500ml juice stock-outs.",
        "suggest": "\"Ek kaam karte hain — ₹800 abhi settle kar lete hain, phir summer ka order bhi daal dete hain saath mein.\"",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store3", "name": "New Life Pharmacy", "seg": "B", "seg_class": "seg-b",
        "type": "Chemist", "momentum": "↓ Trending down", "momentum_class": "down",
        "address": "Opp. Ruby Hall Clinic, Pune", "time": "09:15 AM",
        "last_visit": "7 days", "due": "₹4,200", "due_class": "overdue", "target": "₹2,500",
        "visits_pct": 50, "visits_text": "8 / 16 done",
        "ribbon": "gray", "ribbon_text": "Pending · High churn risk", "status": "Pending", "status_class": "rt-pending",
        "insight_icon1": "📉", "insight_color1": "i-red", "insight_text1": "Order drops consistently. Competitor presence increasing.",
        "insight_icon2": "ℹ️", "insight_color2": "i-blue", "insight_text2": "Focus on high-margin medical supplements.",
        "suggest": "Discuss long-term margins to retain relationship.",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store4", "name": "Shivshakti Traders", "seg": "A", "seg_class": "seg-a",
        "type": "Wholesale", "momentum": "↑ Trending up", "momentum_class": "up",
        "address": "Market Yard, Pune", "time": "10:00 AM",
        "last_visit": "1 day", "due": "₹0", "due_class": "good", "target": "₹15,000",
        "visits_pct": 90, "visits_text": "36 / 40 done",
        "ribbon": "blue", "ribbon_text": "Eligible for Scheme S-001", "status": "Current", "status_class": "rt-current",
        "insight_icon1": "📦", "insight_color1": "i-blue", "insight_text1": "High volume mover. Perfect for Scheme S-001 bulk targets.",
        "insight_icon2": "✓", "insight_color2": "i-green", "insight_text2": "Payments always on time.",
        "suggest": "Pitch Scheme S-001 forcefully for Q3 targets.",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store5", "name": "Patil Provision", "seg": "B", "seg_class": "seg-b",
        "type": "Medium Kirana", "momentum": "→ Flat", "momentum_class": "flat",
        "address": "Baner Road, Pune", "time": "10:30 AM",
        "last_visit": "5 days", "due": "₹500", "due_class": "good", "target": "₹3,200",
        "visits_pct": 60, "visits_text": "12 / 20 done",
        "ribbon": "gray", "ribbon_text": "Pending", "status": "Pending", "status_class": "rt-pending",
        "insight_icon1": "ℹ️", "insight_color1": "i-blue", "insight_text1": "Steady buyer of snacks and beverages.",
        "insight_icon2": "💬", "insight_color2": "i-gray", "insight_text2": "Needs reminder about upcoming summer offers.",
        "suggest": "Share the new beverage catalogue.",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store6", "name": "Sheetal Medical", "seg": "A", "seg_class": "seg-a",
        "type": "Chemist", "momentum": "↑ Trending up", "momentum_class": "up",
        "address": "Kothrud Depot, Pune", "time": "10:45 AM",
        "last_visit": "Today", "due": "₹0", "due_class": "good", "target": "₹3,800",
        "visits_pct": 80, "visits_text": "26 / 32 done",
        "ribbon": "gray", "ribbon_text": "Visited · ORS + electrolyte focus", "status": "Done ✓", "status_class": "rt-done",
        "insight_icon1": "✅", "insight_color1": "i-green", "insight_text1": "<strong>Visit complete.</strong> ₹3,800 booked. Heavy ORS and electrolyte loading. Competitor pitching energy drinks — flagged to ASM.",
        "insight_icon2": "", "insight_color2": "", "insight_text2": "",
        "suggest": "",
        "action_main": "Order booked", "action_class": "done"
    },
    {
        "id": "store7", "name": "Sai Supermarket", "seg": "A", "seg_class": "seg-a",
        "type": "Supermarket", "momentum": "↑ Trending up", "momentum_class": "up",
        "address": "FC Road, Pune", "time": "11:30 AM",
        "last_visit": "2 days", "due": "₹0", "due_class": "good", "target": "₹18,000",
        "visits_pct": 85, "visits_text": "17 / 20 done",
        "ribbon": "green", "ribbon_text": "High priority · Premium SKUs", "status": "Pending", "status_class": "rt-pending",
        "insight_icon1": "🌟", "insight_color1": "i-green", "insight_text1": "Excellent location. Sells premium SKUs very fast.",
        "insight_icon2": "✓", "insight_color2": "i-green", "insight_text2": "Zero credit issues.",
        "suggest": "Introduce the new premium organic range.",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store8", "name": "Ganesh Stores", "seg": "C", "seg_class": "seg-c",
        "type": "Small Kirana", "momentum": "↓ Trending down", "momentum_class": "down",
        "address": "Deccan Gymkhana, Pune", "time": "12:15 PM",
        "last_visit": "15 days", "due": "₹2,100", "due_class": "overdue", "target": "₹1,000",
        "visits_pct": 25, "visits_text": "2 / 8 done",
        "ribbon": "red", "ribbon_text": "Payment highly overdue", "status": "Pending", "status_class": "rt-pending",
        "insight_icon1": "⚠️", "insight_color1": "i-red", "insight_text1": "Persistent payment delays. Do not extend further credit.",
        "insight_icon2": "", "insight_color2": "", "insight_text2": "",
        "suggest": "Focus strictly on recovering the overdue amount.",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store9", "name": "Bharat Medicals", "seg": "B", "seg_class": "seg-b",
        "type": "Chemist", "momentum": "→ Flat", "momentum_class": "flat",
        "address": "Camp Area, Pune", "time": "01:00 PM",
        "last_visit": "4 days", "due": "₹0", "due_class": "good", "target": "₹4,500",
        "visits_pct": 55, "visits_text": "11 / 20 done",
        "ribbon": "gray", "ribbon_text": "Standard Follow-up", "status": "Pending", "status_class": "rt-pending",
        "insight_icon1": "ℹ️", "insight_color1": "i-blue", "insight_text1": "Steady, predictable order history.",
        "insight_icon2": "💊", "insight_color2": "i-gray", "insight_text2": "Ensure essential meds stock is full.",
        "suggest": "Check if they need early refill before the weekend.",
        "action_main": "Take order", "action_class": ""
    },
    {
        "id": "store10", "name": "Kalyani Provisions", "seg": "A", "seg_class": "seg-a",
        "type": "High Kirana", "momentum": "↑ Trending up", "momentum_class": "up",
        "address": "Kalyani Nagar, Pune", "time": "02:30 PM",
        "last_visit": "6 days", "due": "₹0", "due_class": "good", "target": "₹8,200",
        "visits_pct": 70, "visits_text": "28 / 40 done",
        "ribbon": "blue", "ribbon_text": "Volume growth detected", "status": "Pending", "status_class": "rt-pending",
        "insight_icon1": "📈", "insight_color1": "i-blue", "insight_text1": "Sales volume increased by 15% last month.",
        "insight_icon2": "✓", "insight_color2": "i-green", "insight_text2": "Good relationship with owner.",
        "suggest": "Discuss placing a dedicated end-cap display.",
        "action_main": "Take order", "action_class": ""
    }
]

cards_html = ""
for idx, s in enumerate(stores):
    idx_num = idx + 1
    
    insight_html = ""
    if s["insight_icon1"]:
        insight_html += f'<div class="insight-row"><div class="insight-icon {s["insight_color1"]}">{s["insight_icon1"]}</div><div class="insight-text">{s["insight_text1"]}</div></div>\n        '
    if s["insight_icon2"]:
        insight_html += f'<div class="insight-row"><div class="insight-icon {s["insight_color2"]}">{s["insight_icon2"]}</div><div class="insight-text">{s["insight_text2"]}</div></div>\n        '
    if s["suggest"]:
        insight_html += f'<div class="insight-suggest">{s["suggest"]}</div>'

    icon_done = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>'
    
    cards_html += f'''
    <!-- ─ STORE {idx_num}: {s['id']} ─ -->
    <div class="store-card" onclick="window.location.href='retailer.html?store=' + encodeURIComponent('{s['id']}')">
      <div class="ribbon ribbon-{s['ribbon']}"></div>
      <div class="ribbon-text ribbon-text-{s['ribbon']}" onclick="toggleInsight(event,'insight{idx_num}')">
        <span style="display:flex; align-items:center; gap:4px; flex:1; overflow:hidden; white-space:nowrap; text-overflow:ellipsis;">
          <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
          {s['ribbon_text']}
        </span>
        <span class="ribbon-status {s['status_class']}">{s['status']}</span>
      </div>
      <div class="insight-drawer" id="insight{idx_num}">
        {insight_html}
      </div>
      <div class="card-body">
        
        <div class="card-top-row" style="display: flex; justify-content: space-between; align-items: flex-start; gap: 8px;">
          
          <!-- Left Part: Avatar, Name, Badges -->
          <div style="display: flex; align-items: flex-start; gap: 10px; flex: 1; min-width: 0;">
            <div class="store-avatar">{'💊' if 'Chemist' in s['type'] else '🏪' if 'High' in s['type'] else '🛒'}</div>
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
              <button class="btn-map" onclick="openDir(event,'{s['name']}','Pune','1.0 km','~5 min'); event.stopPropagation()">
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
           <div class="v-track"><div class="v-fill" style="width:{s['visits_pct']}%"></div></div>
           <div class="v-val">{s['visits_text']}</div>
        </div>

        <div class="card-actions">
          <button class="btn-cta btn-take-order {s['action_class']}" onclick="event.stopPropagation(); window.location.href='order.html?store=' + encodeURIComponent('{s['id']}')">
            {icon_done if s['action_class'] == 'done' else ''}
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

new_middle = '''<div class="store-list" id="storeList">
''' + cards_html + '''
  </div><!-- end store-list -->

  <!-- ── NOTIFICATION PANEL ── -->
  <div class="notif-overlay" id="notifPanel">
    <div class="notif-header">
      <div class="notif-title">Notifications</div>
      <button class="notif-close" onclick="closeNotif()">✕</button>
    </div>
    '''

final_html = top_html + new_middle + bottom_html

with open('route.html', 'w', encoding='utf-8') as f:
    f.write(final_html)
