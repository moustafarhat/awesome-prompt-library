// Awesome Prompt Library: copy buttons, fill-in variables, search. No tracking, no network calls except search.json.
(function () {
  "use strict";

  function copyText(text, button) {
    var done = function () {
      var label = button.textContent;
      button.textContent = "Copied ✓";
      button.classList.add("done");
      setTimeout(function () { button.textContent = label; button.classList.remove("done"); }, 1600);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text); done(); });
    } else { fallback(text); done(); }
  }
  function fallback(text) {
    var t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    try { document.execCommand("copy"); } catch (e) { /* nothing else to try */ }
    document.body.removeChild(t);
  }

  // ----- fill-in variables on a prompt page -----
  var main = document.querySelector(".block.main");
  var fields = Array.prototype.slice.call(document.querySelectorAll("textarea[data-var]"));
  var template = main ? main.getAttribute("data-template") : null;

  function currentPrompt() {
    if (!template) return "";
    var values = {};
    fields.forEach(function (f) { if (f.value.trim()) values[f.getAttribute("data-var")] = f.value.trim(); });
    return template.replace(/\{\{([^{}]+)\}\}/g, function (m, name) {
      var v = values[name.trim()];
      return v !== undefined ? v : m;
    });
  }

  function render() {
    if (!main) return;
    var code = main.querySelector("pre code");
    var values = {};
    fields.forEach(function (f) { if (f.value.trim()) values[f.getAttribute("data-var")] = f.value.trim(); });
    code.textContent = "";
    var re = /\{\{([^{}]+)\}\}/g, last = 0, m;
    while ((m = re.exec(template))) {
      code.appendChild(document.createTextNode(template.slice(last, m.index)));
      var mark = document.createElement("mark");
      var v = values[m[1].trim()];
      mark.className = v !== undefined ? "var filled" : "var";
      mark.textContent = v !== undefined ? v : m[0];
      code.appendChild(mark);
      last = re.lastIndex;
    }
    code.appendChild(document.createTextNode(template.slice(last)));
    var text = encodeURIComponent(currentPrompt());
    main.querySelectorAll("a.open").forEach(function (a) {
      a.href = a.getAttribute("data-ai") === "claude" ? "https://claude.ai/new?q=" + text : "https://chatgpt.com/?q=" + text;
    });
  }

  fields.forEach(function (f) {
    f.addEventListener("input", function () {
      f.style.height = "auto"; f.style.height = f.scrollHeight + "px";
      render();
    });
  });

  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("button.copy") : null;
    if (!b) return;
    var block = b.closest(".block");
    var text = block.classList.contains("main") ? currentPrompt() : block.querySelector("pre").textContent;
    copyText(text, b);
  });

  // ----- search on the home page -----
  var q = document.getElementById("q");
  var results = document.getElementById("results");
  if (!q || !results) return;
  var index = null;

  function load() {
    if (index) return Promise.resolve(index);
    return fetch("search.json").then(function (r) { return r.json(); }).then(function (d) { index = d; return d; });
  }

  function search() {
    var terms = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) { results.hidden = true; results.textContent = ""; return; }
    load().then(function (items) {
      var scored = [];
      items.forEach(function (it) {
        var title = (it.t + " " + it.c).toLowerCase(), score = 0;
        for (var i = 0; i < terms.length; i++) {
          if (title.indexOf(terms[i]) !== -1) score += 3;
          else if (it.x.indexOf(terms[i]) !== -1) score += 1;
          else return;
        }
        scored.push([score, it]);
      });
      scored.sort(function (a, b) { return b[0] - a[0]; });
      results.textContent = "";
      scored.slice(0, 30).forEach(function (s) {
        var li = document.createElement("li"), a = document.createElement("a"), small = document.createElement("small");
        a.href = s[1].u; a.textContent = s[1].t; small.textContent = s[1].c;
        a.appendChild(small); li.appendChild(a); results.appendChild(li);
      });
      if (!scored.length) {
        var li = document.createElement("li"); li.textContent = "No prompt found. Try another word."; li.style.padding = "8px 10px";
        results.appendChild(li);
      }
      results.hidden = false;
    });
  }
  q.addEventListener("input", search);
  q.addEventListener("keydown", function (e) {
    if (e.key === "Enter") { var first = results.querySelector("a"); if (first) window.location.href = first.href; }
  });
})();
