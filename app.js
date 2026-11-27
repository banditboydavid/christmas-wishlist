(() => {
  const list = window.WISHLISTS;
  const cats = document.querySelector('#categories');
  let activeCategory = 'All';

  function render() {
    document.querySelector('#list-intro').textContent = list.intro;
    activeCategory = 'All';
    cats.innerHTML = '';
    ['All', ...list.sections.map(section => section.name)].forEach(name => {
      const button = document.createElement('button');
      button.className = 'pill' + (name === activeCategory ? ' active' : '');
      button.textContent = name;
      button.type = 'button';
      button.addEventListener('click', () => { activeCategory = name; updatePills(); filter(); });
      cats.append(button);
    });
    filter();
  }
  function updatePills() {
    [...cats.children].forEach(button => button.classList.toggle('active', button.textContent === activeCategory));
  }
  function filter() {
    const root = document.querySelector('#wishlist-content');
    root.innerHTML = '';
    let count = 0;
    list.sections.filter(s => activeCategory === 'All' || s.name === activeCategory).forEach(section => {
      const sectionEl = document.createElement('section');
      sectionEl.className = 'category';
      const heading = document.createElement('h3');
      heading.className = 'category-heading';
      heading.textContent = section.name;
      const items = document.createElement('div');
      items.className = 'items';
      section.items.forEach(item => {
        const card = document.createElement('article');
        card.className = 'item';
        if (item.image) {
          const image = document.createElement('img');
          image.className = 'item-image';
          image.src = item.image.src;
          image.alt = item.image.alt;
          image.loading = 'lazy';
          card.append(image);
        }
        if (item.priority) {
          const badge = document.createElement('span');
          badge.className = 'badge';
          badge.textContent = 'Priority';
          card.append(badge);
        }
        const copy = document.createElement('div');
        copy.className = 'item-copy';
        copy.innerHTML = item.html;
        card.append(copy);
        items.append(card);
        count++;
      });
      if (items.children.length) { sectionEl.append(heading, items); root.append(sectionEl); }
    });
    document.querySelector('#empty-state').hidden = count > 0;
  }
  render();
})();
