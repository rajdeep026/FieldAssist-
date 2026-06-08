import re

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split using the pattern the file uses
    parts = content.split('<!-- ─ STORE ')
    if len(parts) == 1:
        # feedback.html uses <!-- Store
        parts = content.split('<!-- Store ')
        
    new_parts = [parts[0]]

    for part in parts[1:]:
        dir_m = re.search(r'<button class="btn-dir" onclick="([^"]+)">', part)
        if dir_m:
            open_dir = dir_m.group(1)
            map_btn = f'''<button class="btn-map" onclick="{open_dir}; event.stopPropagation()">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polygon points="3 11 22 2 13 21 11 13 3 11"/></svg>
            <span style="font-size:9px; margin-left:3px; font-weight:700;">MAP</span>
          </button>'''
            
            # Replace seg-badge with the map button
            part = re.sub(r'<div class="seg-badge[^>]*>.*?</div>', map_btn, part)
            
            # Replace btn-dir with reschedule
            reschedule_btn = '''<button class="btn-reschedule" onclick="event.stopPropagation(); window.location.href='retailer.html?reschedule=true'">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            Reschedule
          </button>'''
            part = re.sub(r'<button class="btn-dir"[^>]*>[\s\S]*?</button>', reschedule_btn, part)
            
            # Change Take order to Order Now
            part = part.replace('Take order', 'Order Now')
            
        new_parts.append(part)

    with open(filepath, 'w', encoding='utf-8') as f:
        joiner = '<!-- ─ STORE ' if '<!-- ─ STORE ' in content else '<!-- Store '
        f.write(joiner.join(new_parts))

process_file('route.html')
process_file('feedback.html')
