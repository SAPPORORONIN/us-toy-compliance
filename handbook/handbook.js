(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var KEY = 'uskb-review-v1', UIKEY = 'uskb-ui-v1';
  var S = load(KEY);
  var UI = load(UIKEY);
  function load(k) { try { return JSON.parse(localStorage.getItem(k) || '{}') || {}; } catch (e) { return {}; } }
  function store(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } }
  function save() { store(KEY, S); renderRecord(); stepUpdate(); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function txt(e) { return e.textContent.replace(/\s+/g, ' ').trim(); }

  // ---------- 标出 💡 / ❓ 所在的段落、列表项、表格行
  var BLK = 'tr,li,p,blockquote,h1,h2,h3,h4,pre';
  $$('.st-idea').forEach(function (e) { var b = e.closest(BLK); if (b) b.classList.add('has-idea'); });
  $$('.st-q').forEach(function (e) { var b = e.closest(BLK); if (b) b.classList.add('has-q'); });
  [['hl-idea', '#hl-idea'], ['hl-q', '#hl-q']].forEach(function (p) {
    var cb = $(p[1]);
    cb.checked = !!UI[p[0]];
    document.body.classList.toggle(p[0], cb.checked);
    cb.addEventListener('change', function () {
      UI[p[0]] = cb.checked; store(UIKEY, UI);
      document.body.classList.toggle(p[0], cb.checked);
    });
  });

  // ---------- 章节切换
  function route() {
    var h = decodeURIComponent(location.hash.slice(1)) || 'c-home';
    var el = document.getElementById(h) || document.getElementById('c-home');
    var chap = el.classList.contains('chap') ? el : el.closest('.chap');
    if (!chap) { chap = document.getElementById('c-home'); el = chap; }
    hideResults();
    $$('.chap.active').forEach(function (c) { if (c !== chap) c.classList.remove('active'); });
    chap.classList.add('active');
    $$('.nc').forEach(function (n) {
      var on = n.dataset.key === chap.dataset.key;
      n.classList.toggle('active', on);
      if (!on) n.classList.remove('fold');
    });
    var nc = $('.nc.active > .nt'); if (nc) nc.scrollIntoView({ block: 'nearest' });
    if (el === chap) { window.scrollTo(0, 0); }
    else {
      el.scrollIntoView({ block: 'start' });
      el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash');
    }
    document.title = chap.dataset.title + ' · 美国玩具·潮玩测试合规手册';
    document.body.classList.remove('navopen');
  }
  window.addEventListener('hashchange', route);
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('a[href^="#"]');
    if (a && a.getAttribute('href') === location.hash) { ev.preventDefault(); route(); }
  });
  $('#navbtn').addEventListener('click', function () { document.body.classList.toggle('navopen'); });

  // ---------- 左侧导航：双击章节大标题，收起 / 展开它下面的小标题
  var navEl = $('#nav');
  navEl.addEventListener('mousedown', function (ev) { if (ev.detail > 1 && ev.target.closest('.nt')) ev.preventDefault(); });
  navEl.addEventListener('dblclick', function (ev) {
    var t = ev.target.closest('.nt'); if (!t) return;
    ev.preventDefault();
    if (window.getSelection) getSelection().removeAllRanges();
    t.parentNode.classList.toggle('fold');
  });
  $('#printbtn').addEventListener('click', function () { window.print(); });

  // ---------- 搜索
  var IDX = null, results = $('#results'), qbox = $('#q'), timer = null;
  function ownText(e) {
    if (e.tagName === 'LI' && e.querySelector('ul,ol')) {
      var c = e.cloneNode(true); $$('ul,ol', c).forEach(function (x) { x.remove(); }); return txt(c);
    }
    return txt(e);
  }
  function buildIdx() {
    IDX = [];
    $$('.chap').forEach(function (c) {
      $$('h1,h2,h3,h4,p,li,tr,pre', c).forEach(function (e) {
        if (e.tagName === 'LI' && $$(':scope > p', e).length) return;
        if (e.closest('.wb,#recbox')) return;
        var t = ownText(e);
        if (t) IDX.push({ e: e, c: c, t: t, low: t.toLowerCase() });
      });
    });
  }
  function hideResults() { results.hidden = true; document.body.classList.remove('searching'); }
  var n = 0;
  function doSearch() {
    var q = qbox.value.trim().toLowerCase();
    if (q.length < 2) { hideResults(); return; }
    if (!IDX) buildIdx();
    var terms = q.split(/\s+/).filter(Boolean);
    var hits = IDX.filter(function (x) { return terms.every(function (t) { return x.low.indexOf(t) >= 0; }); });
    var shown = hits.slice(0, 200);
    var re = new RegExp('(' + terms.map(function (t) { return t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'gi');
    var h = '<p><b>“' + esc(qbox.value.trim()) + '”：找到 ' + hits.length + ' 处</b>' + (hits.length > 200 ? '（只显示前 200 处，可加关键词缩小范围）' : '') + '　<a href="#" id="closeres">关闭</a></p>';
    shown.forEach(function (x) {
      if (!x.e.id) x.e.id = 'sx' + (++n);
      var i = x.low.indexOf(terms[0]);
      var s = Math.max(0, i - 50), snip = (s > 0 ? '…' : '') + x.t.slice(s, s + 180) + (x.t.length > s + 180 ? '…' : '');
      h += '<a class="r" href="#' + x.e.id + '"><div class="rc">' + esc(x.c.dataset.title) + '</div><div>' + esc(snip).replace(re, '<mark>$1</mark>') + '</div></a>';
    });
    results.innerHTML = h;
    results.hidden = false;
    document.body.classList.add('searching');
    window.scrollTo(0, 0);
    $('#closeres').addEventListener('click', function (ev) { ev.preventDefault(); qbox.value = ''; hideResults(); });
  }
  qbox.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(doSearch, 200); });
  qbox.addEventListener('focus', function () { if (qbox.value.trim().length >= 2) doSearch(); });
  qbox.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { qbox.value = ''; hideResults(); } });

  // ---------- 评审工作台（11 文件）
  var c11 = document.getElementById('c-11'), c18 = document.getElementById('c-18');
  S.score = S.score || {}; S.struct = S.struct || {}; S.flags = S.flags || {}; S.tasks = S.tasks || {}; S.f = S.f || {};

  function findTable(chap, test) {
    return $$('table', chap).filter(function (t) {
      var head = $$('thead th', t).map(txt);
      return test(head);
    })[0] || null;
  }
  function rowKey(tr) { return $$('td', tr).slice(0, 2).map(txt).join(' | '); }
  function bodyRows(t) { return $$('tbody tr', t); }

  // 任务清单（所有章节）
  $$('input.tk').forEach(function (cb) {
    var li = cb.closest('li'), chap = cb.closest('.chap');
    var k = chap.dataset.key + '|' + ownText(li).slice(0, 80);
    cb.dataset.k = k;
    if (k in S.tasks) cb.checked = S.tasks[k];
    cb.addEventListener('change', function () { S.tasks[k] = cb.checked; save(); });
  });

  // 第 1 步：年龄定位（选项取自决策树原文）
  var AGE = [];
  var pre = c11 && $('pre', c11);
  if (pre) {
    pre.textContent.split('\n').forEach(function (line) {
      if (/[├└]─/.test(line)) {
        var m = line.replace(/^[│\s]*[├└]─\s*/, '');
        AGE.push({ label: m.split(/\s*─/)[0].trim(), rest: m.replace(/^[^─]*─+→?\s*/, '').trim() });
      } else if (AGE.length && line.trim() && !/^[│\s]*$/.test(line)) {
        AGE[AGE.length - 1].rest += ' ' + line.replace(/^[│\s]+/, '').trim();
      }
    });
    var box = document.createElement('div');
    box.className = 'wb';
    box.innerHTML = '<h4>本产品的目标年龄（选项取自上方决策树）</h4><div class="agepick">' + AGE.map(function (a, i) {
      return '<label><input type="radio" name="age" id="age-' + i + '" value="' + esc(a.label) + '"' + (S.age === a.label ? ' checked' : '') + '><span>' + esc(a.label) + '</span></label>';
    }).join('') + '</div><div class="note">年龄由品牌方决定，不是工厂决定（决策树第一行）。选 14+ 时，须先完成下方 1.2 合理性审查。下面的标尺取自 03 文件 §0，橙色标出所选年龄段碰到的分界线。</div>';
    var homeRuler = $('#c-home .ruler');
    if (homeRuler) { var rl = homeRuler.cloneNode(true); rl.classList.add('wb-ruler'); box.appendChild(rl); }
    pre.parentNode.insertBefore(box, pre.nextSibling);
    $$('input[name=age]', box).forEach(function (r) { r.addEventListener('change', function () { S.age = r.value; save(); ageRuler(); }); });
    ageRuler();
  }
  // 决策树选项 → 年龄区间（岁），用于标尺
  function ageRange(label) {
    var m;
    if ((m = label.match(/^<\s*(\d+)/))) return [0, +m[1]];
    if ((m = label.match(/(\d+)\s*~\s*<\s*(\d+)/))) return [+m[1], +m[2]];
    if ((m = label.match(/(\d+)\s*~\s*≤\s*(\d+)/))) return [+m[1], +m[2] + 1];
    if ((m = label.match(/^(\d+)\s*\+/))) return [+m[1], 16];
    if ((m = label.match(/^(\d+)\s*岁/))) return [+m[1], +m[1] + 1];
    return null;
  }
  function ageRuler() {
    var rl = $('.wb-ruler', c11); if (!rl) return;
    var r = S.age ? ageRange(S.age) : null;
    rl.classList.toggle('has-sel', !!r);
    $$('.rl-row[data-lo]', rl).forEach(function (row) {
      var lo = +row.dataset.lo, hi = +row.dataset.hi;
      var hit = r && lo < r[1] && hi > r[0];
      row.classList.toggle('on', !!hit);
      row.classList.toggle('dim', !!r && !hit);
      var sel = $('.rl-sel', row);
      if (r) { sel.style.left = (r[0] / 16 * 100) + '%'; sel.style.width = ((r[1] - r[0]) / 16 * 100) + '%'; }
    });
  }

  // 第 1 步：14+ 合理性打分
  var scoreT = c11 && findTable(c11, function (h) { return h.some(function (x) { return x.indexOf('偏儿童') >= 0; }); });
  var BANDS = [], scoreBox = null;
  if (scoreT) {
    $('thead tr', scoreT).insertAdjacentHTML('beforeend', '<th>本产品</th>');
    bodyRows(scoreT).forEach(function (tr) {
      var k = rowKey(tr); tr.dataset.k = k;
      var v = S.score[k] || '';
      var td = document.createElement('td'); td.className = 'pick';
      td.innerHTML = '<select><option value="">— 未判断</option><option value="1">偏儿童 1 分</option><option value="0">偏成人 0 分</option></select>';
      td.firstChild.value = v;
      td.firstChild.addEventListener('change', function () { S.score[k] = this.value; save(); scoreUpdate(); });
      tr.appendChild(td);
    });
    // 判读建议（11 文件原文列表）
    var el = scoreT.closest('.tw').nextElementSibling;
    while (el && !(el.tagName === 'P' && txt(el).indexOf('判读建议') >= 0)) el = el.nextElementSibling;
    if (el && el.nextElementSibling && el.nextElementSibling.tagName === 'UL') {
      $$('li', el.nextElementSibling).forEach(function (li) {
        var t = txt(li), m;
        if ((m = t.match(/(\d+)\s*[–-]\s*(\d+)\s*分/))) BANDS.push({ lo: +m[1], hi: +m[2], li: li });
        else if ((m = t.match(/≥\s*(\d+)\s*分/))) BANDS.push({ lo: +m[1], hi: 1e9, li: li });
      });
    }
    scoreBox = document.createElement('div'); scoreBox.className = 'wb';
    scoreT.closest('.tw').parentNode.insertBefore(scoreBox, scoreT.closest('.tw').nextSibling);
    scoreUpdate();
  }
  function scoreState() {
    if (!scoreT) return null;
    var rows = bodyRows(scoreT), done = 0, pts = 0;
    rows.forEach(function (tr) { var v = S.score[tr.dataset.k]; if (v === '1' || v === '0') { done++; pts += +v; } });
    var band = BANDS.filter(function (b) { return pts >= b.lo && pts <= b.hi; })[0] || null;
    return { rows: rows, total: rows.length, done: done, pts: pts, band: band };
  }
  function scoreUpdate() {
    var st = scoreState(); if (!st) return;
    BANDS.forEach(function (b) { b.li.classList.toggle('band-on', b === st.band); });
    var cellsH = st.rows.map(function (tr) { var v = S.score[tr.dataset.k]; return '<i class="' + (v === '1' ? 'c1' : v === '0' ? 'c0' : '') + '"></i>'; }).join('');
    // 分数 0…total 共 total+1 格；判读区间取自 11 文件“判读建议”原文
    var pc = function (v) { return (v / (st.total + 1) * 100) + '%'; };
    var zones = BANDS.map(function (b) {
      var lo = b.lo, hi = Math.min(b.hi, st.total);
      return '<span class="zone' + (b === st.band ? ' cur' : '') + '" style="left:calc(' + pc(lo) + ' + 1px);width:calc(' + pc(hi - lo + 1) + ' - 2px)"></span>' +
        '<span class="zl" style="left:' + pc(lo) + '">' + (b.hi > st.total ? '≥' + lo : lo + '–' + b.hi) + ' 分</span>';
    }).join('');
    scoreBox.innerHTML = '<h4>打分结果</h4><div class="score-n">' + st.pts + '<small>分　已判断 ' + st.done + ' / ' + st.total + ' 项</small></div>' +
      '<div class="meter"><div class="cells" style="--n:' + st.total + '">' + cellsH + '</div>' +
      (BANDS.length ? '<div class="scale">' + zones + '<span class="ptr" style="left:' + pc(st.pts + .5) + '"></span></div>' : '') + '</div>' +
      (st.done < st.total ? '还有 ' + (st.total - st.done) + ' 项未判断（未判断的按 0 分计，最终分数只会更高）。' : '') +
      (st.band ? '<br>对应下方“判读建议”中的：<b>' + esc(txt(st.band.li)) + '</b>' : '') +
      '<div class="warn">⚠️ 分数区间和处理建议是资料库的 💡 内部标准，不是法规；见 <a class="qref" href="#q-L-02">L-02</a>，律师背书前不作为评审标准。</div>';
  }

  // 第 2 步、第 4 步：勾选行；第 5 步：单选
  function pickTable(t, store, type, name) {
    if (!t) return;
    $('thead tr', t).insertAdjacentHTML('afterbegin', '<th>' + (type === 'radio' ? '选' : '勾选') + '</th>');
    bodyRows(t).forEach(function (tr) {
      var k = rowKey(tr); tr.dataset.k = k;
      var td = document.createElement('td'); td.className = 'pick';
      var inp = document.createElement('input'); inp.type = type; if (name) inp.name = name;
      inp.checked = type === 'radio' ? S.concl === k : !!store[k];
      tr.classList.toggle('picked', inp.checked);
      inp.addEventListener('change', function () {
        if (type === 'radio') { S.concl = k; bodyRows(t).forEach(function (r) { r.classList.toggle('picked', r === tr); }); }
        else { store[k] = inp.checked; tr.classList.toggle('picked', inp.checked); }
        save();
      });
      td.appendChild(inp); tr.insertBefore(td, tr.firstChild);
    });
  }
  var structT = c11 && findTable(c11, function (h) { return h[0] && h[0].indexOf('结构') === 0; });
  var flagT = c11 && findTable(c11, function (h) { return h[0] === '红旗'; });
  var conclT = c11 && findTable(c11, function (h) { return h[0] === '结论'; });
  pickTable(structT, S.struct, 'checkbox');
  pickTable(flagT, S.flags, 'checkbox');
  pickTable(conclT, null, 'radio', 'concl');

  // ---------- 评审记录
  var recbox = document.getElementById('recbox');
  var FIELDS = [['name', '产品名称 / 型号', 'text'], ['supplier', '供应商', 'text'], ['reviewer', '评审人', 'text'], ['date', '评审日期', 'date'], ['notes', '备注', 'area']];
  if (recbox) {
    recbox.innerHTML = '<div class="fields">' + FIELDS.map(function (f) {
      var v = esc(S.f[f[0]] || '');
      return '<label>' + f[1] + (f[2] === 'area' ? '<textarea data-f="' + f[0] + '">' + v + '</textarea>' : '<input type="' + f[2] + '" data-f="' + f[0] + '" value="' + v + '">') + '</label>';
    }).join('') + '</div><div><button class="wbtn" id="recprint">打印 / 存 PDF</button><button class="wbtn ghost" id="recclear">清空本次评审</button></div><div id="recout"></div>';
    $$('[data-f]', recbox).forEach(function (i) { i.addEventListener('input', function () { S.f[i.dataset.f] = i.value; save(); }); });
    $('#recprint').addEventListener('click', function () { document.body.classList.add('print-record'); window.print(); });
    window.addEventListener('afterprint', function () { document.body.classList.remove('print-record'); });
    $('#recclear').addEventListener('click', function () {
      if (confirm('清空本次评审的全部勾选、打分和填写内容？此操作不能撤销。')) { S = {}; store(KEY, S); location.reload(); }
    });
  }
  function cellsHTML(tr, skipPick) {
    return $$('td', tr).filter(function (td) { return !(skipPick && td.classList.contains('pick')); }).map(function (td) { return '<td>' + td.innerHTML + '</td>'; }).join('');
  }
  function headHTML(t) {
    return '<tr>' + $$('thead th', t).filter(function (th, i) { return !(txt(th) === '勾选' || txt(th) === '选' || txt(th) === '本产品'); }).map(function (th) { return '<th>' + th.innerHTML + '</th>'; }).join('') + '</tr>';
  }
  function headingOf(li) {
    var ul = li.parentElement;
    while (ul.parentElement && !ul.parentElement.classList.contains('chap')) ul = ul.parentElement;
    var e = ul.previousElementSibling;
    while (e && !/^H[2-4]$/.test(e.tagName)) e = e.previousElementSibling;
    return e ? txt(e) : '';
  }
  function taskList(chap) {
    if (!chap) return '';
    var groups = [], cur = null;
    $$('input.tk', chap).forEach(function (cb) {
      var li = cb.closest('li'), h = headingOf(li);
      if (!cur || cur.h !== h) { cur = { h: h, items: [] }; groups.push(cur); }
      cur.items.push((cb.checked ? '☑ ' : '☐ ') + esc(ownText(li)));
    });
    return groups.map(function (g) { return '<h4>' + esc(g.h) + '</h4><div>' + g.items.join('<br>') + '</div>'; }).join('');
  }
  function renderRecord() {
    var out = document.getElementById('recout'); if (!out) return;
    var h = '<h2 style="border:0;margin-top:0">评审记录</h2><div class="tw"><table>' + FIELDS.map(function (f) {
      return '<tr><th>' + f[1] + '</th><td>' + (esc(S.f[f[0]] || '') || '<span class="empty">（未填）</span>').replace(/\n/g, '<br>') + '</td></tr>';
    }).join('') + '</table></div>';
    // 第 1 步
    var age = AGE.filter(function (a) { return a.label === S.age; })[0];
    h += '<h3>第 1 步　目标年龄</h3>' + (age ? '<p><b>' + esc(age.label) + '</b>：' + esc(age.rest) + '</p>' : '<p class="empty">未选择</p>');
    var st = scoreState();
    if (st && st.done) {
      h += '<p>14+ 合理性打分：已判断 ' + st.done + ' / ' + st.total + ' 项，偏儿童 <b>' + st.pts + '</b> 分。' +
        (st.band ? '对应 11 文件 💡 判读建议：' + esc(txt(st.band.li)) : '') + '</p>' +
        '<p class="note">⚠️ 分数区间和处理建议为 💡 内部标准，非法规（90 文件 L-02，待律师背书）。</p>' +
        '<div class="tw"><table><tr><th>#</th><th>问题</th><th>判断</th></tr>' + st.rows.map(function (tr) {
          var v = S.score[tr.dataset.k], tds = $$('td', tr);
          return '<tr><td>' + tds[0].innerHTML + '</td><td>' + tds[1].innerHTML + '</td><td>' + (v === '1' ? '偏儿童（1）' : v === '0' ? '偏成人（0）' : '—') + '</td></tr>';
        }).join('') + '</table></div>';
    } else if (st) { h += '<p class="empty">14+ 合理性打分：未填写</p>'; }
    // 第 2 步
    h += '<h3>第 2 步　适用测试项（勾选的产品结构）</h3>';
    if (structT) {
      var rows = bodyRows(structT).filter(function (tr) { return S.struct[tr.dataset.k]; });
      h += rows.length ? '<div class="tw"><table>' + headHTML(structT) + rows.map(function (tr) { return '<tr>' + cellsHTML(tr, true) + '</tr>'; }).join('') + '</table></div>' : '<p class="empty">未勾选</p>';
    }
    // 第 3 步
    h += '<h3>第 3 步　文件审查（11 文件）</h3>' + taskList(c11);
    if (c18 && $('input.tk', c18)) h += '<h3>测试报告审核清单（18 文件）</h3>' + taskList(c18);
    // 第 4 步
    h += '<h3>第 4 步　红旗</h3>';
    if (flagT) {
      var fr = bodyRows(flagT).filter(function (tr) { return S.flags[tr.dataset.k]; });
      h += fr.length ? '<div class="tw"><table>' + headHTML(flagT) + fr.map(function (tr) { return '<tr>' + cellsHTML(tr, true) + '</tr>'; }).join('') + '</table></div>' : '<p class="empty">未勾选任何红旗</p>';
    }
    // 第 5 步
    h += '<h3>第 5 步　结论</h3>';
    var cr = conclT && bodyRows(conclT).filter(function (tr) { return tr.dataset.k === S.concl; })[0];
    h += cr ? '<div class="tw"><table>' + headHTML(conclT) + '<tr>' + cellsHTML(cr, true) + '</tr></table></div>' : '<p class="empty">未选择</p>';
    h += '<p class="note">生成时间：' + new Date().toLocaleString('zh-CN') + '　｜　' + esc($('.brand .ver').textContent) +
      '　｜　依据《美国玩具·潮玩测试合规手册》评审工作台（11、18 文件）。勾选结果由评审人判断，手册不自动下结论。</p>';
    out.innerHTML = h;
  }
  renderRecord();

  // ---------- 5 步流程条上的进度
  function stepUpdate() {
    if (!c11) return;
    var f = function (n) { return $('.fstep[data-step="' + n + '"]', c11); };
    var set = function (n, done, text) { var e = f(n); if (!e) return; e.classList.toggle('done', !!done); $('em', e).textContent = text; };
    var st = scoreState();
    var is14 = S.age && /14\s*\+/.test(S.age);
    set(1, S.age && (!is14 || (st && st.done === st.total)),
      S.age ? '已选 ' + S.age + (is14 && st ? '，打分 ' + st.done + '/' + st.total : '') : '未选年龄');
    var ns = structT ? bodyRows(structT).filter(function (tr) { return S.struct[tr.dataset.k]; }).length : 0;
    set(2, ns > 0, ns ? '已勾 ' + ns + ' 种结构' : '未勾选');
    var tk = $$('input.tk', c11), tkd = tk.filter(function (x) { return x.checked; }).length;
    set(3, tk.length && tkd === tk.length, '清单 ' + tkd + '/' + tk.length);
    var nf = flagT ? bodyRows(flagT).filter(function (tr) { return S.flags[tr.dataset.k]; }).length : 0;
    set(4, false, nf ? '勾了 ' + nf + ' 项红旗' : '未勾红旗');
    var cr = conclT && bodyRows(conclT).filter(function (tr) { return tr.dataset.k === S.concl; })[0];
    set(5, !!cr, cr ? txt($$('td', cr)[1]) : '未选结论');
  }
  stepUpdate();

  // ---------- 引用块按首个标记着色
  $$('blockquote').forEach(function (b) {
    var s = $('.st', b); if (!s) return;
    var first = b.textContent.trim().slice(0, 3);
    if (first.indexOf(s.textContent) < 0) return;
    var m = { 'st-idea': 'bq-idea', 'st-warn': 'bq-warn', 'st-star': 'bq-star', 'st-q': 'bq-q' };
    for (var k in m) if (s.classList.contains(k)) b.classList.add(m[k]);
  });

  // ---------- 阅读进度、当前小节、回到顶部
  var prog = $('#prog'), totop = $('#totop'), ticking = false;
  function onScroll() {
    ticking = false;
    var h = document.documentElement.scrollHeight - innerHeight;
    prog.style.width = (h > 0 ? Math.min(100, scrollY / h * 100) : 0) + '%';
    totop.hidden = scrollY < 900;
    var chap = $('.chap.active'); if (!chap || document.body.classList.contains('searching')) return;
    var nc = $('.nc.active'); if (!nc) return;
    var links = $$('.nh', nc), cur = null;
    for (var i = 0; i < links.length; i++) {
      var t = document.getElementById(links[i].getAttribute('href').slice(1));
      if (t && t.getBoundingClientRect().top < 150) cur = links[i]; else if (t) break;
    }
    links.forEach(function (l) { l.classList.toggle('cur', l === cur); });
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  totop.addEventListener('click', function () { scrollTo({ top: 0, behavior: 'smooth' }); });
  addEventListener('keydown', function (ev) {
    if (ev.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { ev.preventDefault(); qbox.focus(); qbox.select(); }
  });
  addEventListener('hashchange', function () { setTimeout(onScroll, 50); });

  route();
  onScroll();
})();
