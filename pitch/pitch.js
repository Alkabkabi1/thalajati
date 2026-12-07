(() => {
  const slides = Array.from(document.querySelectorAll(".slide"));
  const curEl = document.getElementById("cur");
  const deck = document.getElementById("deck");
  let i = 0;

  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((s, idx) => s.classList.toggle("active", idx === i));
    curEl.textContent = String(i + 1);
    history.replaceState(null, "", `#${i + 1}`);
  }

  function next() {
    show(i + 1);
  }

  function prev() {
    show(i - 1);
  }

  document.getElementById("next").addEventListener("click", next);
  document.getElementById("prev").addEventListener("click", prev);

  window.addEventListener("keydown", (e) => {
    if (["ArrowLeft", "ArrowDown", "PageDown", " ", "Enter"].includes(e.key)) {
      e.preventDefault();
      next();
    } else if (["ArrowRight", "ArrowUp", "PageUp", "Backspace"].includes(e.key)) {
      e.preventDefault();
      prev();
    } else if (e.key === "Home") {
      show(0);
    } else if (e.key === "End") {
      show(slides.length - 1);
    }
  });

  let touchX = null;
  deck.addEventListener(
    "touchstart",
    (e) => {
      touchX = e.changedTouches[0].clientX;
    },
    { passive: true }
  );
  deck.addEventListener(
    "touchend",
    (e) => {
      if (touchX == null) return;
      const dx = e.changedTouches[0].clientX - touchX;
      if (Math.abs(dx) > 40) {
        // swipe right (higher x) → previous in LTR chrome; in RTL deck, treat as next visually
        if (dx > 0) next();
        else prev();
      }
      touchX = null;
    },
    { passive: true }
  );

  const hash = parseInt(location.hash.replace("#", ""), 10);
  show(Number.isFinite(hash) && hash >= 1 ? hash - 1 : 0);
  deck.focus();
})();
