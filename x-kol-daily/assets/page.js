// ---------- Theme ----------
const STORAGE_KEY = "kol-daily-theme";
function currentTheme() { return document.documentElement.dataset.theme || "light"; }
function applyThemeIcon() {
  const use = document.getElementById("theme-icon-use");
  if (use) use.setAttribute("href", currentTheme() === "dark" ? "#i-sun" : "#i-moon");
}
(function restoreTheme() {
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved) document.documentElement.dataset.theme = saved;
  } catch (e) {}
})();

function toggleTheme() {
  const next = currentTheme() === "light" ? "dark" : "light";
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem(STORAGE_KEY, next); } catch (e) {}
  applyThemeIcon();
}

// ---------- TOC drawer (mobile) ----------
function openToc()  { document.body.classList.add("toc-open"); }
function closeToc() { document.body.classList.remove("toc-open"); }
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && document.body.classList.contains("toc-open")) closeToc();
});

// ---------- TOC scrollspy ----------
function setupTocSpy() {
  const links = document.querySelectorAll("#toc-nav a[href^='#']");
  if (!links.length) {
    const toc = document.getElementById("toc");
    if (toc) toc.style.display = "none";
    return;
  }
  const map = new Map();
  links.forEach(a => {
    const id = a.getAttribute("href").slice(1);
    const el = document.getElementById(id);
    if (el) map.set(el, a);
    a.addEventListener("click", () => {
      if (window.matchMedia("(max-width: 900px)").matches) closeToc();
    });
  });
  if (!("IntersectionObserver" in window)) return;
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(en => {
      const link = map.get(en.target);
      if (!link) return;
      if (en.isIntersecting) {
        links.forEach(l => l.classList.remove("active"));
        link.classList.add("active");
      }
    });
  }, { rootMargin: "-80px 0px -70% 0px", threshold: 0 });
  map.forEach((_, el) => obs.observe(el));
}

// ---------- Anchor links on h2/h3 ----------
function injectAnchors() {
  document.querySelectorAll(".content h2[id], .content h3[id]").forEach(h => {
    if (h.querySelector(".anchor")) return;
    const a = document.createElement("a");
    a.className = "anchor";
    a.href = "#" + h.id;
    a.setAttribute("aria-label", "Permalink");
    a.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-link"/></svg>';
    h.appendChild(a);
  });
}

// ---------- Copy-to-clipboard on <pre> ----------
function injectCopyButtons() {
  document.querySelectorAll(".content pre").forEach(pre => {
    if (pre.querySelector(".copy-btn")) return;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.setAttribute("aria-label", "Copy code");
    btn.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-copy"/></svg>';
    btn.addEventListener("click", async () => {
      const code = pre.querySelector("code")?.textContent ?? pre.textContent;
      try {
        await navigator.clipboard.writeText(code);
        btn.classList.add("copied");
        btn.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-check"/></svg>';
        setTimeout(() => {
          btn.classList.remove("copied");
          btn.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-copy"/></svg>';
        }, 1500);
      } catch (e) { console.error(e); }
    });
    pre.appendChild(btn);
  });
}

// ---------- Scroll progress ----------
function setupScrollProgress() {
  const bar = document.getElementById("scroll-progress");
  if (!bar) return;
  const onScroll = () => {
    const h = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const p = h > 0 ? (document.documentElement.scrollTop / h * 100) : 0;
    bar.style.width = p + "%";
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}

// ---------- Boot ----------
document.addEventListener("DOMContentLoaded", () => {
  applyThemeIcon();
  injectAnchors();
  injectCopyButtons();
  setupTocSpy();
  setupScrollProgress();
});
