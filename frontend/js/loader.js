/* Carga los componentes HTML marcados con [data-component] (anidados incluidos)
   y luego arranca la app que indica <body data-app="..."> */
(async () => {
  const fetchComp = name =>
    fetch(`/components/${name}.html`).then(r => r.text());

  async function expandSlots(root) {
    const slots = root.querySelectorAll('[data-component]');
    if (slots.length === 0) return false;
    const htmls = await Promise.all([...slots].map(el => fetchComp(el.dataset.component)));
    slots.forEach((el, i) => el.outerHTML = htmls[i]);
    return true;
  }

  while (await expandSlots(document)) {}

  const script = document.createElement('script');
  script.src = `/js/${document.body.dataset.app || 'app'}.js`;
  document.body.appendChild(script);
})();
