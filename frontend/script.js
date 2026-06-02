// ── Auth guard ─────────────────────────────────────────────────────────────
function requireAuth() {
  const uid = localStorage.getItem("user_id");
  if (!uid) window.location.href = "index.html";
  return { user_id: uid, username: localStorage.getItem("username") };
}

// ── Render navbar ──────────────────────────────────────────────────────────
function renderNavbar(activePage) {
  const { username } = requireAuth();
  const pages = [
    { href: "dashboard.html", label: "📊 Dashboard" },
    { href: "predict.html",   label: "🔍 Predict"   },
    { href: "history.html",   label: "🕒 History"   },
  ];
  const links = pages.map(p =>
    `<a href="${p.href}" class="nav-link${activePage === p.href ? ' active' : ''}">${p.label}</a>`
  ).join("");

  const html = `
    <nav class="navbar">
      <div class="container">
        <div class="brand"><span>❤️</span> Heart Risk Predictor</div>
        <nav>
          ${links}
          <span class="nav-user">👤 ${username}</span>
          <button id="logoutBtn">Sign Out</button>
        </nav>
      </div>
    </nav>`;

  document.body.insertAdjacentHTML("afterbegin", html);
  document.getElementById("logoutBtn").addEventListener("click", () => {
    localStorage.clear();
    window.location.href = "index.html";
  });
}

// ── Utility: risk badge ────────────────────────────────────────────────────
function riskBadge(level) {
  return `<span class="risk-badge risk-${level}">${level}</span>`;
}

// ── Utility: format date ───────────────────────────────────────────────────
function fmtDate(str) {
  return str || "—";
}
