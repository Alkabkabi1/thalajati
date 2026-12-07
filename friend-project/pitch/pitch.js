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

  document.getElementById("next").addEventListener("click", () => show(i + 1));
  document.getElementById("prev").addEventListener("click", () => show(i - 1));

  window.addEventListener("keydown", (e) => {
    if (["ArrowLeft", "ArrowDown", "PageDown", " ", "Enter"].includes(e.key)) {
      e.preventDefault();
      show(i + 1);
    } else if (["ArrowRight", "ArrowUp", "PageUp", "Backspace"].includes(e.key)) {
      e.preventDefault();
      show(i - 1);
    } else if (e.key === "Home") show(0);
    else if (e.key === "End") show(slides.length - 1);
  });

  const hash = parseInt(location.hash.replace("#", ""), 10);
  show(Number.isFinite(hash) && hash >= 1 ? hash - 1 : 0);
  deck.focus();
})();
