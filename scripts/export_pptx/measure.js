// 注入到演示页：测量当前页标题类文字的逐行位置与样式，写入页面末尾的输出节点（供 headless Chrome --dump-dom 读取）。
(function () {
  var SEL = ".epi, .ans, .lead, .ch b, .ch span, .big, .qline, .open2 .pre, .open2 .main, .cover-kicker, .mark-word, .cover-sub, .cover-line, .brand .bt";
  function run() {
    var sec = document.querySelector("section.active") || document.querySelector("section");
    var sr = sec.getBoundingClientRect();
    var out = { id: sec.id, sec: { l: sr.left, t: sr.top, w: sr.width, h: sr.height, iw: innerWidth, ih: innerHeight }, items: [] };
    sec.querySelectorAll(SEL).forEach(function (el) {
      if (el.closest(".stage, .figs, .house, .hero2, aside")) return;
      var cs = getComputedStyle(el), lines = [], cur = null, lastTop = null;
      var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
      var node;
      while ((node = walker.nextNode())) {
        var ps = getComputedStyle(node.parentElement);
        var st = { color: ps.color, bold: parseInt(ps.fontWeight, 10) >= 600, size: parseFloat(ps.fontSize), font: ps.fontFamily, ls: ps.letterSpacing };
        var t = node.textContent;
        for (var i = 0; i < t.length; i++) {
          var ch = t[i];
          if (ch === "\n") continue;
          var r = document.createRange(); r.setStart(node, i); r.setEnd(node, i + 1);
          var b = r.getBoundingClientRect();
          if (!b.width && ch !== " ") continue;
          if (lastTop === null || Math.abs(b.top - lastTop) > st.size * 0.6) {
            if (lastTop !== null && ch === " ") continue;       // 行首空格（换行处）丢弃
            cur = { top: b.top, left: b.left, right: b.right, h: b.height, runs: [] }; lines.push(cur); lastTop = b.top;
          }
          cur.left = Math.min(cur.left, b.left); cur.right = Math.max(cur.right, b.right);
          var last = cur.runs[cur.runs.length - 1];
          if (last && last.color === st.color && last.bold === st.bold && last.size === st.size && last.font === st.font) last.text += ch;
          else cur.runs.push({ text: ch, color: st.color, bold: st.bold, size: st.size, font: st.font, ls: st.ls });
        }
      }
      if (!lines.length) return;
      var er = el.getBoundingClientRect();
      out.items.push({ sel: el.className || el.tagName, align: cs.textAlign, lh: parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.3,
                       box: { l: er.left, t: er.top, w: er.width, h: er.height }, lines: lines });
    });
    var pre = document.createElement("pre"); pre.id = "__out"; pre.textContent = JSON.stringify(out); document.body.appendChild(pre);
  }
  window.addEventListener("load", function () { setTimeout(run, 1500); });
})();
