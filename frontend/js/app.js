const WA = '573013896861';
let authToken = localStorage.getItem('ttn_token') || null;
let authUser  = JSON.parse(localStorage.getItem('ttn_user') || 'null');
let cart      = JSON.parse(localStorage.getItem('ttn_cart') || '[]');
let currentCat    = 'todos';
let currentSearch = '';

// ── API ──
async function api(url, opts = {}) {
  const headers = { 'Content-Type': 'application/json', ...(opts.headers || {}) };
  if (authToken) headers['Authorization'] = `Bearer ${authToken}`;
  const res = await fetch(url, { ...opts, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Error desconocido' }));
    throw new Error(err.detail || 'Error del servidor');
  }
  return res.json();
}

// ── AUTH UI ──
function renderAuthArea() {
  const area = document.getElementById('authArea');
  if (!authUser) {
    area.innerHTML = `<button class="btn-auth" id="openAuthBtn">Ingresar</button>`;
    document.getElementById('openAuthBtn').onclick = () => openModal('authModal');
  } else {
    area.innerHTML = `
      <div class="user-menu" id="userMenu">
        <button class="user-menu-btn" id="userMenuBtn">👤 ${authUser.nombre.split(' ')[0]}</button>
        <div class="user-dropdown" id="userDropdown">
          ${authUser.rol === 'admin' ? '<a href="/admin">⚙️ Panel Admin</a><div class="divider"></div>' : ''}
          <button id="logoutBtn">🚪 Cerrar sesión</button>
        </div>
      </div>`;
    document.getElementById('userMenuBtn').onclick = () =>
      document.getElementById('userDropdown').classList.toggle('open');
    document.getElementById('logoutBtn').onclick = logout;
  }
}

function logout() {
  authToken = null; authUser = null;
  localStorage.removeItem('ttn_token'); localStorage.removeItem('ttn_user');
  renderAuthArea(); loadProducts();
}

// ── MODAL ──
function openModal(id) {
  document.getElementById(id).classList.add('open');
  document.getElementById('overlay').classList.add('open');
}
function closeModal(id) {
  document.getElementById(id).classList.remove('open');
  if (!document.querySelector('.modal.open')) document.getElementById('overlay').classList.remove('open');
}
document.getElementById('overlay').onclick = () => {
  document.querySelectorAll('.modal.open').forEach(m => m.classList.remove('open'));
  document.getElementById('overlay').classList.remove('open');
};
document.getElementById('authModalClose').onclick = () => closeModal('authModal');
document.getElementById('cartClose').onclick = closeCartDrawer;
document.getElementById('checkoutClose').onclick = () => closeModal('checkoutModal');

// ── AUTH TABS ──
document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.onclick = () => {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  };
});

// ── LOGIN ──
document.getElementById('loginBtn').onclick = async () => {
  const email = document.getElementById('loginEmail').value.trim();
  const pwd   = document.getElementById('loginPassword').value;
  const errEl = document.getElementById('loginError');
  errEl.classList.remove('show');
  try {
    const data = await api('/api/auth/login', { method:'POST', body: JSON.stringify({ email, password: pwd }) });
    authToken = data.access_token; authUser = { id: data.id, nombre: data.nombre, rol: data.rol };
    localStorage.setItem('ttn_token', authToken); localStorage.setItem('ttn_user', JSON.stringify(authUser));
    closeModal('authModal'); renderAuthArea(); loadProducts();
  } catch(e) { errEl.textContent = e.message; errEl.classList.add('show'); }
};

// ── REGISTER ──
document.getElementById('registerBtn').onclick = async () => {
  const nombre   = document.getElementById('regNombre').value.trim();
  const email    = document.getElementById('regEmail').value.trim();
  const emailCon = document.getElementById('regEmailConfirm').value.trim();
  const password = document.getElementById('regPassword').value;
  const errEl    = document.getElementById('registerError');
  errEl.classList.remove('show');
  try {
    const data = await api('/api/auth/register', { method:'POST', body: JSON.stringify({ nombre, email, email_confirm: emailCon, password }) });
    authToken = data.access_token; authUser = { id: data.id, nombre: data.nombre, rol: data.rol };
    localStorage.setItem('ttn_token', authToken); localStorage.setItem('ttn_user', JSON.stringify(authUser));
    closeModal('authModal'); renderAuthArea();
  } catch(e) { errEl.textContent = e.message; errEl.classList.add('show'); }
};

// ── LOAD CATEGORIES ──
async function loadCategories() {
  try {
    const cats = await api('/api/categorias');
    const nav = document.getElementById('catNav');
    const extra = cats.map(c =>
      `<button class="cat-btn" data-cat="${c.slug}">${c.icono || ''} ${c.nombre}</button>`
    ).join('');
    nav.innerHTML = `<button class="cat-btn active" data-cat="todos">🏠 Todos</button>` + extra;
    nav.querySelectorAll('.cat-btn').forEach(btn => {
      btn.onclick = () => {
        nav.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentCat = btn.dataset.cat;
        loadProducts();
        document.getElementById('catalogo').scrollIntoView({ behavior:'smooth', block:'start' });
      };
    });
  } catch(e) { console.error('Error cargando categorías:', e); }
}

