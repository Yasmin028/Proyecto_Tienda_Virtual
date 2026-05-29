let adminToken = null;
let adminUser  = null;
let allCats    = [];
let allProds   = [];

async function adminApi(url, opts = {}) {
  const headers = { 'Content-Type': 'application/json', ...(opts.headers || {}) };
  if (adminToken) headers['Authorization'] = `Bearer ${adminToken}`;
  const res = await fetch(url, { ...opts, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Error' }));
    throw new Error(err.detail || 'Error del servidor');
  }
  return res.json();
}

// ── LOGIN ──
document.getElementById('adminLoginBtn').onclick = async () => {
  const email = document.getElementById('adminEmail').value.trim();
  const pwd   = document.getElementById('adminPassword').value;
  const err   = document.getElementById('adminLoginError');
  err.classList.remove('show');
  try {
    const data = await adminApi('/api/auth/login', { method:'POST', body: JSON.stringify({ email, password: pwd }) });
    if (data.rol !== 'admin') throw new Error('Acceso denegado. Se requiere rol administrador.');
    adminToken = data.access_token; adminUser = data;
    document.getElementById('loginScreen').style.display = 'none';
    document.getElementById('adminLayout').style.display = 'flex';
    document.getElementById('topbarUser').textContent = '👤 ' + data.nombre;
    loadDashboard(); loadAdminProducts(); loadAdminCats(); loadAdminUsers();
  } catch(e) { err.textContent = e.message; err.classList.add('show'); }
};

document.getElementById('adminLogout').onclick = () => {
  adminToken = null; adminUser = null;
  document.getElementById('adminLayout').style.display = 'none';
  document.getElementById('loginScreen').style.display = 'flex';
};

// ── NAV ──
document.querySelectorAll('.nav-link').forEach(link => {
  link.onclick = () => {
    document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    link.classList.add('active');
    const panel = document.getElementById('panel-' + link.dataset.panel);
    if (panel) panel.classList.add('active');
    document.getElementById('topbarTitle').textContent = link.textContent.trim();
  };
});

// ── DASHBOARD ──
async function loadDashboard() {
  try {
    const [prods, cats, users] = await Promise.all([
      adminApi('/api/productos/admin-list'),
      adminApi('/api/categorias/all'),
      adminApi('/api/auth/usuarios'),
    ]);
    document.getElementById('statTotalProd').textContent  = prods.length;
    document.getElementById('statActiveProd').textContent = prods.filter(p => p.estado).length;
    document.getElementById('statTotalCat').textContent   = cats.length;
    document.getElementById('statTotalUsers').textContent = users.length;
  } catch(e) {}
}

// ── PRODUCTS ──
async function loadAdminProducts() {
  try {
    allProds = await adminApi('/api/productos/admin-list');
    renderProductsTable(allProds);
    populateCatSelects();
  } catch(e) { console.error(e); }
}

function renderProductsTable(products) {
  const tbody = document.getElementById('productsTbody');
  if (!products.length) { tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;color:var(--gray-400);padding:40px">Sin productos</td></tr>'; return; }
  tbody.innerHTML = products.map(p => {
    const imgCell = p.imagen
      ? `<div class="td-img"><img src="${p.imagen}" alt="" /></div>`
      : `<div class="td-img">${p.categoria_icono || '📦'}</div>`;
    return `<tr>
      <td>${imgCell}</td>
      <td style="font-size:.78rem;color:var(--gray-400)">${p.ref}</td>
      <td>${p.nombre}</td>
      <td><span style="font-size:.78rem">${p.categoria_nombre || '—'}</span></td>
      <td style="font-family:'Rajdhani',sans-serif;color:var(--blue-400)">${p.precio > 0 ? '$' + p.precio.toLocaleString('es-CO') : '—'}</td>
      <td><span class="status-dot ${p.estado?'on':'off'}"></span>${p.estado?'Activo':'Inactivo'}</td>
      <td><div class="actions-cell">
        <button class="btn-sm btn-edit" onclick="editProduct(${p.id})">✏️</button>
        <button class="btn-sm btn-toggle ${p.estado?'active':'inactive'}" onclick="toggleProduct(${p.id})">${p.estado?'Desactivar':'Activar'}</button>
        <button class="btn-sm btn-danger" onclick="deleteProduct(${p.id})">🗑️</button>
      </div></td>
    </tr>`;
  }).join('');
}

function populateCatSelects() {
  const opts = allCats.map(c => `<option value="${c.id}">${c.nombre}</option>`).join('');
  document.getElementById('pCat').innerHTML = '<option value="">Sin categoría</option>' + opts;
  document.getElementById('productCatFilter').innerHTML = '<option value="">Todas las categorías</option>' + opts;
}

document.getElementById('btnNewProduct').onclick = () => {
  document.getElementById('editProductId').value = '';
  document.getElementById('productFormTitle').textContent = 'Nuevo Producto';
  ['pRef','pNombre','pDesc','pImagen'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('pPrecio').value = '0';
  document.getElementById('pEstado').value = 'true';
  document.getElementById('pCat').value = '';
  document.getElementById('pImagenPreview').style.display = 'none';
  document.getElementById('productFormError').classList.remove('show');
  document.getElementById('productFormSuccess').classList.remove('show');
  document.getElementById('productFormWrap').style.display = 'block';
};

document.getElementById('cancelProductBtn').onclick = () => {
  document.getElementById('productFormWrap').style.display = 'none';
};

function editProduct(id) {
  const p = allProds.find(x => x.id === id);
  if (!p) return;
  document.getElementById('editProductId').value = id;
  document.getElementById('productFormTitle').textContent = 'Editar Producto';
  document.getElementById('pRef').value    = p.ref;
  document.getElementById('pNombre').value = p.nombre;
  document.getElementById('pDesc').value   = p.descripcion || '';
  document.getElementById('pImagen').value = p.imagen || '';
  document.getElementById('pPrecio').value = p.precio;
  document.getElementById('pEstado').value = p.estado ? 'true' : 'false';
  document.getElementById('pCat').value    = p.categoria_id || '';
  const prev = document.getElementById('pImagenPreview');
  if (p.imagen) { prev.src = p.imagen; prev.style.display = 'block'; } else prev.style.display = 'none';
  document.getElementById('productFormError').classList.remove('show');
  document.getElementById('productFormSuccess').classList.remove('show');
  document.getElementById('productFormWrap').style.display = 'block';
}

document.getElementById('pImagenFile').onchange = async (e) => {
  const file = e.target.files[0]; if (!file) return;
  const fd = new FormData(); fd.append('file', file);
  try {
    const res = await fetch('/api/productos/upload-imagen', { method:'POST', headers:{'Authorization':'Bearer '+adminToken}, body: fd });
    const data = await res.json();
    document.getElementById('pImagen').value = data.imagen;
    const prev = document.getElementById('pImagenPreview');
    prev.src = data.imagen; prev.style.display = 'block';
  } catch(e) { alert('Error subiendo imagen: ' + e.message); }
};

document.getElementById('saveProductBtn').onclick = async () => {
  const id       = document.getElementById('editProductId').value;
  const ref      = document.getElementById('pRef').value.trim();
  const nombre   = document.getElementById('pNombre').value.trim();
  const desc     = document.getElementById('pDesc').value.trim();
  const imagen   = document.getElementById('pImagen').value.trim();
  const precio   = parseFloat(document.getElementById('pPrecio').value) || 0;
  const estado   = document.getElementById('pEstado').value === 'true';
  const catId    = document.getElementById('pCat').value;
  const errEl    = document.getElementById('productFormError');
  const succEl   = document.getElementById('productFormSuccess');
  errEl.classList.remove('show'); succEl.classList.remove('show');
  if (!ref || !nombre) { errEl.textContent = 'Referencia y nombre son obligatorios.'; errEl.classList.add('show'); return; }
  const body = { ref, nombre, descripcion: desc || null, imagen: imagen || null, precio, estado, categoria_id: catId ? parseInt(catId) : null };
  try {
    if (id) { await adminApi('/api/productos/' + id, { method:'PUT', body: JSON.stringify(body) }); }
    else     { await adminApi('/api/productos',      { method:'POST', body: JSON.stringify(body) }); }
    succEl.textContent = 'Guardado correctamente.'; succEl.classList.add('show');
    await loadAdminProducts(); loadDashboard();
    setTimeout(() => { document.getElementById('productFormWrap').style.display = 'none'; }, 1200);
  } catch(e) { errEl.textContent = e.message; errEl.classList.add('show'); }
};

async function toggleProduct(id) {
  const p = allProds.find(x => x.id === id); if (!p) return;
  try {
    await adminApi('/api/productos/' + id, { method:'PUT', body: JSON.stringify({ estado: !p.estado }) });
    await loadAdminProducts(); loadDashboard();
  } catch(e) { alert(e.message); }
}

async function deleteProduct(id) {
  if (!confirm('¿Seguro que deseas eliminar este producto?')) return;
  try { await adminApi('/api/productos/' + id, { method:'DELETE' }); await loadAdminProducts(); loadDashboard(); }
  catch(e) { alert(e.message); }
}

document.getElementById('productSearch').oninput = filterProducts;
document.getElementById('productCatFilter').onchange = filterProducts;

function filterProducts() {
  const q   = document.getElementById('productSearch').value.toLowerCase();
  const cat = document.getElementById('productCatFilter').value;
  let filtered = allProds;
  if (q) filtered = filtered.filter(p => p.nombre.toLowerCase().includes(q) || p.ref.toLowerCase().includes(q));
  if (cat) filtered = filtered.filter(p => String(p.categoria_id) === cat);
  renderProductsTable(filtered);
}

// ── CATEGORIES ──
async function loadAdminCats() {
  try {
    allCats = await adminApi('/api/categorias/all');
    renderCatsTable(allCats);
    populateCatSelects();
  } catch(e) {}
}

function renderCatsTable(cats) {
  const tbody = document.getElementById('catsTbody');
  tbody.innerHTML = cats.map(c => `<tr>
    <td style="color:var(--gray-400)">${c.id}</td>
    <td style="font-size:1.3rem">${c.icono || ''}</td>
    <td>${c.nombre}</td>
    <td style="font-size:.78rem;color:var(--gray-400)">${c.slug}</td>
    <td><span class="status-dot ${c.activo?'on':'off'}"></span>${c.activo?'Activo':'Inactivo'}</td>
    <td><div class="actions-cell">
      <button class="btn-sm btn-edit" onclick="editCat(${c.id})">✏️</button>
      <button class="btn-sm btn-toggle ${c.activo?'active':'inactive'}" onclick="toggleCat(${c.id})">${c.activo?'Desactivar':'Activar'}</button>
      <button class="btn-sm btn-danger" onclick="deleteCat(${c.id})">🗑️</button>
    </div></td>
  </tr>`).join('');
}

document.getElementById('btnNewCat').onclick = () => {
  document.getElementById('editCatId').value = '';
  document.getElementById('catFormTitle').textContent = 'Nueva Categoría';
  ['cNombre','cSlug','cIcono','cDesc'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('cActivo').value = 'true';
  document.getElementById('catFormError').classList.remove('show');
  document.getElementById('catFormWrap').style.display = 'block';
};

document.getElementById('cancelCatBtn').onclick = () => document.getElementById('catFormWrap').style.display = 'none';

function editCat(id) {
  const c = allCats.find(x => x.id === id); if (!c) return;
  document.getElementById('editCatId').value = id;
  document.getElementById('catFormTitle').textContent = 'Editar Categoría';
  document.getElementById('cNombre').value = c.nombre;
  document.getElementById('cSlug').value   = c.slug;
  document.getElementById('cIcono').value  = c.icono || '';
  document.getElementById('cDesc').value   = c.descripcion || '';
  document.getElementById('cActivo').value = c.activo ? 'true' : 'false';
  document.getElementById('catFormError').classList.remove('show');
  document.getElementById('catFormWrap').style.display = 'block';
}

document.getElementById('saveCatBtn').onclick = async () => {
  const id     = document.getElementById('editCatId').value;
  const nombre = document.getElementById('cNombre').value.trim();
  const slug   = document.getElementById('cSlug').value.trim();
  const icono  = document.getElementById('cIcono').value.trim();
  const desc   = document.getElementById('cDesc').value.trim();
  const activo = document.getElementById('cActivo').value === 'true';
  const errEl  = document.getElementById('catFormError');
  errEl.classList.remove('show');
  if (!nombre || !slug) { errEl.textContent = 'Nombre y slug son obligatorios.'; errEl.classList.add('show'); return; }
  try {
    if (id) { await adminApi('/api/categorias/' + id, { method:'PUT', body: JSON.stringify({ nombre, icono: icono||null, descripcion: desc||null, activo }) }); }
    else     { await adminApi('/api/categorias',       { method:'POST', body: JSON.stringify({ nombre, slug, icono: icono||null, descripcion: desc||null }) }); }
    await loadAdminCats(); loadDashboard();
    document.getElementById('catFormWrap').style.display = 'none';
  } catch(e) { errEl.textContent = e.message; errEl.classList.add('show'); }
};

async function toggleCat(id) {
  const c = allCats.find(x => x.id === id); if (!c) return;
  try { await adminApi('/api/categorias/' + id, { method:'PUT', body: JSON.stringify({ activo: !c.activo }) }); await loadAdminCats(); }
  catch(e) { alert(e.message); }
}

async function deleteCat(id) {
  if (!confirm('¿Eliminar esta categoría?')) return;
  try { await adminApi('/api/categorias/' + id, { method:'DELETE' }); await loadAdminCats(); loadDashboard(); }
  catch(e) { alert(e.message); }
}

// ── USERS ──
async function loadAdminUsers() {
  try {
    const users = await adminApi('/api/auth/usuarios');
    const tbody = document.getElementById('usersTbody');
    tbody.innerHTML = users.map(u => `<tr>
      <td style="color:var(--gray-400)">${u.id}</td>
      <td>${u.nombre}</td>
      <td style="font-size:.82rem;color:var(--gray-400)">${u.email}</td>
      <td><span style="padding:3px 8px;border-radius:4px;font-size:.75rem;background:${u.rol==='admin'?'rgba(26,127,255,.2)':'rgba(122,155,184,.1)'};color:${u.rol==='admin'?'var(--blue-300)':'var(--gray-400)'}">${u.rol}</span></td>
      <td><span class="status-dot ${u.activo?'on':'off'}"></span>${u.activo?'Activo':'Inactivo'}</td>
      <td><button class="btn-sm btn-toggle ${u.activo?'active':'inactive'}" onclick="toggleUser(${u.id})">${u.activo?'Desactivar':'Activar'}</button></td>
    </tr>`).join('');
  } catch(e) {}
}

async function toggleUser(id) {
  try { await adminApi('/api/auth/usuarios/' + id + '/toggle', { method:'PUT' }); await loadAdminUsers(); loadDashboard(); }
  catch(e) { alert(e.message); }
}

// auto-fill slug from nombre
document.getElementById('cNombre').oninput = e => {
  if (!document.getElementById('editCatId').value) {
    document.getElementById('cSlug').value = e.target.value.toLowerCase()
      .normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/\s+/g,'-').replace(/[^a-z0-9-]/g,'');
  }
};
