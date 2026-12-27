// The links remain shareable and keep working as fragment links without JavaScript.
if (document.body.classList.contains('profile')) {
  const siteName = document.title;
  const main = document.querySelector('main');

  function createTabs(nav) {
    const tabs = [...nav.querySelectorAll('a')];
    nav.setAttribute('role', 'tablist');
    tabs.forEach((tab, index) => {
      const id = tab.hash.slice(1);
      const panel = document.getElementById(id);
      tab.id = 'tab-' + id;
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-controls', id);
      panel.setAttribute('role', 'tabpanel');
      panel.setAttribute('aria-labelledby', tab.id);
      panel.tabIndex = 0;

      tab.addEventListener('keydown', event => {
        if (event.altKey || event.ctrlKey || event.metaKey) return;
        const next = {
          ArrowLeft: index - 1, ArrowRight: index + 1,
          Home: 0, End: tabs.length - 1, ' ': index
        }[event.key];
        if (next === undefined) return;
        event.preventDefault();
        const target = tabs[(next + tabs.length) % tabs.length];
        target.focus({ preventScroll: true });
        target.click();
      });
    });

    return id => {
      let label;
      for (const tab of tabs) {
        const panel = document.getElementById(tab.getAttribute('aria-controls'));
        const selected = panel.id === id;
        tab.setAttribute('aria-selected', String(selected));
        tab.tabIndex = selected ? 0 : -1;
        panel.hidden = !selected;
        if (selected) label = tab.textContent;
      }
      return label;
    };
  }

  const showSection = createTabs(document.querySelector('.main-tabs'));
  const sections = [...main.children].map(section => section.id);
  const yearFilter = document.querySelector('.year-filter');
  const years = [...yearFilter.querySelectorAll('a')];
  const records = document.querySelectorAll('.research-results article');
  const groups = document.querySelectorAll('.research-results section, .publication-group');
  yearFilter.hidden = false;

  function filterResearch(selected = years[0]) {
    const year = selected.dataset.year;
    for (const link of years) {
      if (link === selected) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    }
    for (const record of records) {
      record.hidden = Boolean(year && record.dataset.year !== year);
    }
    for (const group of groups) {
      group.hidden = !group.querySelector('article:not([hidden])');
    }
  }

  function render() {
    const id = location.hash.slice(1);
    const filter = years.find(link => link.hash === location.hash);
    const research = filter || id === 'conferences' || id === 'publications';
    const section = research ? 'research' : sections.includes(id) ? id : 'about';
    const label = showSection(section);
    if (research) filterResearch(filter);
    document.body.dataset.view = section;
    const title = filter?.dataset.year ? label + ' ' + filter.dataset.year : label;
    document.title = section === 'about' ? siteName : title + ' | ' + siteName;
    if (id === 'conferences') document.getElementById(id).scrollIntoView();
    else window.scrollTo(0, 0);
  }

  document.querySelectorAll('[role="tab"], .year-filter a, .site-mark').forEach(link => {
    link.addEventListener('click', event => {
      if (event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (location.hash !== link.hash) history.pushState(null, '', link.hash);
      render();
    });
  });
  document.querySelector('.skip').addEventListener('click', event => {
    event.preventDefault();
    main.focus();
    window.scrollTo(0, 0);
  });
  history.scrollRestoration = 'manual';
  window.addEventListener('hashchange', render);
  window.addEventListener('popstate', render);
  render();
}

// The address stays readable even if the browser has no default mail app.
const email = document.querySelector('.email');
if (email) {
  const address = email.querySelector('a');
  const copy = email.querySelector('button');
  let resetLabel;

  copy.hidden = false;
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(address.textContent);
      copy.textContent = 'Copied!';
    } catch {
      window.getSelection().selectAllChildren(address);
      copy.textContent = 'Selected';
      copy.title = 'Copy the selected address manually';
    }
    clearTimeout(resetLabel);
    resetLabel = setTimeout(() => {
      copy.textContent = 'Copy';
      copy.removeAttribute('title');
    }, 2500);
  });

  function dismissEmail(event) {
    if (email.open && !email.contains(event.target)) email.open = false;
  }
  document.addEventListener('click', dismissEmail);
  document.addEventListener('focusin', event => {
    if (event.target.matches(':focus-visible')) dismissEmail(event);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && email.open) {
      email.open = false;
      email.querySelector('summary').focus();
    }
  });
}
