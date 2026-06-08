import re

with open('retailer.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add onclick to .lo-cta
content = content.replace(
    '<div class="lo-cta">', 
    '<div class="lo-cta" onclick="openPopup(\'pastOrderPopup\')">'
)

# 2. Add onclick to .btn-order
content = content.replace(
    '<button class="btn-order">', 
    '<button class="btn-order" onclick="window.location.href=\'order.html\'">'
)

# 3. Add pastOrderPopup HTML
popup_html = """
  <!-- ── PAST ORDER POPUP ── -->
  <div class="popup-overlay" id="pastOrderPopup" onclick="handleOverlay(event,'pastOrderPopup')">
    <div class="popup-sheet">
      <div class="popup-handle-row">
        <div class="popup-handle"></div>
        <button class="popup-close" onclick="closePopup('pastOrderPopup')">✕</button>
      </div>
      <div class="popup-header">
        <div class="popup-header-title">📦 Past Order (Feb 23) <span style="font-size:11px;background:var(--gray-800);color:white;padding:2px 8px;border-radius:20px;font-weight:500">₹5,800</span></div>
        <div class="popup-header-sub">Mahadev General Store · GT1 · Kothrud</div>
      </div>
      <div class="popup-body">
        
        <div class="p-offer-item" style="cursor:default">
          <div class="p-offer-collapsed" style="padding:14px">
            <span class="p-offer-emoji" style="background:#F0FDF4">🧃</span>
            <div class="p-offer-title">Mixed Fruit Juice 1L</div>
            <div style="font-size:13px;font-weight:600;color:var(--gray-800);margin-left:auto">24 units</div>
          </div>
        </div>

        <div class="p-offer-item" style="cursor:default">
          <div class="p-offer-collapsed" style="padding:14px">
            <span class="p-offer-emoji" style="background:#FFF7ED">🍪</span>
            <div class="p-offer-title">Chocolate Biscuits 100g</div>
            <div style="font-size:13px;font-weight:600;color:var(--gray-800);margin-left:auto">48 units</div>
          </div>
        </div>

        <div class="p-offer-item" style="cursor:default">
          <div class="p-offer-collapsed" style="padding:14px">
            <span class="p-offer-emoji" style="background:#FEF2F2">🍜</span>
            <div class="p-offer-title">Maggie Noodles</div>
            <div style="font-size:13px;font-weight:600;color:var(--gray-800);margin-left:auto">30 units</div>
          </div>
        </div>

      </div>
    </div>
  </div>
"""

# Insert before <!-- ── RESCHEDULE BOTTOM SHEET ── -->
content = content.replace('<!-- ── RESCHEDULE BOTTOM SHEET ── -->', popup_html + '\n  <!-- ── RESCHEDULE BOTTOM SHEET ── -->')

with open('retailer.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated retailer.html successfully.")
