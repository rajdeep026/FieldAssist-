import re

with open('retailer.html', 'r', encoding='utf-8') as f:
    content = f.read()

css_to_add = """
/* ═══════ OPTIMIZATION POPUP ═══════ */
.opt-overlay{position:fixed;inset:0;background:rgba(0,0,0,0.55);z-index:80;display:none;align-items:flex-end;justify-content:center;max-width:390px;left:50%;transform:translateX(-50%)}
.opt-overlay.open{display:flex}
.opt-sheet{background:var(--white);border-radius:20px 20px 0 0;width:100%;max-height:92vh;display:flex;flex-direction:column;animation:slideUp 0.3s cubic-bezier(.22,1,.36,1)}
.opt-scroll{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding-bottom:0}
.opt-scroll::-webkit-scrollbar{display:none}

/* Opt Header */
.opt-hdr{background:linear-gradient(135deg,#F0F5FF 0%,#E0E7FF 50%,#F0F5FF 100%);padding:24px 20px 20px;text-align:center;position:relative;overflow:hidden;border-radius:20px 20px 0 0}
.opt-hdr::before{content:'';position:absolute;width:120px;height:120px;border-radius:50%;background:rgba(59,130,246,0.08);top:-40px;right:-20px}
.opt-hdr::after{content:'';position:absolute;width:80px;height:80px;border-radius:50%;background:rgba(59,130,246,0.06);bottom:-20px;left:-10px}
.oh-row{display:flex;align-items:center;gap:12px;justify-content:center;position:relative;z-index:2}
.oh-icon{width:48px;height:48px;border-radius:50%;background:#3B82F6;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(59,130,246,0.35);font-size:22px;animation:popIn 0.4s cubic-bezier(.22,1,.36,1) 0.1s both}
.oh-text{text-align:left}
.oh-title{font-size:17px;font-weight:600;color:var(--gray-800)}
.oh-sub{font-size:12px;color:var(--gray-600);margin-top:3px;line-height:1.3}
.oh-close{position:absolute;top:12px;right:12px;width:28px;height:28px;border-radius:50%;background:rgba(0,0,0,0.06);border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:14px;color:var(--gray-600);z-index:3}

/* Store Info Row */
.si-row{display:flex;align-items:center;gap:10px;padding:14px 16px;border-bottom:1px solid var(--gray-100)}
.si-avatar{width:40px;height:40px;border-radius:10px;background:var(--blue-pale);display:flex;align-items:center;justify-content:center;font-size:20px;flex-shrink:0}
.si-info{flex:1}
.si-name{font-size:13px;font-weight:600;color:var(--gray-800)}
.si-meta{font-size:10px;color:var(--gray-400);margin-top:2px;display:flex;align-items:center;gap:4px}
.si-badge{font-size:9px;font-weight:600;padding:2px 6px;border-radius:20px;background:var(--green-bg);color:var(--green)}
.si-type{font-size:9px;padding:2px 6px;border-radius:20px;background:var(--gray-100);color:var(--gray-600)}
.si-addr{font-size:10px;color:var(--gray-400);text-align:right;max-width:110px;line-height:1.3}

/* Optimization Section */
.opt-section{padding:14px 16px}
.opt-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px}
.opt-title{font-size:13px;font-weight:600;color:var(--gray-800)}
.opt-help{font-size:10px;color:var(--gray-400);line-height:1.3;max-width:200px}
.opt-ring-wrap{display:flex;align-items:center;gap:6px}
.opt-ring{position:relative;width:42px;height:42px}
.opt-ring svg{width:42px;height:42px;transform:rotate(-90deg)}
.opt-ring-bg{fill:none;stroke:var(--gray-100);stroke-width:4}
.opt-ring-fill{fill:none;stroke:#22C55E;stroke-width:4;stroke-linecap:round;transition:stroke-dashoffset 1s ease}
.opt-pct{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:600;color:var(--green)}
.opt-label{font-size:10px;font-weight:500;color:var(--green)}

/* Photo Upload */
.photo-section{padding:0 16px 12px}
.photo-upload-row{display:flex;align-items:center;justify-content:space-between;padding:10px 12px;background:var(--gray-50);border-radius:10px;border:1px solid var(--gray-100)}
.pu-left{display:flex;align-items:center;gap:10px}
.pu-icon{width:32px;height:32px;border-radius:8px;background:var(--blue-pale);display:flex;align-items:center;justify-content:center;font-size:15px}
.pu-text .pu-title{font-size:12px;font-weight:600;color:var(--gray-800)}
.pu-text .pu-sub{font-size:10px;color:var(--gray-400);margin-top:1px}
.pu-btn{padding:6px 14px;background:var(--white);border:1.5px solid var(--blue);border-radius:8px;font-size:11px;font-weight:600;color:var(--blue);cursor:pointer;font-family:var(--font);display:flex;align-items:center;gap:4px}

/* Photo Placeholder */
.photo-placeholder{margin:8px 16px 0;padding:16px;border:2px dashed var(--gray-200);border-radius:12px;text-align:center}
.pp-icon{width:36px;height:36px;border-radius:50%;background:var(--gray-50);display:flex;align-items:center;justify-content:center;margin:0 auto 6px}
.pp-icon svg{width:18px;height:18px;stroke:var(--gray-400);fill:none;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.pp-text{font-size:11px;font-weight:500;color:var(--gray-600)}
.pp-hint{font-size:9px;color:var(--gray-400);margin-top:2px}

/* Optimization Tips */
.opt-tips{padding:10px 16px}
.opt-tip{display:flex;align-items:flex-start;gap:10px;padding:8px 0;border-bottom:1px solid var(--gray-100)}
.opt-tip:last-child{border-bottom:none}
.ot-icon{width:28px;height:28px;border-radius:7px;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:13px}
.ot-blue{background:var(--blue-pale)}
.ot-orange{background:var(--orange-bg)}
.ot-green{background:var(--green-bg)}
.ot-text{font-size:11.5px;color:var(--gray-600);line-height:1.4;padding-top:3px}

/* Info Banner */
.opt-banner{margin:4px 16px 6px;padding:8px 12px;background:var(--blue-pale);border-radius:8px;display:flex;align-items:center;gap:8px;font-size:11px;color:var(--blue);font-weight:500}
.opt-banner svg{width:14px;height:14px;stroke:var(--blue);fill:none;stroke-width:2;flex-shrink:0}

/* Footer Buttons */
.success-footer{padding:12px 16px 28px;display:flex;gap:10px;border-top:1px solid var(--gray-100);flex-shrink:0}
.sf-later{flex:1;padding:13px;background:var(--white);border:1.5px solid var(--gray-200);border-radius:var(--r-md);font-size:13px;font-weight:600;color:var(--gray-600);cursor:pointer;font-family:var(--font);text-align:center}
.sf-start{flex:1.3;padding:13px 14px 10px;background:linear-gradient(135deg,#1557C0,#1E6FE6);color:white;border:none;border-radius:var(--r-md);cursor:pointer;font-family:var(--font);text-align:center;box-shadow:0 4px 14px rgba(21,87,192,0.3)}
.sf-start-main{font-size:13px;font-weight:600}
.sf-start-sub{font-size:9px;opacity:0.7;margin-top:2px}
.sf-start.disabled{background:linear-gradient(135deg,#94A3B8,#CBD5E1);box-shadow:none;pointer-events:none;opacity:0.7}

.retake-btn{display:none;margin:6px 16px 0;padding:8px 14px;background:var(--white);border:1.5px solid var(--blue);border-radius:8px;font-size:11px;font-weight:600;color:var(--blue);cursor:pointer;font-family:var(--font);text-align:center;width:calc(100% - 32px)}

/* 100% Complete State */
.opt-complete{display:none;padding:20px 16px;text-align:center}
.opt-complete-ring{width:64px;height:64px;position:relative;margin:0 auto 10px}
.opt-complete-ring svg{width:64px;height:64px;transform:rotate(-90deg)}
.opt-complete-ring .opt-ring-bg{stroke-width:5}
.opt-complete-ring .opt-ring-fill{stroke-width:5;stroke:#22C55E}
.opt-complete-pct{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:700;color:var(--green)}
.opt-complete-title{font-size:15px;font-weight:600;color:var(--gray-800);margin-bottom:4px}
.opt-complete-sub{font-size:11px;color:var(--gray-400)}

@keyframes confettiFall{0%{transform:translateY(-10px) rotate(0deg);opacity:1}100%{transform:translateY(80px) rotate(360deg);opacity:0}}
.confetti{position:absolute;width:6px;height:6px;border-radius:1px;animation:confettiFall 1.5s ease forwards}
"""

