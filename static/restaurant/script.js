// Hamburger drawer
const hamburgerBtn = document.getElementById('hamburgerBtn');
const drawer = document.getElementById('drawer');
const drawerClose = document.getElementById('drawerClose');
const drawerOverlay = document.getElementById('drawerOverlay');

function openDrawer() {
  drawer.classList.add('open');
  drawerOverlay.classList.add('open');
}

function closeDrawer() {
  drawer.classList.remove('open');
  drawerOverlay.classList.remove('open');
}

hamburgerBtn.addEventListener('click', openDrawer);
drawerClose.addEventListener('click', closeDrawer);
drawerOverlay.addEventListener('click', closeDrawer);

// Category filter
const catButtons = document.querySelectorAll('.cat-ticket');
const productCards = document.querySelectorAll('.product-card');

catButtons.forEach(btn => {
  btn.addEventListener('click', () => {
    const selected = btn.dataset.cat;

    catButtons.forEach(b => b.classList.remove('cat-ticket--active'));
    btn.classList.add('cat-ticket--active');

    productCards.forEach(card => {
      card.hidden = selected !== 'all' && card.dataset.cat !== selected;
    });
  });
});

// Cart logic
const cartBar = document.getElementById('cartBar');
const cartCount = document.getElementById('cartCount');
const cartTotal = document.getElementById('cartTotal');
const addButtons = document.querySelectorAll('.add-btn');

const cartModalOverlay = document.getElementById('cartModalOverlay');
const cartModalClose = document.getElementById('cartModalClose');
const cartModalItems = document.getElementById('cartModalItems');
const cartModalTotal = document.getElementById('cartModalTotal');

// cart = { productId: { name, price, qty } }
const cart = {};

function formatSum(num) {
  const currency = (window.CART_I18N && window.CART_I18N.currency) || "so'm";
  return `${num.toLocaleString('ru-RU')} ${currency}`;
}

function getCartStats() {
  let items = 0;
  let sum = 0;
  Object.values(cart).forEach(entry => {
    items += entry.qty;
    sum += entry.qty * entry.price;
  });
  return { items, sum };
}

function renderCartBar() {
  const { items, sum } = getCartStats();
  const itemsWord = (window.CART_I18N && window.CART_I18N.itemsWord) || 'ta mahsulot';

  if (items === 0) {
    cartBar.hidden = true;
    return;
  }

  cartBar.hidden = false;
  cartCount.textContent = `${items} ${itemsWord}`;
  cartTotal.textContent = formatSum(sum);
}

function renderCartModal() {
  const entries = Object.entries(cart);
  const perUnit = (window.CART_I18N && window.CART_I18N.perUnit) || 'dona';
  const emptyCart = (window.CART_I18N && window.CART_I18N.emptyCart) || "Savat hozircha bo'sh";

  if (entries.length === 0) {
    cartModalItems.innerHTML = `<p class="cart-modal__empty">${emptyCart}</p>`;
    cartModalTotal.textContent = formatSum(0);
    return;
  }

  cartModalItems.innerHTML = entries.map(([id, entry]) => `
    <div class="cart-item" data-id="${id}">
      <div class="cart-item__info">
        <h4>${entry.name}</h4>
        <p>${formatSum(entry.price)} / ${perUnit}</p>
      </div>
      <div class="cart-item__qty">
        <button class="qty-minus" aria-label="Kamaytirish">-</button>
        <span>${entry.qty}</span>
        <button class="qty-plus" aria-label="Ko'paytirish">+</button>
      </div>
      <span class="cart-item__price">${formatSum(entry.price * entry.qty)}</span>
    </div>
  `).join('');

  const { sum } = getCartStats();
  cartModalTotal.textContent = formatSum(sum);

  // Attach qty button listeners after render
  cartModalItems.querySelectorAll('.cart-item').forEach(row => {
    const id = row.dataset.id;

    row.querySelector('.qty-plus').addEventListener('click', () => {
      cart[id].qty += 1;
      renderCartModal();
      renderCartBar();
    });

    row.querySelector('.qty-minus').addEventListener('click', () => {
      cart[id].qty -= 1;
      if (cart[id].qty <= 0) {
        delete cart[id];
      }
      renderCartModal();
      renderCartBar();
    });
  });
}

addButtons.forEach(btn => {
  btn.addEventListener('click', () => {
    const card = btn.closest('.product-card');
    const id = card.dataset.id;
    const name = card.dataset.name;
    const priceText = card.querySelector('.price').textContent.replace(/\s/g, '');
    const price = parseInt(priceText, 10);

    if (cart[id]) {
      cart[id].qty += 1;
    } else {
      cart[id] = { name, price, qty: 1 };
    }

    renderCartBar();
  });
});

cartBar.addEventListener('click', () => {
  renderCartModal();
  cartModalOverlay.classList.add('open');
});

cartModalClose.addEventListener('click', () => {
  cartModalOverlay.classList.remove('open');
});

cartModalOverlay.addEventListener('click', (e) => {
  if (e.target === cartModalOverlay) {
    cartModalOverlay.classList.remove('open');
  }
});