// ── LOAD PRODUCTS ──
async function loadProducts() {
  const grid = document.getElementById('productGrid');
  grid.innerHTML = `<div class="empty-state"><div class="icon">⏳</div><p>Cargando productos...</p></div>`;
  try {
    const params = new URLSearchParams();
    if (currentCat !== 'todos') params.set('cat', currentCat);
    if (currentSearch) params.set('q', currentSearch);
    const products = await api('/api/productos?' + params.toString());
    document.getElementById('countVal').textContent = products.length;
    if (products.length === 0) {
      grid.innerHTML = `<div class="empty-state"><div class="icon">🔍</div><p>No se encontraron productos.<br/>Intenta con otro término o categoría.</p></div>`;
      return;
    }
    grid.innerHTML = products.map(p => renderProductCard(p)).join('');
  } catch(e) {
    grid.innerHTML = `<div class="empty-state"><div class="icon">⚠️</div><p>Error cargando productos.<br/>Verifica que el servidor esté activo.</p></div>`;
  }
}

function renderProductCard(p) {
  const imgSrc  = p.imagen || null;
  const imgHtml = imgSrc
    ? `<img src="${imgSrc}" alt="${p.nombre}" onerror="this.style.display='none';this.parentNode.querySelector('.p-placeholder').style.opacity='0.35'" /><span class="p-placeholder" style="opacity:0;position:absolute;font-size:3.2rem">${p.categoria_icono || '📦'}</span>`
    : `<span class="p-placeholder">${p.categoria_icono || '📦'}</span>`;
  const catLabel = p.categoria_nombre || '';
  const hasPrice = p.precio > 0;
  const priceHtml = hasPrice
    ? `<div class="product-price">$${p.precio.toLocaleString('es-CO')}</div>`
    : `<div class="product-price no-price">Consultar precio</div>`;
  const actionBtn = hasPrice
    ? `<button class="btn-add-cart" onclick="addToCart(${JSON.stringify(p).replace(/"/g,'&quot;')});event.stopPropagation()">🛒 Agregar al Carrito</button>`
    : `<a href="https://wa.me/${WA}?text=${encodeURIComponent('Hola! Me interesa el producto *' + p.nombre + '* (Ref: ' + p.ref + '). ¿Cuál es el precio y disponibilidad?')}" target="_blank" class="btn-consultar" onclick="event.stopPropagation()">💬 Consultar Precio</a>`;
  return `
    <div class="product-card">
      <div class="product-img">
        ${imgHtml}
        <span class="cat-badge">${catLabel}</span>
      </div>
      <div class="product-body">
        <div class="product-ref">Ref: ${p.ref}</div>
        <div class="product-name">${p.nombre}</div>
        ${priceHtml}
        ${actionBtn}
      </div>
    </div>`;
}

// ── CART ──
function saveCart() { localStorage.setItem('ttn_cart', JSON.stringify(cart)); }

function addToCart(product) {
  const existing = cart.find(i => i.id === product.id);
  if (existing) { existing.cantidad++; }
  else { cart.push({ id: product.id, ref: product.ref, nombre: product.nombre, precio: product.precio, imagen: product.imagen, categoria_icono: product.categoria_icono, cantidad: 1 }); }
  saveCart(); updateCartBadge(); openCartDrawer();
}

function removeFromCart(id) {
  cart = cart.filter(i => i.id !== id);
  saveCart(); updateCartBadge(); renderCartDrawer();
}

function changeQty(id, delta) {
  const item = cart.find(i => i.id === id);
  if (!item) return;
  item.cantidad += delta;
  if (item.cantidad <= 0) { removeFromCart(id); return; }
  saveCart(); updateCartBadge(); renderCartDrawer();
}

function updateCartBadge() {
  const total = cart.reduce((s, i) => s + i.cantidad, 0);
  const badge = document.getElementById('cartBadge');
  badge.textContent = total;
  badge.classList.toggle('show', total > 0);
}

function openCartDrawer() {
  renderCartDrawer();
  document.getElementById('cartDrawer').classList.add('open');
  document.getElementById('overlay').classList.add('open');
}

function closeCartDrawer() {
  document.getElementById('cartDrawer').classList.remove('open');
  if (!document.querySelector('.modal.open')) document.getElementById('overlay').classList.remove('open');
}

