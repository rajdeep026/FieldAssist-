import re
import json

data = {
    "1": [
        {"icon": "⚡", "title": "Maggie Noodles not ordered — 30 days", "detail": "The last order was Jan 27. The average reorder cycle is 18 days — already 12 days overdue. Outlet likely out of stock.", "script": "\"Bhai 30 din ho gaye Maggie ka order nahi hua — stock khatam ho gaya hoga, aaj daal dete hain.\""},
        {"icon": "💰", "title": "Today's sale potential — ₹3,000", "detail": "Based on the last 3 visits, this outlet averages ₹2,200 per order. Pending SKUs across noodles, biscuits, and cold drinks can unlock ₹3,000 today.", "script": "\"Aaj teen category mein order karein toh ₹3,000 ka order ho sakta hai — scheme bhi active hai.\""},
        {"icon": "🥤", "title": "Cold drink stock available — order now", "detail": "Summer peak starts in 3 weeks. The distributor has full cold drink inventory now. Last year this outlet ran out in April.", "script": "\"Abhi stock available hai — peak se pehle order karo, April mein milna mushkil ho jaata hai.\""},
        {"icon": "🍫", "title": "Chocolate biscuits delivered last month — check stock", "detail": "24 units delivered Feb 3. Typical sell rate suggests 18-20 units sold by now. Good time to reorder before stock runs out.", "script": "\"Last month 24 units aaye the — ab tak 18-20 bik gaye honge, aaj reorder kar dete hain?\""}
    ],
    "2": [
        {"icon": "🔴", "title": "Credit overdue 2 months — ₹3,200 pending", "detail": "Outstanding since Dec 14. Credit limit ₹7,000 — only ₹3,800 available. Collecting ₹1,600 today unlocks full credit headroom for seasonal order.", "script": "\"Bhai ₹1,600 abhi de do — baaki next visit mein, aur aaj ka order bhi ho jaayega saath mein.\""},
        {"icon": "⚡", "title": "Seasonal opportunity — cold drinks peak incoming", "detail": "Summer peak is 3 weeks away. This outlet ordered zero cold drinks advance last year — ran short in April. Similar B-segment outlets are already stocking up.", "script": "\"Pichhle saal April mein stock khatam hua tha — is baar pehle se 60 units daal dete hain.\""},
        {"icon": "🎁", "title": "Active scheme — Buy 12 get 2 free on juice", "detail": "Scheme S-001 valid till May 31. This outlet is B-segment — fully eligible. Owner unaware of eligibility — clarify before pitching order.", "script": "\"Aapko yeh scheme milti hai — 12 juice pe 2 free. Aaj 12 units daalein toh seedha faayda.\""}
    ],
    "3": [
        {"icon": "🔥", "title": "Aam Panna selling fast nearby — stock up now", "detail": "3 retailers in same locality recorded 2x Aam Panna sales this week. This outlet has 12 units left — at current rate runs out in 4 days.", "script": "\"Is area mein Aam Panna bahut chal raha hai — aapke paas sirf 4 din ka stock bacha hai, aaj hi order karo.\""},
        {"icon": "👀", "title": "Neighbour bought 200 units — you're at 50", "detail": "Patil Kirana 400m away ordered 200 units of Aam Panna last week. You are at 50 units — if nearby stock runs out consumers will go there not here.", "script": "\"Paas ki dukaan ne 200 unit liye hain — aap 50 pe ho, customer unke paas jaayega, aaj stock badhao.\""},
        {"icon": "☀️", "title": "Summer peak 3 weeks away — advance order window", "detail": "Last summer this outlet sold 180 units of Aam Panna in April-May. Current stock covers less than 2 weeks of that demand rate.", "script": "\"Last year April-May mein 180 unit bika tha — abhi advance order karo warna peak pe stock nahi milega.\""}
    ],
    "4": [
        {"icon": "🎁", "title": "Buy 20 shampoos — get 2 free today", "detail": "Scheme S-002 active till month end. This outlet averages 15 units per order — just 5 more units unlocks 2 free bottles worth ₹180.", "script": "\"Sirf 5 extra unit lo — 2 bottle free milenge, ₹180 ka seedha faayda aaj hi.\""},
        {"icon": "📦", "title": "Last shampoo order was 22 days ago", "detail": "Typical reorder cycle is 15 days. Outlet is 7 days overdue — shelf likely running low on top SKUs.", "script": "\"22 din ho gaye shampoo ka order nahi hua — stock khatam hone wala hoga, aaj daal dete hain.\""},
        {"icon": "💰", "title": "Scheme ends this month — act now", "detail": "Only 8 days left on this scheme. Next scheme cycle starts June — no free bottle offer confirmed yet.", "script": "\"Yeh scheme sirf 8 din aur hai — aaj order karo warna free bottle ka mauka jaayega.\""}
    ],
    "5": [
        {"icon": "🏆", "title": "7 weeks optimised — 1 week left for 100 points", "detail": "Outlet has maintained planogram compliance for 7 consecutive weeks. One more week unlocks 100 loyalty points redeemable against next order value.", "script": "\"Sirf ek aur hafte ki optimisation — 100 points milenge jo next order mein seedha discount denge.\""},
        {"icon": "📊", "title": "Store ranking improved — top 30% in territory", "detail": "Consistent optimisation moved this outlet from bottom 50% to top 30% in Pune West territory ranking this quarter.", "script": "\"Aapki dukaan ab territory ki top 30% mein hai — ek aur hafte mein aur upar jaayenge.\""},
        {"icon": "⚡", "title": "Complete optimisation — unlock bonus scheme access", "detail": "100 point milestone unlocks access to exclusive distributor schemes not available to non-optimised outlets.", "script": "\"100 points ke baad special schemes milenge jo doosri dukaanon ko nahi milti — worth karna hai.\""}
    ],
    "6": [
        {"icon": "☀️", "title": "Summer here — locality stocked cold drinks already", "detail": "6 out of 8 nearby outlets have placed advance cold drink orders this week. This outlet is among the 2 that haven't — risk of losing walk-in consumers.", "script": "\"Is area ki 6 dukaanon ne cold drink stock kar li — aap nahi karoge toh customer unke paas jaayega.\""},
        {"icon": "🧊", "title": "This outlet has zero advance cold drink stock", "detail": "Current inventory shows no cold drink SKUs ordered in last 30 days. Peak demand starts in 18 days — lead time for delivery is 5-7 days.", "script": "\"Abhi order nahi kiya toh peak pe stock nahi milega — delivery mein 5-7 din lagte hain.\""},
        {"icon": "📈", "title": "Last summer cold drink sold 3x in this area", "detail": "Area-level data shows cold drink sales tripled in April-May last year. Suggested advance order: 90 units across top 3 SKUs.", "script": "\"Last year is area mein cold drink 3 guna bika — 90 units se start karo, khatam hone se pehle reorder kar lena.\""}
    ],
    "7": [
        {"icon": "👀", "title": "Neighbour bought 200 biscuit units — you're at 50", "detail": "Sharma Kirana 300m away ordered 200 units of new chocolate biscuits last week. At 50 units you risk stock-out if consumer demand shifts your way.", "script": "\"Paas ki dukaan ne 200 unit liye — aap 50 pe ho, demand aai toh stock khatam ho jaayega.\""},
        {"icon": "🍫", "title": "New chocolate biscuit moving fast in locality", "detail": "New SKU launched 3 weeks ago. Territory data shows 4x sell rate vs standard biscuits in first month. Early stocking captures new consumer habit.", "script": "\"Yeh naya biscuit area mein bahut chal raha hai — pehle stock karo toh customer aapke paas aayega.\""},
        {"icon": "💰", "title": "Bulk order discount active — 10% off on 100+ units", "detail": "Current scheme gives 10% discount on orders above 100 units. Moving from 50 to 100 units saves ₹240 and matches competitor stock level.", "script": "\"100 unit karo toh 10% off milega — ₹240 bachega aur neighbour ke barabar bhi ho jaoge.\""}
    ],
    "8": [
        {"icon": "⚠️", "title": "Low sales flagged — store optimisation needed", "detail": "Area manager flagged this outlet for below-target performance. Root cause identified as poor shelf visibility — top SKUs placed at bottom shelf, slow movers at eye level.", "script": "\"Manager ne flag kiya hai — fast moving items neeche hain, upar laao toh sales seedha badhegi.\""},
        {"icon": "📉", "title": "Sales down 18% vs last month same period", "detail": "February sales ₹43,000 vs ₹52,000 same period last year. Decline started when shelf layout changed 6 weeks ago after new stock arrival.", "script": "\"6 hafte pehle se sales giri hai — shelf layout theek karo, ₹9,000 ka gap cover ho sakta hai.\""},
        {"icon": "🛠️", "title": "Planogram fix can recover ₹800 weekly revenue", "detail": "Similar outlets that corrected shelf layout saw average ₹800 weekly sales uplift within 2 weeks. Fix takes less than 15 minutes.", "script": "\"15 minute mein shelf theek karo — similar dukaanon mein ₹800 weekly extra aaya, aapke liye bhi hoga.\""}
    ],
    "9": [
        {"icon": "🍪", "title": "No biscuit order in 45 days — summer demand coming", "detail": "Last biscuit order was Jan 12. Average reorder cycle is 20 days — outlet is 25 days overdue. Summer tiffin season starts next month driving 3x demand.", "script": "\"45 din se biscuit order nahi hua — school tiffin season aa raha hai, aaj stock karo.\""},
        {"icon": "📦", "title": "Shelf likely empty on top biscuit SKUs", "detail": "Based on last order quantity and average sell rate, top 3 biscuit SKUs are likely at zero or near-zero stock right now.", "script": "\"Top biscuit SKU khatam ho gaye honge — customer maangega toh khaali haath jaayega.\""},
        {"icon": "☀️", "title": "Biscuit sales 3x in summer — restock window open", "detail": "Territory data shows biscuit demand triples May-June driven by school tiffin and outdoor snacking. Distributor has full stock available now.", "script": "\"May-June mein biscuit 3 guna bikta hai — abhi order karo, peak pe stock guarantee nahi hoga.\""}
    ],
    "10": [
        {"icon": "🆕", "title": "New ₹5 shampoo sachet launched — pitch today", "detail": "Brand X launched a ₹5 mini sachet variant this week. Entry price point drives impulse purchase — high velocity in pan shops and small kirana formats.", "script": "\"Naya ₹5 sachet aaya hai — chhota price, zyada customers kharidenge, aaj try karo.\""},
        {"icon": "🏃", "title": "First mover advantage — 3 outlets already stocking", "detail": "3 nearby outlets placed first orders this week. Early stockists get better shelf position and first consumer trial — latecomers get leftover demand.", "script": "\"3 paas ki dukaanon ne already le liya — aap pehle lo toh customer aapke paas pehle aayega.\""},
        {"icon": "💡", "title": "Low entry price — easy retailer trial, high margin", "detail": "₹5 sachet carries 18% retailer margin vs 12% on full bottle. Minimum trial order is just 50 units — low risk, high return per unit.", "script": "\"Full bottle se zyada margin hai is sachet mein — 50 unit se start karo, risk bilkul nahi.\""}
    ]
}

def generate_insight_html(store_id):
    html = f'<div class="insight-drawer" id="insight{store_id}">\n'
    for item in data[str(store_id)]:
        html += f'''        <div class="insight-row">
          <div class="insight-icon" style="background:var(--blue-pale);font-size:14px">{item["icon"]}</div>
          <div class="insight-text">
            <strong>{item["title"]}</strong>
            <div style="font-size:11px;color:var(--gray-500);margin-top:2px;">{item["detail"]}</div>
          </div>
        </div>
        <div class="insight-suggest" style="margin-bottom:8px;">{item["script"]}</div>
'''
    html += '      </div>'
    return html

with open('route.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace each insight-drawer
for i in range(1, 11):
    drawer_html = generate_insight_html(i)
    # Use regex to replace the existing insight-drawer block
    pattern = re.compile(f'<div class="insight-drawer" id="insight{i}">.*?</div>', re.DOTALL)
    content = pattern.sub(drawer_html, content)

with open('route.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")
