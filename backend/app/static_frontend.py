"""将前端 HTML 作为静态资源嵌入 FastAPI"""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

FRONTEND_HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PromptCanvas - AI 生图工作室</title>
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --primary:#4c6ef5;--primary-hover:#4263eb;--primary-light:#dbe4ff;
  --bg:#f8f9fa;--card:#fff;--text:#212529;--text2:#495057;--text3:#868e96;
  --border:#dee2e6;--radius:12px;--radius-sm:8px;--shadow:0 1px 3px rgba(0,0,0,.08);
}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);min-height:100vh;line-height:1.5}
.container{max-width:1200px;margin:0 auto;padding:0 20px}
.header{background:rgba(255,255,255,.85);backdrop-filter:blur(12px);border-bottom:1px solid var(--border);position:sticky;top:0;z-index:100}
.header-inner{display:flex;align-items:center;justify-content:space-between;padding:12px 20px;max-width:1200px;margin:0 auto}
.logo{display:flex;align-items:center;gap:10px;font-size:18px;font-weight:700;color:var(--text)}
.logo-icon{width:34px;height:34px;border-radius:10px;background:linear-gradient(135deg,var(--primary),#364fc7);display:flex;align-items:center;justify-content:center;color:#fff;font-size:18px}
.btn{padding:10px 20px;border-radius:var(--radius);font-size:14px;font-weight:600;cursor:pointer;border:none;transition:all .2s;display:inline-flex;align-items:center;gap:8px}
.btn:disabled{opacity:.5;cursor:not-allowed}
.btn-primary{background:var(--primary);color:#fff}.btn-primary:hover:not(:disabled){background:var(--primary-hover);box-shadow:0 4px 12px rgba(76,110,245,.3)}
.btn-secondary{background:var(--card);color:var(--text2);border:1px solid var(--border)}.btn-secondary:hover:not(:disabled){background:#f1f3f5}
.btn-ghost{background:transparent;color:var(--text3);padding:6px 12px}.btn-ghost:hover{background:#f1f3f5;color:var(--text)}
.card{background:var(--card);border-radius:var(--radius);border:1px solid var(--border);box-shadow:var(--shadow)}
.badge{display:inline-flex;align-items:center;gap:4px;padding:4px 10px;border-radius:20px;font-size:12px;font-weight:600}
.badge-primary{background:var(--primary-light);color:var(--primary)}
.badge-gray{background:#f1f3f5;color:var(--text3)}
.input{border:1px solid var(--border);border-radius:var(--radius);padding:12px 16px;font-size:14px;width:100%;resize:vertical;font-family:inherit;transition:border-color .2s}.input:focus{outline:none;border-color:var(--primary);box-shadow:0 0 0 3px rgba(76,110,245,.15)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}
.template-card{cursor:pointer;overflow:hidden;transition:all .3s}.template-card:hover{box-shadow:0 8px 25px rgba(0,0,0,.1);transform:translateY(-2px)}
.template-preview{aspect-ratio:1;background:linear-gradient(135deg,#e9ecef,#dee2e6);display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.template-preview img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.template-card:hover .template-preview img{transform:scale(1.05)}
.template-overlay{position:absolute;inset:0;background:linear-gradient(transparent 60%,rgba(0,0,0,.5));opacity:0;transition:opacity .3s;display:flex;align-items:flex-end;padding:12px}
.template-card:hover .template-overlay{opacity:1}
.template-info{padding:14px}.template-name{font-weight:600;margin-bottom:4px}.template-desc{font-size:13px;color:var(--text3);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.tags{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}
.category-tabs{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:24px 0}
.category-tab{padding:8px 16px;border-radius:20px;font-size:13px;font-weight:500;cursor:pointer;border:1px solid var(--border);background:var(--card);color:var(--text2);transition:all .2s}
.category-tab.active{background:var(--primary);color:#fff;border-color:var(--primary)}
.category-tab:hover:not(.active){background:#f1f3f5}
.section-title{text-align:center;font-size:28px;font-weight:700;margin:32px 0 8px}
.section-sub{text-align:center;color:var(--text3);margin-bottom:24px;max-width:500px;margin-left:auto;margin-right:auto}
/* Workspace */
.workspace{max-width:900px;margin:0 auto}
.compare-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.compare-col{padding:20px;min-height:150px}
.compare-col.original{background:#f8f9fa;border-radius:var(--radius)}
.compare-col.polished{background:var(--primary-light);border:2px solid var(--primary);border-radius:var(--radius);position:relative}
.polish-badge{position:absolute;top:-12px;left:16px;background:var(--primary);color:#fff;padding:4px 14px;border-radius:20px;font-size:12px;font-weight:600}
.changes-list{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.change-tag{background:#d3f9d8;color:#2b8a3e;padding:4px 12px;border-radius:20px;font-size:12px;border:1px solid #b2f2bb}
.image-area{aspect-ratio:1;background:#212529;border-radius:var(--radius);overflow:hidden;display:flex;align-items:center;justify-content:center;position:relative}
.image-area img{width:100%;height:100%;object-fit:contain}
.image-actions{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
.sidebar{display:grid;grid-template-columns:1fr 300px;gap:20px;margin-top:20px}
.iteration-thumb{display:flex;align-items:center;gap:10px;padding:8px;border-radius:var(--radius-sm);cursor:pointer;border:1px solid transparent;transition:all .2s}
.iteration-thumb.active{background:var(--primary-light);border-color:var(--primary)}
.iteration-thumb:hover:not(.active){background:#f8f9fa}
.iteration-thumb img{width:48px;height:48px;border-radius:6px;object-fit:cover;background:#e9ecef}
.insight-card{padding:12px;border-radius:var(--radius-sm);margin-bottom:8px;border:1px solid}
.insight-correction{border-color:#bac8ff;background:#f0f4ff}
.insight-addition{border-color:#b2f2bb;background:#ebfbee}
.insight-removal{border-color:#ffc9c9;background:#fff5f5}
.insight-intensify{border-color:#ffd8a8;background:#fff9db}
.suggestions{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.suggestion-tag{padding:6px 14px;border-radius:20px;font-size:12px;cursor:pointer;background:#f1f3f5;color:var(--text2);border:none;transition:all .2s}
.suggestion-tag:hover{background:#dee2e6}
.modify-row{display:flex;gap:12px;align-items:flex-end}
.modify-row textarea{flex:1;min-height:56px}
.confidence-bar{display:flex;align-items:center;gap:6px;margin-top:4px}
.confidence-bar .bar{width:48px;height:4px;border-radius:2px;background:#e9ecef;overflow:hidden}
.confidence-bar .bar-fill{height:100%;border-radius:2px;transition:width .3s}
.spinner{width:48px;height:48px;border:4px solid #e9ecef;border-top-color:var(--primary);border-radius:50%;animation:spin 1s linear infinite;margin:0 auto 16px}
@keyframes spin{to{transform:rotate(360deg)}}
.skeleton{background:linear-gradient(90deg,#e9ecef 25%,#f1f3f5 50%,#e9ecef 75%);background-size:200% 100%;animation:shimmer 1.5s infinite;border-radius:4px}
@keyframes shimmer{0%{background-position:200% 0}100%{background-position:-200% 0}}
.overlay{position:fixed;inset:0;background:rgba(0,0,0,.9);z-index:200;display:flex;align-items:center;justify-content:center;cursor:pointer}
.overlay img{max-width:95vw;max-height:95vh;object-fit:contain}
.hidden{display:none!important}
.fade-in{animation:fadeIn .4s ease-out}
@keyframes fadeIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
.status-msg{padding:8px 16px;border-radius:20px;font-size:13px;text-align:center}
.status-error{background:#fff5f5;color:#c92a2a;border:1px solid #ffc9c9}
.text-center{text-align:center}
.mt-2{margin-top:8px}.mt-3{margin-top:12px}.mt-4{margin-top:16px}.mt-6{margin-top:24px}.mb-2{margin-bottom:8px}.mb-4{margin-bottom:16px}.gap-3{gap:12px}
.flex-center{display:flex;align-items:center;justify-content:center}
.flex-between{display:flex;align-items:center;justify-content:space-between}
.complete-icon{font-size:64px;margin-bottom:16px}
</style>
</head>
<body>

<!-- Header -->
<div class="header">
  <div class="header-inner">
    <div class="logo"><div class="logo-icon">✨</div>PromptCanvas</div>
    <div style="font-size:13px;color:var(--text3)" id="header-status"></div>
  </div>
</div>

<div class="container" id="app"></div>

<!-- Fullscreen overlay -->
<div class="overlay hidden" id="overlay" onclick="this.classList.add('hidden')">
  <img id="overlay-img" src="" alt="">
</div>

<script>
// ===== State =====
const API = '';
const WS_BASE = `ws://${location.host}`;
let ws = null;
let sessionId = null;
let state = {
  stage: 'gallery',
  templates: [],
  activeCategory: 'all',
  selectedTemplate: null,
  rawPrompt: '',
  polishedPrompt: '',
  currentPrompt: '',
  polishChanges: [],
  currentImageUrl: null,
  iterationNumber: 0,
  iterationHistory: [],
  classifiedChanges: [],
  isLoading: false,
  error: null,
  statusMessage: '',
};

// ===== Render =====
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => document.querySelectorAll(sel);
const app = document.getElementById('app');

function render() {
  switch (state.stage) {
    case 'gallery': renderGallery(); break;
    case 'drafting': renderPromptEditor(); break;
    case 'polishing': renderWaiting('正在分析您的提示词，补充缺失维度...'); break;
    case 'reviewing': renderPolishReview(); break;
    case 'generating': renderWaiting('正在生成图片，请稍候...'); break;
    case 'result': renderResult(); break;
    case 'completed': renderComplete(); break;
  }
}

// ===== Gallery =====
function renderGallery() {
  document.getElementById('header-status').textContent = '';
  const cats = [
    {key:'all',label:'全部'},{key:'illustration',label:'插画'},
    {key:'photography',label:'摄影'},{key:'3d',label:'3D'},
    {key:'anime',label:'动漫'},
  ];
  let html = `
    <h2 class="section-title">选择创作模板</h2>
    <p class="section-sub">每个模板内置了不同的风格预设和生图参数</p>
    <div class="category-tabs">
      ${cats.map(c => `
        <button class="category-tab ${state.activeCategory===c.key?'active':''}" onclick="setCategory('${c.key}')">${c.label}</button>
      `).join('')}
    </div>`;

  const filtered = state.activeCategory === 'all'
    ? state.templates
    : state.templates.filter(t => t.category === state.activeCategory);

  if (state.isLoading) {
    html += `<div class="grid">${'<div class="card template-card"><div class="template-preview"><div class="skeleton" style="width:100%;height:100%"></div></div><div class="template-info"><div class="skeleton" style="height:20px;width:60%;margin-bottom:8px"></div><div class="skeleton" style="height:14px;width:100%"></div></div></div>'.repeat(6)}</div>`;
  } else if (filtered.length === 0) {
    html += `<div class="text-center" style="padding:60px 0;color:var(--text3)"><div style="font-size:48px;margin-bottom:12px">🎨</div><p>暂无模板</p></div>`;
  } else {
    html += `<div class="grid fade-in">${filtered.map(t => `
      <div class="card template-card" onclick="selectTemplate('${t.slug}')">
        <div class="template-preview">
          <img src="${t.preview_image_url || ''}" alt="${t.name}" onerror="this.style.display='none'">
          <div class="template-overlay"><span style="color:#fff;font-size:14px;font-weight:600">开始创作 →</span></div>
          <span style="position:absolute;top:8px;right:8px;background:rgba(0,0,0,.6);color:#fff;padding:2px 8px;border-radius:6px;font-size:11px">${t.aspect_ratio}</span>
        </div>
        <div class="template-info">
          <div class="template-name">${t.name}</div>
          <div class="template-desc">${t.description}</div>
          <div class="tags">
            <span class="badge badge-primary">${t.model_name}</span>
            <span class="badge badge-gray">${t.model_provider}</span>
          </div>
        </div>
      </div>
    `).join('')}</div>`;
  }
  app.innerHTML = html;
}

// ===== Prompt Editor =====
function renderPromptEditor() {
  document.getElementById('header-status').textContent = '已选: ' + (state.selectedTemplate?.name || '');
  app.innerHTML = `
    <div class="workspace fade-in">
      <div class="card" style="padding:20px;margin-bottom:16px">
        <div class="flex-between">
          <div>
            <span class="badge badge-primary">🎨 ${state.selectedTemplate?.name || ''}</span>
            <span class="badge badge-gray" style="margin-left:6px">${state.selectedTemplate?.aspect_ratio || ''}</span>
            <span class="badge badge-gray" style="margin-left:6px">${state.selectedTemplate?.model_name || ''}</span>
          </div>
        </div>
        <p style="font-size:13px;color:var(--text3);margin-top:8px">${state.selectedTemplate?.description || ''}</p>
      </div>
      <div class="card" style="padding:24px">
        <h3 style="margin-bottom:4px">描述你想要生成的图片</h3>
        <p style="font-size:13px;color:var(--text3);margin-bottom:16px">输入简单的描述即可，AI 会自动帮你润色补充细节</p>
        <textarea class="input" id="prompt-input" rows="6" placeholder="例如：一个魔法森林中的瀑布，阳光透过树叶洒在水面上..." style="font-size:15px">${state.rawPrompt}</textarea>
        <div class="flex-between" style="margin-top:16px">
          <span style="font-size:12px;color:var(--text3)">Ctrl+Enter 快速提交</span>
          <button class="btn btn-primary" id="polish-btn" onclick="submitPolish()">✨ AI 润色提示词</button>
        </div>
        ${state.error ? `<div class="status-msg status-error mt-3">${state.error}</div>` : ''}
      </div>
    </div>`;
  document.getElementById('prompt-input').focus();
}

// ===== Waiting =====
function renderWaiting(msg) {
  app.innerHTML = `
    <div class="workspace fade-in">
      <div class="card text-center" style="padding:60px 24px">
        <div class="spinner"></div>
        <h3 style="margin-bottom:8px">${msg}</h3>
        <p style="font-size:13px;color:var(--text3)">这可能需要 10-30 秒</p>
      </div>
    </div>`;
}

// ===== Polish Review =====
function renderPolishReview() {
  app.innerHTML = `
    <div class="workspace fade-in">
      <h2 class="section-title">确认润色结果</h2>
      <p class="section-sub">AI 已为您补充了缺失的细节描述</p>
      <div class="compare-grid">
        <div class="compare-col original">
          <h4 style="font-size:12px;color:var(--text3);text-transform:uppercase;margin-bottom:12px">您的原始提示词</h4>
          <div style="font-size:14px;line-height:1.7;white-space:pre-wrap">${state.rawPrompt}</div>
        </div>
        <div class="compare-col polished">
          <div class="polish-badge">✨ AI 润色版本</div>
          <h4 style="font-size:12px;color:var(--primary);text-transform:uppercase;margin-bottom:12px;margin-top:8px">润色后提示词</h4>
          <textarea class="input" id="polished-textarea" rows="8" style="font-size:14px;line-height:1.7;min-height:120px">${state.polishedPrompt}</textarea>
        </div>
      </div>
      ${state.polishChanges.length > 0 ? `
        <div class="card" style="padding:16px;margin-top:16px">
          <h4 style="font-size:13px;margin-bottom:8px;color:var(--text2)">补充的维度</h4>
          <div class="changes-list">${state.polishChanges.map(c => `<span class="change-tag">${c}</span>`).join('')}</div>
        </div>` : ''}
      <div class="flex-center gap-3 mt-4" style="flex-wrap:wrap">
        <button class="btn btn-secondary" onclick="useOriginal()">使用原文</button>
        <button class="btn btn-secondary" onclick="regeneratePolish()">🔄 换种风格重新润色</button>
        <button class="btn btn-primary" onclick="confirmAndGenerate()">✅ 确认并生成图片 →</button>
      </div>
    </div>`;
}

// ===== Result =====
function renderResult() {
  const hist = state.iterationHistory;
  document.getElementById('header-status').textContent = `迭代 ${state.iterationNumber}`;

  let html = `<div class="workspace fade-in">`;
  // Template info bar
  html += `<div class="card" style="padding:12px 16px;margin-bottom:16px">
    <div class="flex-between">
      <div style="display:flex;align-items:center;gap:12px">
        <span class="badge badge-primary">🎨 ${state.selectedTemplate?.name || ''}</span>
        <span style="font-size:13px;color:var(--text3)">${state.selectedTemplate?.aspect_ratio || ''}</span>
      </div>
      ${state.iterationNumber > 0 ? `<span class="badge badge-primary">迭代 ${state.iterationNumber}</span>` : ''}
    </div>
  </div>`;

  // Image + sidebar
  html += `<div class="sidebar">`;
  // Main image
  html += `<div>
    <div class="image-area">
      ${state.currentImageUrl ? `<img src="${state.currentImageUrl}" alt="生成结果" onclick="openFullscreen('${state.currentImageUrl}')">` : '<div style="color:#868e96;text-align:center"><div class="spinner"></div>等待图片...</div>'}
    </div>
    <div class="image-actions">
      <button class="btn btn-secondary" onclick="regenerateImage()" style="font-size:13px">🔄 重新生成</button>
      <button class="btn btn-primary" onclick="acceptResult()" style="font-size:13px">✅ 接受保存</button>
      ${state.currentImageUrl ? `<a class="btn btn-ghost" href="${state.currentImageUrl}" target="_blank" download style="font-size:13px">📥 下载</a>` : ''}
    </div>
  </div>`;

  // Sidebar
  html += `<div>`;
  if (hist.length > 0) {
    html += `<div class="card" style="padding:16px;margin-bottom:12px">
      <h4 style="font-size:13px;margin-bottom:10px;color:var(--text2)">📜 迭代历史 (${hist.length})</h4>
      ${hist.map((h,i) => `
        <div class="iteration-thumb ${i===hist.length-1?'active':''}" onclick="switchIteration(${i})">
          <img src="${h.imageUrl}" alt="Iter ${h.iterationNumber}" onerror="this.src=''">
          <div>
            <div style="font-size:12px;font-weight:600">#${h.iterationNumber} ${i===0?'<span style="font-size:10px;color:var(--primary)">初版</span>':''}</div>
            <div style="font-size:11px;color:var(--text3);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:180px">${h.prompt.slice(0,30)}...</div>
          </div>
        </div>
      `).join('')}
    </div>`;
  }
  if (state.classifiedChanges.length > 0) {
    html += renderInsightCard();
  }
  html += `</div></div>`; // close sidebar

  // Modification input
  html += `<div class="card" style="padding:20px;margin-top:20px">
    <h4 style="margin-bottom:4px">💡 需要修改什么？</h4>
    <div class="suggestions">
      ${['把背景换成星空','增加暖色调光照','把主体移到画面左侧','添加飘落的花瓣','改为水彩画风格'].map(s => `
        <button class="suggestion-tag" onclick="addSuggestion('${s}')">${s}</button>
      `).join('')}
    </div>
    <div class="modify-row">
      <textarea class="input" id="modify-input" rows="2" placeholder="例如：把龙改成蓝色，加一个骑士..."></textarea>
      <button class="btn btn-primary" id="modify-btn" onclick="submitModification()">发送</button>
    </div>
    <div style="font-size:11px;color:var(--text3);margin-top:6px">Enter 发送 · Shift+Enter 换行</div>
  </div>`;

  if (state.error) html += `<div class="status-msg status-error mt-3 text-center">${state.error}</div>`;
  html += `</div>`;
  app.innerHTML = html;

  // Bind modify input enter key
  const modifyInput = document.getElementById('modify-input');
  if (modifyInput) {
    modifyInput.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); submitModification(); }
    });
  }
}

function renderInsightCard() {
  const configs = {
    correction: {icon:'✏️',label:'修正',cls:'insight-correction'},
    addition: {icon:'➕',label:'新增',cls:'insight-addition'},
    removal: {icon:'🗑️',label:'删除',cls:'insight-removal'},
    intensify: {icon:'⚡',label:'加强',cls:'insight-intensify'},
    diminish: {icon:'🔽',label:'减弱',cls:'insight-correction'},
    style_shift: {icon:'🎨',label:'风格',cls:'insight-addition'},
    composition: {icon:'📐',label:'构图',cls:'insight-correction'},
  };
  return `<div class="card" style="padding:16px">
    <h4 style="font-size:13px;margin-bottom:10px;color:var(--text2)">🧠 系统识别</h4>
    ${state.classifiedChanges.map(c => {
      const cfg = configs[c.type] || configs.addition;
      const pct = Math.round(c.confidence*100);
      const barColor = pct>=90?'#2b8a3e':pct>=70?'#f08c00':'#c92a2a';
      return `<div class="insight-card ${cfg.cls}">
        <div style="display:flex;align-items:center;gap:4px;margin-bottom:4px"><span style="font-size:12px">${cfg.icon}</span><span style="font-size:12px;font-weight:600">${cfg.label}</span></div>
        <div style="font-size:12px;color:var(--text2)">${c.target_element} → ${c.new_value}</div>
        <div class="confidence-bar"><div class="bar"><div class="bar-fill" style="width:${pct}%;background:${barColor}"></div></div><span style="font-size:10px;color:var(--text3)">${pct}%</span></div>
      </div>`;
    }).join('')}
  </div>`;
}

// ===== Complete =====
function renderComplete() {
  document.getElementById('header-status').textContent = '已完成';
  app.innerHTML = `
    <div class="workspace fade-in text-center" style="max-width:500px;margin:0 auto">
      <div class="card" style="padding:40px 24px">
        <div class="complete-icon">🎉</div>
        <h2>创作完成！</h2>
        <p style="color:var(--text3);margin:8px 0 24px">共经过 ${state.iterationNumber} 次迭代</p>
        ${state.currentImageUrl ? `<div class="image-area" style="margin-bottom:24px;max-height:400px"><img src="${state.currentImageUrl}" alt="最终结果"></div>` : ''}
        <div class="flex-center gap-3" style="flex-wrap:wrap">
          ${state.currentImageUrl ? `<a class="btn btn-primary" href="${state.currentImageUrl}" target="_blank" download>📥 下载图片</a>` : ''}
          <button class="btn btn-secondary" onclick="resetAll()">➕ 开始新创作</button>
        </div>
        <div class="card" style="padding:16px;margin-top:24px;background:#f8f9fa">
          <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;text-align:center">
            <div><div style="font-size:24px;font-weight:700;color:var(--primary)">${state.iterationNumber}</div><div style="font-size:11px;color:var(--text3)">总迭代次数</div></div>
            <div><div style="font-size:24px;font-weight:700;color:var(--primary)">${state.iterationHistory.length}</div><div style="font-size:11px;color:var(--text3)">生成图片数</div></div>
            <div><div style="font-size:24px;font-weight:700;color:var(--primary)">${state.selectedTemplate?.name||'-'}</div><div style="font-size:11px;color:var(--text3)">使用模板</div></div>
          </div>
        </div>
      </div>
    </div>`;
}

// ===== Actions =====
async function fetchTemplates() {
  state.isLoading = true;
  render();
  try {
    const res = await fetch(`${API}/api/templates`);
    const data = await res.json();
    state.templates = data.templates;
  } catch(e) { console.error(e); }
  state.isLoading = false;
  render();
}

function setCategory(cat) { state.activeCategory = cat; render(); }

async function selectTemplate(slug) {
  state.isLoading = true;
  render();
  try {
    const res = await fetch(`${API}/api/templates/${slug}`);
    const tpl = await res.json();
    state.selectedTemplate = tpl;
    // Create session
    const sRes = await fetch(`${API}/api/sessions`, {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({template_id: tpl.id}),
    });
    const sess = await sRes.json();
    sessionId = sess.id;
    state.stage = 'drafting';
    state.error = null;
    // Connect WebSocket
    connectWS();
  } catch(e) {
    state.error = '加载模板失败: ' + e.message;
  }
  state.isLoading = false;
  render();
}

function connectWS() {
  if (ws) { ws.close(); ws = null; }
  if (!sessionId) return;
  ws = new WebSocket(`${WS_BASE}/ws/session/${sessionId}`);
  ws.onopen = () => console.log('[WS] Connected');
  ws.onmessage = (e) => {
    const msg = JSON.parse(e.data);
    handleWSMessage(msg);
  };
  ws.onclose = () => console.log('[WS] Disconnected');
  ws.onerror = (e) => console.error('[WS] Error', e);
}

function sendWS(type, payload={}) {
  if (ws && ws.readyState === WebSocket.OPEN) {
    ws.send(JSON.stringify({type, payload}));
  } else {
    console.warn('[WS] Not connected');
  }
}

function handleWSMessage(msg) {
  switch(msg.type) {
    case 'connected':
      break;
    case 'status':
      state.statusMessage = msg.message || '';
      if (msg.stage === 'polishing') state.stage = 'polishing';
      if (msg.stage === 'generating') state.stage = 'generating';
      break;
    case 'polish_result':
      state.polishedPrompt = msg.polished_prompt;
      state.rawPrompt = msg.original_prompt;
      state.polishChanges = msg.changes_summary || [];
      state.stage = 'reviewing';
      break;
    case 'integration_result':
      state.currentPrompt = msg.integrated_prompt;
      state.classifiedChanges = msg.changes || [];
      break;
    case 'generation_complete':
      state.currentImageUrl = msg.image_url;
      state.iterationNumber = msg.iteration_number;
      state.iterationHistory.push({
        iterationNumber: msg.iteration_number,
        imageUrl: msg.image_url,
        prompt: state.currentPrompt,
      });
      state.stage = 'result';
      state.isLoading = false;
      break;
    case 'error':
      state.error = msg.message || '未知错误';
      state.isLoading = false;
      break;
  }
  render();
}

function submitPolish() {
  const input = document.getElementById('prompt-input');
  const text = input?.value?.trim();
  if (!text) return;
  state.rawPrompt = text;
  state.isLoading = true;
  state.error = null;
  state.stage = 'polishing';
  render();
  sendWS('polish_prompt', {raw_prompt: text});
}

function useOriginal() {
  state.currentPrompt = state.rawPrompt;
  sendWS('confirm_polish', {polished_prompt: state.rawPrompt, accepted: true});
}

function regeneratePolish() {
  state.isLoading = true;
  state.stage = 'polishing';
  render();
  sendWS('polish_prompt', {raw_prompt: state.rawPrompt});
}

function confirmAndGenerate() {
  const textarea = document.getElementById('polished-textarea');
  const polished = textarea?.value?.trim() || state.polishedPrompt;
  state.currentPrompt = polished;
  state.polishedPrompt = polished;
  state.stage = 'generating';
  state.isLoading = true;
  state.error = null;
  render();
  sendWS('confirm_polish', {polished_prompt: polished, accepted: true});
  sendWS('generate_image', {});
}

function regenerateImage() {
  state.stage = 'generating';
  state.isLoading = true;
  state.error = null;
  render();
  sendWS('generate_image', {});
}

function submitModification() {
  const input = document.getElementById('modify-input');
  const text = input?.value?.trim();
  if (!text) return;
  state.isLoading = true;
  state.error = null;
  state.stage = 'generating';
  render();
  sendWS('modify', {modification_request: text});
  input.value = '';
}

function addSuggestion(text) {
  const input = document.getElementById('modify-input');
  if (input) {
    input.value = input.value ? `${input.value}，${text}` : text;
    input.focus();
  }
}

function acceptResult() {
  sendWS('accept_result', {iteration_number: state.iterationNumber});
  state.stage = 'completed';
  render();
}

function openFullscreen(url) {
  document.getElementById('overlay-img').src = url;
  document.getElementById('overlay').classList.remove('hidden');
}

function switchIteration(idx) {
  const hist = state.iterationHistory[idx];
  if (hist) {
    state.currentImageUrl = hist.imageUrl;
    state.currentPrompt = hist.prompt;
    state.iterationNumber = hist.iterationNumber;
    render();
  }
}

function resetAll() {
  if (ws) { ws.close(); ws = null; }
  sessionId = null;
  state = {
    stage: 'gallery', templates: state.templates, activeCategory: state.activeCategory,
    selectedTemplate: null, rawPrompt: '', polishedPrompt: '', currentPrompt: '',
    polishChanges: [], currentImageUrl: null, iterationNumber: 0,
    iterationHistory: [], classifiedChanges: [], isLoading: false, error: null, statusMessage: '',
  };
  render();
}

// ===== Init =====
fetchTemplates();
</script>
</body>
</html>"""


@router.get("/", response_class=HTMLResponse)
async def index():
    """返回前端 SPA 页面"""
    return HTMLResponse(content=FRONTEND_HTML)
