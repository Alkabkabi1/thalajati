(() => {
  const { emotions, defaultPositives, breathSteps, storageKey } = window.NABDA;

  const panels = {
    feelings: document.getElementById("panel-feelings"),
    breathe: document.getElementById("panel-breathe"),
    positives: document.getElementById("panel-positives"),
  };

  const primaryEl = document.getElementById("primary-emotions");
  const subWrap = document.getElementById("sub-emotions-wrap");
  const subEl = document.getElementById("sub-emotions");
  const cardsEl = document.getElementById("expression-cards");
  const positivesList = document.getElementById("positives-list");
  const positiveForm = document.getElementById("positive-form");
  const positiveInput = document.getElementById("positive-input");
  const watchAlert = document.getElementById("watch-alert");
  const breathText = document.getElementById("breath-text");
  const navButtons = document.querySelectorAll("[data-nav]");

  let selectedEmotion = null;
  let breathTimer = null;
  let breathIndex = 0;

  function showPanel(name) {
    Object.entries(panels).forEach(([key, el]) => {
      el.classList.toggle("hidden", key !== name);
    });
    navButtons.forEach((btn) => {
      const active = btn.dataset.nav === name;
      btn.classList.toggle("nav-active", active);
      btn.classList.toggle("text-slate-400", !active);
    });
    if (name === "breathe") startBreathing();
    else stopBreathing();
    if (name === "positives") renderPositives();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function renderPrimaryEmotions() {
    primaryEl.innerHTML = emotions
      .map(
        (e) => `
      <button type="button" class="emotion-btn" data-emotion="${e.id}" style="background:${e.color}">
        <span class="emoji" aria-hidden="true">${e.emoji}</span>
        <span>${e.label}</span>
      </button>`
      )
      .join("");
  }

  function renderSubEmotions(emotion) {
    subWrap.classList.remove("hidden");
    cardsEl.classList.add("hidden");
    cardsEl.innerHTML = "";
    subEl.innerHTML = emotion.subs
      .map(
        (s) => `
      <button type="button" class="chip-btn" data-sub="${s.id}">
        ${s.label}
      </button>`
      )
      .join("");
  }

  function renderCards(sub) {
    cardsEl.classList.remove("hidden");
    cardsEl.innerHTML = `
      <article class="expression-card bg-skySoft/70 ring-1 ring-skySoft">
        <h3>🗣️ كيف تعبّر عن نفسك</h3>
        <p>${sub.say}</p>
      </article>
      <article class="expression-card bg-[#FFF1EE] ring-1 ring-[#FFD8D3]">
        <h3>🧒 كيف تشرحه لطفلك</h3>
        <p>${sub.child}</p>
      </article>
      <button type="button" id="btn-open-help" class="w-full rounded-2xl bg-tealCalm py-3 text-sm font-extrabold text-white shadow-soft transition hover:brightness-105 active:scale-[0.98]">
        ${
          selectedEmotion.intervention === "breathe"
            ? "هيا نتنفس سوا 🫧"
            : selectedEmotion.intervention === "positives"
              ? "افتح صندوق الإيجابيات 🎁"
              : "ارجع لعجلة المشاعر 🌈"
        }
      </button>
    `;

    const helpBtn = document.getElementById("btn-open-help");
    helpBtn.addEventListener("click", () => {
      if (selectedEmotion.intervention === "breathe") showPanel("breathe");
      else if (selectedEmotion.intervention === "positives")
        showPanel("positives");
      else showPanel("feelings");
    });
  }

  function maybeAutoIntervene(emotion) {
    if (!emotion.intervention) return;
    // Soft delay so the user sees the cards first; they can also jump via button/nav
    window.setTimeout(() => {
      if (selectedEmotion?.id !== emotion.id) return;
      // Don't auto-jump if user already left feelings
      if (!panels.feelings.classList.contains("hidden")) {
        // Keep user on cards; only gently hint by not forcing. Auto-open only when they pick a sub.
      }
    }, 0);
  }

  primaryEl.addEventListener("click", (event) => {
    const btn = event.target.closest("[data-emotion]");
    if (!btn) return;
    const emotion = emotions.find((e) => e.id === btn.dataset.emotion);
    if (!emotion) return;
    selectedEmotion = emotion;

    primaryEl.querySelectorAll(".emotion-btn").forEach((el) => {
      el.classList.toggle("is-selected", el === btn);
    });
    renderSubEmotions(emotion);
    maybeAutoIntervene(emotion);
  });

  subEl.addEventListener("click", (event) => {
    const btn = event.target.closest("[data-sub]");
    if (!btn || !selectedEmotion) return;
    const sub = selectedEmotion.subs.find((s) => s.id === btn.dataset.sub);
    if (!sub) return;

    subEl.querySelectorAll(".chip-btn").forEach((el) => {
      el.classList.toggle("is-selected", el === btn);
    });
    renderCards(sub);

    // Auto-show intervention path hint via button; for anxiety jump is optional.
    // Spec: intervention appears automatically based on feeling — open after card reveal.
    if (selectedEmotion.intervention) {
      window.setTimeout(() => {
        if (selectedEmotion?.intervention) {
          showPanel(selectedEmotion.intervention);
        }
      }, 2200);
    }
  });

  // Watch alert
  document.getElementById("btn-watch").addEventListener("click", () => {
    watchAlert.classList.remove("hidden");
    watchAlert.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });

  document.getElementById("btn-dismiss-alert").addEventListener("click", () => {
    watchAlert.classList.add("hidden");
  });

  document.getElementById("btn-start-feelings").addEventListener("click", () => {
    watchAlert.classList.add("hidden");
    showPanel("feelings");
    primaryEl.classList.add("animate-popIn");
  });

  // Bottom nav
  navButtons.forEach((btn) => {
    btn.addEventListener("click", () => showPanel(btn.dataset.nav));
  });

  // Breathing text cycle
  function startBreathing() {
    stopBreathing();
    breathIndex = 0;
    breathText.textContent = breathSteps[0].text;
    const tick = () => {
      breathText.textContent = breathSteps[breathIndex].text;
      const wait = breathSteps[breathIndex].duration;
      breathIndex = (breathIndex + 1) % breathSteps.length;
      breathTimer = window.setTimeout(tick, wait);
    };
    tick();
  }

  function stopBreathing() {
    if (breathTimer) {
      clearTimeout(breathTimer);
      breathTimer = null;
    }
  }

  // Positives + localStorage
  function loadPositives() {
    try {
      const raw = localStorage.getItem(storageKey);
      if (!raw) {
        savePositives([...defaultPositives]);
        return [...defaultPositives];
      }
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? parsed : [...defaultPositives];
    } catch {
      return [...defaultPositives];
    }
  }

  function savePositives(items) {
    localStorage.setItem(storageKey, JSON.stringify(items));
  }

  function renderPositives() {
    const items = loadPositives();
    if (!items.length) {
      positivesList.innerHTML = `
        <div class="rounded-[1.35rem] bg-skySoft/50 p-4 text-center text-sm text-slate-500">
          صندوقك فاضي الآن… أضف أول لمعة إيجابية ✨
        </div>`;
      return;
    }
    positivesList.innerHTML = items
      .map(
        (item) => `
      <article class="positive-card" data-id="${item.id}">
        <div class="meta">
          <span class="badge">${item.badge || "إيجابية"}</span>
          <button type="button" class="delete-btn" data-delete="${item.id}" aria-label="حذف">حذف</button>
        </div>
        <p class="text-sm leading-relaxed text-slate-700">${escapeHtml(item.text)}</p>
      </article>`
      )
      .join("");
  }

  positivesList.addEventListener("click", (event) => {
    const btn = event.target.closest("[data-delete]");
    if (!btn) return;
    const next = loadPositives().filter((p) => p.id !== btn.dataset.delete);
    savePositives(next);
    renderPositives();
  });

  positiveForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const text = positiveInput.value.trim();
    if (!text) return;
    const items = loadPositives();
    items.unshift({
      id: `p-${Date.now()}`,
      text,
      badge: "منّي",
    });
    savePositives(items);
    positiveInput.value = "";
    renderPositives();
  });

  function escapeHtml(str) {
    return str
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#39;");
  }

  // Init
  renderPrimaryEmotions();
  showPanel("feelings");
  if (window.lucide) window.lucide.createIcons();
})();
