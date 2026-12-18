/* Each question and its answers live in the Markdown quick reference.
   A link to #q14 opens the reference. ?step=q14#guide opens the guided view. */
(() => {
  const guide = document.querySelector('.trouble-wizard[data-start]');
  if (!guide) return;
  const addresses = { java: 'errsa.mc.gg', bedrock: 'tidysloth.wdn.gg', port: '19132' };
  const code = value => {
    const tag = document.createElement('code');
    tag.textContent = value;
    return tag;
  };
  document.querySelectorAll('[data-entry]').forEach(el => {
    if (el.dataset.entry === 'java') el.replaceChildren(code(addresses.java));
    if (el.dataset.entry === 'bedrock') el.replaceChildren(code(addresses.bedrock), ' on port ', code(addresses.port));
  });

  const content = guide.querySelector('.trouble-wizard__content');
  const back = guide.querySelector('.trouble-wizard__back');
  const restart = guide.querySelector('.trouble-wizard__restart');
  const start = guide.dataset.start;
  const cases = [...document.querySelectorAll('details.trouble-case')];
  const byId = id => document.getElementById(id);
  const pattern = /^q\d+(-[a-z])?$/;
  const current = () => {
    const key = new URL(location.href).searchParams.get('step');
    return pattern.test(key) && byId(key) ? key : start;
  };
  function guided(url, id) {
    url.searchParams.set('step', id);
    url.hash = 'guide';
    return url.href;
  }
  function asGuideLink(a) {
    const url = new URL(a.href);
    const id = url.hash.slice(1);
    if (pattern.test(id)) a.href = guided(url, id);
  }
  function copy(node) {
    const clone = node.cloneNode(true);
    clone.removeAttribute('id');
    clone.querySelectorAll('[id]').forEach(el => el.removeAttribute('id'));
    clone.querySelectorAll('a.further').forEach(asGuideLink);
    return clone;
  }
  function show(move = false) {
    const key = current();
    const q = byId(key.split('-')[0]);
    const answer = key.includes('-') ? byId(key) : null;
    const title = q.querySelector('summary').textContent;
    const prompt = q.querySelector(':scope > p');
    const notes = q.querySelector('.trouble-notes');
    const choices = document.createElement('div');
    choices.className = 'trouble-answers';
    const heading = document.createElement('h2');
    heading.tabIndex = -1;
    heading.textContent = answer ? answer.firstElementChild.textContent : prompt.textContent;
    guide.querySelector('.trouble-wizard__progress').textContent = title;
    content.replaceChildren(heading);
    for (const node of q.children) {
      if (node.matches('summary') || node === prompt || node === notes) continue;
      const direct = node.querySelector(':scope > a.route');
      if (direct || node.matches('.trouble-option')) {
        if (answer) continue;
        const link = document.createElement('a');
        link.className = 'trouble-answer';
        link.textContent = (direct || node.firstElementChild).textContent;
        link.href = direct ? direct.href : guided(new URL(location.href), node.id);
        if (direct) asGuideLink(link);
        choices.append(link);
      } else {
        content.append(copy(node));
      }
    }
    if (answer) {
      const result = copy(answer);
      result.firstElementChild.remove();
      result.className = 'trouble-result';
      content.append(result);
    }
    if (choices.children.length) content.append(choices);
    if (answer || !q.querySelector('.trouble-option')) content.append(copy(notes));
    back.disabled = restart.disabled = key === start;
    guide.hidden = false;
    if (move) {
      heading.focus({preventScroll:true});
      guide.scrollIntoView({block:'start'});
    }
  }
  const trail = () => history.state?.troubleTrail || [];
  function visit(id, steps) {
    history.pushState({troubleTrail:steps}, '', guided(new URL(location.href), id));
    show(true);
  }
  guide.addEventListener('click', e => {
    const link = e.target.closest('a');
    if (!link || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const url = new URL(link.href);
    const id = url.searchParams.get('step');
    const here = new URL(location.href);
    if (url.origin !== here.origin || url.pathname !== here.pathname ||
        url.searchParams.get('page') !== here.searchParams.get('page') ||
        !pattern.test(id) || !byId(id)) return;
    e.preventDefault();
    visit(id, [...trail(),current()]);
  });
  back.addEventListener('click', () => {
    const steps = [...trail()];
    visit(steps.pop() || (current().includes('-') ? current().split('-')[0] : start), steps);
  });
  restart.addEventListener('click', () => visit(start, []));
  const find = document.querySelector('.trouble-find');
  const search = find.querySelector('input');
  function filter() {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    let matches = 0;
    for (const q of cases) {
      const text = q.textContent.toLowerCase();
      q.hidden = !words.every(w => text.includes(w));
      if (!q.hidden) matches++;
    }
    find.querySelector('span').textContent = matches + ' of ' + cases.length;
    document.querySelectorAll('.trouble-find ~ h3').forEach(h => {
      let next = h.nextElementSibling;
      while (next?.matches('details[hidden]')) next = next.nextElementSibling;
      h.hidden = !next?.matches('details');
    });
  }
  search.addEventListener('input', filter);
  find.hidden = false;
  filter();
  function reveal() {
    const id = location.hash.slice(1);
    if (!pattern.test(id) || !byId(id)) return;
    search.value = '';
    filter();
    byId(id).closest('details').open = true;
    byId(id).scrollIntoView({block:'start'});
  }
  window.addEventListener('popstate', () => show(location.hash === '#guide'));
  window.addEventListener('hashchange', reveal);
  show();
  reveal();
})();
