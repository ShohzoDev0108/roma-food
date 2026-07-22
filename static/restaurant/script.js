// Navbar scroll shadow
const navbar = document.querySelector('.navbar');

if (navbar) {
  const toggleNavbarShadow = () => {
    navbar.classList.toggle('navbar--scrolled', window.scrollY > 8);
  };
  toggleNavbarShadow();
  window.addEventListener('scroll', toggleNavbarShadow, { passive: true });
}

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

document.querySelectorAll('.drawer__link').forEach(link => {
  link.addEventListener('click', closeDrawer);
});

// Category filter
const catButtons = document.querySelectorAll('.cat-ticket');
const categorySections = document.querySelectorAll('.category-section');

catButtons.forEach(btn => {
  // Ba'zi mobil brauzerlarda "click" kechikib keladi va shu orada
  // tugma :focus/:active holatida "yopishib" ko'rinadi - shuning uchun
  // touchend'da ham darhol blur() chaqiriladi.
  btn.addEventListener('touchend', () => btn.blur(), { passive: true });

  btn.addEventListener('click', () => {
    btn.blur();
    const target = document.getElementById(btn.dataset.target);
    if (target) {
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// Scroll paytida qaysi bo'limda turganimizni aniqlab, tugmani faollashtirish
//
// IntersectionObserver o'rniga getBoundingClientRect asosidagi qo'lda
// hisoblash ishlatiladi: bu qisqa bo'limlarda (masalan bitta-ikkita
// mahsulotli "Donerlar"/"Sosiskalar") ham ishonchli ishlaydi, chunki
// bo'lim balandligi kuzatish zonasidan kichik bo'lsa ham, "eng oxirgi
// yuqoriga o'tib ketgan bo'lim" mantiqi hech qachon bo'limni sakrab
// o'tmaydi.
if (categorySections.length) {
  const sectionsInOrder = Array.from(categorySections);
  const desktopQuery = window.matchMedia('(min-width: 900px)');
  let activeSectionId = null;

  function getTriggerOffset() {
    // .category-section'ning scroll-margin-top qiymatlariga mos —
    // sticky navbar + kategoriya rail balandligidan keyingi chiziq
    return desktopQuery.matches ? 90 : 165;
  }

  function updateActiveCategory() {
    const triggerOffset = getTriggerOffset();
    let current = sectionsInOrder[0];

    for (const section of sectionsInOrder) {
      if (section.getBoundingClientRect().top <= triggerOffset) {
        current = section;
      } else {
        break;
      }
    }

    if (!current || current.id === activeSectionId) return;
    activeSectionId = current.id;

    let activeButton = null;
    catButtons.forEach(b => {
      const isActive = b.dataset.target === current.id;
      b.classList.toggle('cat-ticket--active', isActive);
      if (isActive) activeButton = b;
    });

    // Faol tugma rail ko'rinadigan hududidan tashqarida qolsa,
    // uni gorizontal ravishda silliq scroll qilib ko'rsatish
    // (desktopdagi vertikal sidebar uchun bu deyarli hech narsani o'zgartirmaydi)
    if (activeButton) {
      activeButton.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
    }
  }

  updateActiveCategory();

  let ticking = false;
  window.addEventListener('scroll', () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      updateActiveCategory();
      ticking = false;
    });
  }, { passive: true });
}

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

// Variant (hajm) tugmalari
const variantChips = document.querySelectorAll('.variant-chip');

variantChips.forEach(chip => {
  const addVariantToCart = () => {
    const id = chip.dataset.variantId;
    const name = chip.dataset.variantName;
    const price = parseInt(chip.dataset.variantPrice, 10);

    if (cart[id]) {
      cart[id].qty += 1;
    } else {
      cart[id] = { name, price, qty: 1 };
    }

    renderCartBar();
  };

  chip.addEventListener('click', addVariantToCart);
  chip.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      addVariantToCart();
    }
  });

  const addBtn = chip.querySelector('.variant-chip__add');
  if (addBtn) {
    addBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      addVariantToCart();
    });
  }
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

// Splash screen (kirish animatsiyasi)
const splash = document.getElementById('splashScreen');

if (splash) {
  if (sessionStorage.getItem('splashShown')) {
    splash.remove();
  } else {
    sessionStorage.setItem('splashShown', 'true');
    setTimeout(() => {
      splash.classList.add('splash--hide');
      setTimeout(() => splash.remove(), 700);
    }, 2400);
  }
}