html_to_add = """
  <!-- ═══════ OPTIMIZATION POPUP ═══════ -->
  <div class="opt-overlay" id="optOverlay">
    <div class="opt-sheet">
      <div class="opt-scroll">

        <!-- Header -->
        <div class="opt-hdr" id="optHeader">
          <button class="oh-close" onclick="closeOptPopup()">✕</button>
          <div class="oh-row">
            <div class="oh-icon">📸</div>
            <div class="oh-text">
              <div class="oh-title">Store Optimization</div>
              <div class="oh-sub">Upload a store front photo to get tailored recommendations and unlock potential.</div>
            </div>
          </div>
        </div>

        <!-- Store Info -->
        <div class="si-row">
          <div class="si-avatar">🏪</div>
          <div class="si-info">
            <div class="si-name">Mahadev General Store</div>
            <div class="si-meta">
              <span class="si-badge">A</span>
              <span class="si-type">🏬 High Kirana</span>
            </div>
          </div>
          <div class="si-addr">Shop 4, Kothrud<br>Main Road, Pune</div>
        </div>

        <!-- Store Optimization -->
        <div class="opt-section">
          <div class="opt-header">
            <div>
              <div class="opt-title">Store Optimization ⓘ</div>
              <div class="opt-help">Help retailer place right products at the right place</div>
            </div>
            <div class="opt-ring-wrap">
              <div class="opt-ring">
                <svg viewBox="0 0 42 42">
                  <circle class="opt-ring-bg" cx="21" cy="21" r="17"/>
                  <circle class="opt-ring-fill" id="optRingFillRet" cx="21" cy="21" r="17" stroke-dasharray="106.8" stroke-dashoffset="42.72"/>
                </svg>
                <div class="opt-pct" id="optPctRet">60%</div>
              </div>
              <div class="opt-label">Optimized</div>
            </div>
          </div>
        </div>

        <!-- Photo Upload -->
        <div class="photo-section">
          <div class="photo-upload-row">
            <div class="pu-left">
              <div class="pu-icon">📸</div>
              <div class="pu-text">
                <div class="pu-title">Store Front Photo</div>
                <div class="pu-sub">Capture store front for records</div>
              </div>
            </div>
            <button class="pu-btn" onclick="triggerPhotoUploadRet()">
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
              Upload Photo
            </button>
          </div>
        </div>

        <!-- Photo Placeholder -->
        <div class="photo-placeholder" id="photoPlaceholderRet">
          <div class="pp-icon"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg></div>
          <div class="pp-text">No photo uploaded yet</div>
          <div class="pp-hint">Please upload store front photo to continue<br>Accepted formats: JPG, PNG · Max size: 5MB</div>
        </div>

        <!-- Optimization Tips (hidden initially) -->
        <div class="opt-tips" id="optTipsRet" style="display:none">
          <div class="opt-tip">
            <div class="ot-icon ot-orange">🍫</div>
            <div class="ot-text">Move Maggie & biscuits to <strong>eye level shelf</strong> — increases impulse picks by 40%</div>
          </div>
          <div class="opt-tip">
            <div class="ot-icon ot-blue">🧊</div>
            <div class="ot-text">Place chiller <strong>near entrance</strong> for summer impulse — cold drinks sell 2× faster at entry</div>
          </div>
          <div class="opt-tip">
            <div class="ot-icon ot-green">📷</div>
            <div class="ot-text">Upload fresh shelf photo — <strong>last one 17 days old</strong>, helps track planogram compliance</div>
          </div>
        </div>

        <!-- Info Banner (hidden initially) -->
        <div class="opt-banner" id="optBannerRet" style="display:none">
          <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
          Optimize the store to unlock full credit and grow more!
        </div>

        <!-- Retake Photo Button (hidden initially) -->
        <button class="retake-btn" id="retakeBtnRet" onclick="retakePhotoRet()">📸 Retake Store Photo</button>

        <!-- 100% Optimized State (hidden initially) -->
        <div class="opt-complete" id="optCompleteRet">
          <div class="opt-complete-ring">
            <svg viewBox="0 0 64 64">
              <circle class="opt-ring-bg" cx="32" cy="32" r="26"/>
              <circle class="opt-ring-fill" cx="32" cy="32" r="26" stroke-dasharray="163.4" stroke-dashoffset="0"/>
            </svg>
            <div class="opt-complete-pct">100%</div>
          </div>
          <div class="opt-complete-title">🎉 Your store is 100% optimized!</div>
          <div class="opt-complete-sub">Great work! All recommendations have been applied.</div>
        </div>

      </div>

      <!-- Footer Buttons -->
      <div class="success-footer" id="successFooterRet">
        <button class="sf-later" onclick="closeOptPopup()">Maybe Later</button>
        <button class="sf-start disabled" id="startOptBtnRet" onclick="startOptimizationRet()">
          <div class="sf-start-main">Start Optimization</div>
          <div class="sf-start-sub" id="startOptSubRet">Upload photo to continue</div>
        </button>
      </div>
    </div>
  </div>
"""

