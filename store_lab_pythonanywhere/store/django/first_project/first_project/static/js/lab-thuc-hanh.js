(function () {
  const search = document.getElementById('labSearch');
  const cards = Array.from(document.querySelectorAll('[data-lab-card]'));
  const empty = document.getElementById('labEmpty');

  if (!search || cards.length === 0) return;

  function normalize(value) {
    return (value || '')
      .toString()
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '');
  }

  search.addEventListener('input', function () {
    const keyword = normalize(search.value.trim());
    let visibleCount = 0;

    cards.forEach(function (card) {
      const haystack = normalize(card.dataset.keywords);
      const matched = !keyword || haystack.includes(keyword);
      card.hidden = !matched;
      if (matched) visibleCount += 1;
    });

    if (empty) empty.hidden = visibleCount !== 0;
  });
})();