function renderCartDrawer() {
  const body   = document.getElementById('cartBody');
  const footer = document.getElementById('cartFooter');
  if (cart.length === 0) {
    body.innerHTML = `<div class="cart-empty"><div class="icon">🛒</div><p>Tu carrito está vacío</p></div>`;
    footer.style.display = 'none'; return;
  }
  body.innerHTML = cart.map(item => {
    const imgSrc  = item.imagen || null;
    const imgHtml = imgSrc
      ? `<img src="${imgSrc}" alt="${item.nombre}" />`
      : `<span>${item.categoria_icono || '📦'}</span>`;
    return `
      <div class="cart-item">
        <div class="cart-item-img">${imgHtml}</div>
        <div class="cart-item-info">
          <div class="cart-item-name">${item.nombre}</div>
          <div class="cart-item-ref">Ref: ${item.ref}</div>
          <div class="cart-item-price">$${item.precio.toLocaleString('es-CO')}</div>
          <div class="cart-item-controls">
            <button class="qty-btn" onclick="changeQty(${item.id},-1)">−</button>
            <span class="qty-val">${item.cantidad}</span>
            <button class="qty-btn" onclick="changeQty(${item.id},1)">+</button>
            <button class="cart-remove" onclick="removeFromCart(${item.id})">🗑️</button>
          </div>
        </div>
      </div>`;
  }).join('');
  const total = cart.reduce((s, i) => s + i.precio * i.cantidad, 0);
  document.getElementById('cartTotal').textContent = '$' + total.toLocaleString('es-CO');
  footer.style.display = 'block';
}

document.getElementById('cartBtn').onclick = openCartDrawer;
document.getElementById('checkoutBtn').onclick = () => {
  closeCartDrawer();
  if (authUser) document.getElementById('coNombre').value = authUser.nombre;
  // limpiar modalidad seleccionada
  document.querySelectorAll('.modalidad-card').forEach(c => c.classList.remove('selected'));
  document.querySelectorAll('input[name="modalidad"]').forEach(r => r.checked = false);
  renderCheckoutSummary();
  openModal('checkoutModal');
};

// ── MODALIDAD ──
const ENVIO_CONTRAENTREGA = 10000;
function selectedModalidad() {
  return document.querySelector('input[name="modalidad"]:checked')?.value || null;
}
function renderCheckoutSummary() {
  const subtotal = cart.reduce((s, i) => s + i.precio * i.cantidad, 0);
  const mod = selectedModalidad();
  const envio = mod === 'contraentrega' ? ENVIO_CONTRAENTREGA : (mod === 'anticipado' ? 0 : null);
  const total = subtotal + (envio || 0);
  document.getElementById('sumSubtotal').textContent = '$' + subtotal.toLocaleString('es-CO');
  document.getElementById('sumEnvio').textContent = envio === null ? 'Elige una modalidad' : (envio === 0 ? 'GRATIS' : '$' + envio.toLocaleString('es-CO'));
  document.getElementById('sumTotal').textContent  = '$' + total.toLocaleString('es-CO');
}
document.querySelectorAll('.modalidad-card').forEach(card => {
  card.addEventListener('click', () => {
    document.querySelectorAll('.modalidad-card').forEach(c => c.classList.remove('selected'));
    card.classList.add('selected');
    card.querySelector('input[type="radio"]').checked = true;
    renderCheckoutSummary();
  });
});

// ── CHECKOUT ──
document.getElementById('submitCheckoutBtn').onclick = async () => {
  const nombre    = document.getElementById('coNombre').value.trim();
  const contacto  = document.getElementById('coContacto').value.trim();
  const direccion = document.getElementById('coDireccion').value.trim();
  const modalidad = selectedModalidad();
  const obs       = document.getElementById('coObs').value.trim();
  const errEl     = document.getElementById('checkoutError');
  errEl.classList.remove('show');
  if (!nombre || !contacto || !direccion) {
    errEl.textContent = 'Completa nombre, contacto y dirección.';
    errEl.classList.add('show'); return;
  }
  if (!modalidad) {
    errEl.textContent = 'Selecciona una modalidad de pago.';
    errEl.classList.add('show'); return;
  }
  try {
    const items = cart.map(i => ({ nombre: i.nombre, ref: i.ref, cantidad: i.cantidad, precio: i.precio }));
    const data = await api('/api/carrito/checkout-link', {
      method: 'POST',
      body: JSON.stringify({ nombre, contacto, direccion, modalidad, observaciones: obs, items })
    });
    cart = []; saveCart(); updateCartBadge();
    closeModal('checkoutModal');
    window.open(data.url, '_blank');
  } catch(e) { errEl.textContent = e.message; errEl.classList.add('show'); }
};

// ── SEARCH ──
document.getElementById('searchInput').addEventListener('input', e => {
  currentSearch = e.target.value;
  loadProducts();
});

// ── CLOSE DROPDOWN ON CLICK OUTSIDE ──
document.addEventListener('click', e => {
  const dd = document.getElementById('userDropdown');
  if (dd && !document.getElementById('userMenu')?.contains(e.target)) dd.classList.remove('open');
});

// ── INIT ──
renderAuthArea();
loadCategories();
loadProducts();
updateCartBadge();