js_to_add = """
// ── OPTIMIZATION LOGIC ──
let optStepRet = 0; 
let photoUploadedRet = false;

function openOptPopup() {
  // reset state
  optStepRet = 0;
  photoUploadedRet = false;
  document.getElementById('optTipsRet').style.display = 'none';
  document.getElementById('optBannerRet').style.display = 'none';
  document.getElementById('retakeBtnRet').style.display = 'none';
  document.getElementById('optCompleteRet').style.display = 'none';
  document.getElementById('startOptBtnRet').classList.add('disabled');
  document.getElementById('startOptSubRet').textContent = 'Upload photo to continue';
  document.getElementById('successFooterRet').style.display = 'flex';
  const ph = document.getElementById('photoPlaceholderRet');
  ph.style.display = 'block';
  ph.innerHTML = '<div class="pp-icon"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg></div><div class="pp-text">No photo uploaded yet</div><div class="pp-hint">Please upload store front photo to continue<br>Accepted formats: JPG, PNG · Max size: 5MB</div>';
  document.querySelector('.photo-section').style.display = 'block';
  document.querySelector('.opt-section').style.display = 'block';
  document.getElementById('optRingFillRet').setAttribute('stroke-dashoffset', '42.72');
  document.getElementById('optPctRet').textContent = '60%';
  
  document.getElementById('optOverlay').classList.add('open');
}

function closeOptPopup() {
  document.getElementById('optOverlay').classList.remove('open');
}

function showToastRet(msg) {
  const t = document.createElement('div');
  t.textContent = msg;
  Object.assign(t.style, {position:'fixed',top:'100px',left:'50%',transform:'translateX(-50%)',background:'#1E293B',color:'white',padding:'8px 16px',borderRadius:'20px',fontSize:'12px',fontWeight:'500',zIndex:'200',whiteSpace:'nowrap',fontFamily:'var(--font)'});
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 2000);
}

function triggerPhotoUploadRet() {
  const inp = document.createElement('input');
  inp.type = 'file'; inp.accept = 'image/*'; inp.capture = 'environment';
  inp.onchange = (e) => {
    const f = e.target.files[0];
    if (f) {
      const ph = document.getElementById('photoPlaceholderRet');
      const reader = new FileReader();
      reader.onload = (ev) => {
        ph.innerHTML = '<img src="' + ev.target.result + '" style="width:100%;border-radius:10px;max-height:180px;object-fit:cover">';
      };
      reader.readAsDataURL(f);
      photoUploadedRet = true;
      const btn = document.getElementById('startOptBtnRet');
      btn.classList.remove('disabled');
      document.getElementById('startOptSubRet').textContent = 'Analyze & optimize';
      showToastRet('Photo uploaded ✓');
    }
  };
  inp.click();
}

function startOptimizationRet() {
  if (!photoUploadedRet) return;
  if (optStepRet === 0 || optStepRet === 1) {
    optStepRet = 2;
    document.getElementById('optTipsRet').style.display = 'block';
    document.getElementById('optBannerRet').style.display = 'flex';
    document.getElementById('retakeBtnRet').style.display = 'block';
    document.getElementById('startOptBtnRet').classList.add('disabled');
    document.getElementById('startOptSubRet').textContent = 'Retake photo to reach 100%';
    document.querySelector('.opt-scroll').scrollTo({top:9999,behavior:'smooth'});
  }
}

function retakePhotoRet() {
  const inp = document.createElement('input');
  inp.type = 'file'; inp.accept = 'image/*'; inp.capture = 'environment';
  inp.onchange = (e) => {
    const f = e.target.files[0];
    if (f) {
      const ph = document.getElementById('photoPlaceholderRet');
      const reader = new FileReader();
      reader.onload = (ev) => {
        ph.innerHTML = '<img src="' + ev.target.result + '" style="width:100%;border-radius:10px;max-height:180px;object-fit:cover">';
      };
      reader.readAsDataURL(f);
      showToastRet('Photo retaken ✓');

      optStepRet = 3;
      setTimeout(() => {
        document.getElementById('optTipsRet').style.display = 'none';
        document.getElementById('optBannerRet').style.display = 'none';
        document.getElementById('retakeBtnRet').style.display = 'none';
        document.querySelector('.opt-section').style.display = 'none';
        document.querySelector('.photo-section').style.display = 'none';
        document.getElementById('photoPlaceholderRet').style.display = 'none';
        document.getElementById('optCompleteRet').style.display = 'block';
        document.getElementById('successFooterRet').style.display = 'none';
        spawnConfettiRet();
        
        // Let's also update the underlying retailer page target to 100%!
        const underlyingPct = document.querySelector('.opt-val');
        if(underlyingPct) underlyingPct.textContent = '100%';
        const underlyingRing = document.querySelector('.opt-mini svg circle:nth-child(2)');
        if(underlyingRing) underlyingRing.setAttribute('stroke-dashoffset', '0');

        setTimeout(() => {
          closeOptPopup();
        }, 3000);
      }, 600);
    }
  };
  inp.click();
}

function spawnConfettiRet() {
  const header = document.getElementById('optHeader');
  const colors = ['#22C55E','#3B82F6','#F59E0B','#EC4899','#8B5CF6','#14B8A6'];
  for (let i = 0; i < 24; i++) {
    const c = document.createElement('div');
    c.className = 'confetti';
    c.style.left = (Math.random() * 100) + '%';
    c.style.top = (Math.random() * 30) + 'px';
    c.style.background = colors[Math.floor(Math.random() * colors.length)];
    c.style.animationDelay = (Math.random() * 0.6) + 's';
    c.style.width = (4 + Math.random() * 4) + 'px';
    c.style.height = (4 + Math.random() * 4) + 'px';
    header.appendChild(c);
  }
  setTimeout(() => header.querySelectorAll('.confetti').forEach(el => el.remove()), 2500);
}
"""

if "/* ═══════ OPTIMIZATION POPUP ═══════ */" not in content:
    # 1. Insert CSS
    content = content.replace('</style>', css_to_add + '\n</style>')

    # 2. Insert HTML (before the first popup)
    content = content.replace('<!-- ── INSIGHT POPUP ── -->', html_to_add + '\n  <!-- ── INSIGHT POPUP ── -->')

    # 3. Add onclick to upload button
    content = content.replace('<button class="upload-btn">', '<button class="upload-btn" onclick="openOptPopup()">')

    # 4. Insert JS
    content = content.replace('</script>', js_to_add + '\n</script>')

    with open('retailer.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Done updating retailer photo opt flow.')
else:
    print('Already updated!')
