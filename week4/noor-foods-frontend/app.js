let currentProducts = [];
let categoriesById = {};

const productList = document.querySelector("#product-list");
const productCount = document.querySelector("#product-count");

/* ---------------- Product cards ---------------- */

function stockBadge(product) {
  if (product.is_discontinued) {
    return `<span class="rounded-full bg-stone-100 px-2.5 py-1 text-xs font-medium text-stone-600">No longer sold</span>`;
  } else if (product.stock_quantity === 0) {
    return `<span class="rounded-full bg-red-50 px-2.5 py-1 text-xs font-medium text-red-700">Out of stock</span>`;
  } else if (product.stock_quantity < 50) {
    return `<span class="rounded-full bg-amber-50 px-2.5 py-1 text-xs font-medium text-amber-700">Only ${product.stock_quantity} left</span>`;
  } else {
    return `<span class="rounded-full bg-emerald-50 px-2.5 py-1 text-xs font-medium text-emerald-700">In stock · ${product.stock_quantity}</span>`;
  }
}

/* ---------------- Product image gallery ---------------- */

// Dots under the image, one per picture; the current one is wider.
function galleryDots(count, index) {
  return Array.from({ length: count }, (_, i) =>
    `<span class="h-1.5 rounded-full bg-white shadow transition-all ${i === index ? "w-4" : "w-1.5 opacity-60"}"></span>`,
  ).join("");
}

// The picture area at the top of a card. When a product has no images (or a
// link is broken) the coloured placeholder with the first letter shows.
function productGallery(product) {
  const color = categoryColor(product.category_id);
  const initial = escapeHtml(product.name.trim().charAt(0).toUpperCase());
  const images = product.images || [];
  const many = images.length > 1;

  return `
    <div class="relative aspect-[4/3] overflow-hidden rounded-t-2xl">
      <div class="absolute inset-0 grid place-items-center ${color.tile}">
        <span class="text-5xl font-bold opacity-80">${initial}</span>
      </div>
      ${images.length ? `
        <img src="${escapeHtml(images[0])}" alt="${escapeHtml(product.name)}" loading="lazy" referrerpolicy="no-referrer"
             data-gallery-img class="absolute inset-0 size-full object-cover transition duration-300 group-hover:scale-105">` : ""}

      ${many ? `
        <button type="button" data-action="prev-image" aria-label="Previous image"
          class="absolute top-1/2 left-2 grid size-8 -translate-y-1/2 cursor-pointer place-items-center rounded-full bg-white/90 text-stone-700 shadow transition hover:bg-white sm:opacity-0 sm:group-hover:opacity-100">
          <span class="rotate-90">${icon("chevron", "size-4")}</span>
        </button>
        <button type="button" data-action="next-image" aria-label="Next image"
          class="absolute top-1/2 right-2 grid size-8 -translate-y-1/2 cursor-pointer place-items-center rounded-full bg-white/90 text-stone-700 shadow transition hover:bg-white sm:opacity-0 sm:group-hover:opacity-100">
          <span class="-rotate-90">${icon("chevron", "size-4")}</span>
        </button>
        <div data-gallery-dots class="absolute inset-x-0 bottom-2 flex justify-center gap-1">${galleryDots(images.length, 0)}</div>` : ""}

      <div class="absolute top-2 right-2 flex gap-1 rounded-xl bg-white/90 p-0.5 shadow-sm backdrop-blur transition sm:opacity-0 sm:group-hover:opacity-100 sm:focus-within:opacity-100">
        <button type="button" data-action="edit" class="icon-btn size-8" aria-label="Edit ${escapeHtml(product.name)}" title="Edit">${icon("pencil", "size-4")}</button>
        <button type="button" data-action="delete" class="icon-btn danger size-8" aria-label="Delete ${escapeHtml(product.name)}" title="Delete">${icon("trash", "size-4")}</button>
      </div>
    </div>
  `;
}

function productCard(product) {
  const color = categoryColor(product.category_id);
  const category = categoriesById[product.category_id];

  return `
    <li class="group flex flex-col overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm transition hover:-translate-y-0.5 hover:shadow-md ${product.is_discontinued ? "opacity-70" : ""}" data-product-id="${product.product_id}" data-image-index="0">
      ${productGallery(product)}

      <div class="flex flex-1 flex-col p-4">
        ${category ? `<div class="mb-2"><span class="inline-flex rounded-md px-2 py-0.5 text-xs font-medium ring-1 ring-inset ${color.badge}">${escapeHtml(category.name)}</span></div>` : ""}
        <h3 class="line-clamp-2 font-semibold text-stone-900">${escapeHtml(product.name)}</h3>
        <p class="mt-0.5 font-mono text-xs text-stone-400">${escapeHtml(product.sku)}</p>

        <div class="mt-auto flex flex-wrap items-end justify-between gap-2 pt-4">
          <p class="text-xl font-bold tracking-tight text-stone-900">${formatPrice(product.unit_price)}</p>
          ${stockBadge(product)}
        </div>
      </div>
    </li>
  `;
}

// Show image number `index` of a card's product.
function showImage(card, product, index) {
  const count = product.images.length;
  index = (index + count) % count; // wrap around both ways
  card.dataset.imageIndex = index;

  const img = card.querySelector("[data-gallery-img]");
  img.classList.remove("hidden"); // it may have been hidden by a broken link
  img.src = product.images[index];
  card.querySelector("[data-gallery-dots]").innerHTML = galleryDots(count, index);
}

// A broken image link: hide the <img> so the placeholder behind it shows.
// ("error" events don't bubble, so listen in the capture phase.)
productList.addEventListener("error", (event) => {
  if (event.target.matches("[data-gallery-img]")) {
    event.target.classList.add("hidden");
  }
}, true);

function skeletonCards(count = 8) {
  const card = `
    <li class="overflow-hidden rounded-2xl border border-stone-200 bg-white">
      <div class="skeleton aspect-[4/3] rounded-none"></div>
      <div class="p-4">
      <div class="skeleton h-4 w-3/4"></div>
      <div class="skeleton mt-2 h-3 w-1/3"></div>
      <div class="mt-6 flex justify-between"><div class="skeleton h-6 w-20"></div><div class="skeleton h-6 w-16 rounded-full"></div></div>
      </div>
    </li>`;
  return card.repeat(count);
}

function emptyState({ title, text, action = "" }) {
  return `
    <li class="col-span-full flex flex-col items-center rounded-2xl border-2 border-dashed border-stone-200 bg-white px-6 py-16 text-center">
      <span class="grid size-14 place-items-center rounded-full bg-stone-100 text-stone-400">${icon("box", "size-7")}</span>
      <h3 class="mt-4 text-lg font-semibold text-stone-900">${title}</h3>
      <p class="mt-1 max-w-sm text-sm text-stone-500">${text}</p>
      ${action}
    </li>
  `;
}

function showProducts(products) {
  currentProducts = products;
  productCount.textContent =
    products.length === 1 ? "1 product" : `${products.length} products`;

  if (products.length === 0) {
    productList.innerHTML = hasFilters()
      ? emptyState({
          title: "No products match",
          text: "Try a different search word, category, or turn off “In stock only”.",
          action: `<button type="button" class="btn btn-secondary mt-5" data-action="clear-filters">Clear filters</button>`,
        })
      : emptyState({
          title: "No products yet",
          text: "Add your first product to start selling.",
          action: `<button type="button" class="btn btn-primary mt-5" data-action="add">${icon("plus", "size-4")}Add product</button>`,
        });
    return;
  }
  productList.innerHTML = products.map(productCard).join("");
}

/* ---------------- Loading / search ---------------- */

const searchForm = document.querySelector("#search-form");
const clearFiltersBtn = document.querySelector("#clear-filters");

function searchParams() {
  const data = new FormData(searchForm);
  const params = new URLSearchParams();
  const search = data.get("search").trim();
  if (search) params.set("search", search);
  if (data.get("category_id")) params.set("category_id", data.get("category_id"));
  if (data.get("in_stock")) params.set("in_stock", "true");
  return params;
}

function hasFilters() {
  return [...searchParams().keys()].length > 0;
}

let loadRequestId = 0;

async function loadProducts() {
  const requestId = ++loadRequestId; // ignore answers from older, slower requests
  clearFiltersBtn.classList.toggle("hidden", !hasFilters());

  if (currentProducts.length === 0) {
    productList.innerHTML = skeletonCards();
  }
  try {
    const products = await fetchAll("/products", searchParams());
    if (requestId === loadRequestId) showProducts(products);
  } catch (error) {
    if (requestId !== loadRequestId) return;
    productCount.textContent = "Couldn't load products";
    productList.innerHTML = emptyState({
      title: "Couldn't load products",
      text: escapeHtml(error.message),
      action: `<button type="button" class="btn btn-secondary mt-5" data-action="retry">Try again</button>`,
    });
  }
}

// Search as you type (waits until typing pauses for 300ms).
let searchTimer;
searchForm.search.addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(loadProducts, 300);
});
searchForm.category_id.addEventListener("change", loadProducts);
searchForm.in_stock.addEventListener("change", loadProducts);
searchForm.addEventListener("submit", (event) => {
  event.preventDefault();
  loadProducts();
});

function clearFilters() {
  searchForm.reset();
  history.replaceState(null, "", location.pathname);
  loadProducts();
}
clearFiltersBtn.addEventListener("click", clearFilters);

/* ---------------- Categories dropdowns ---------------- */

async function loadCategoryOptions() {
  try {
    const categories = await api("/categories");
    categoriesById = Object.fromEntries(categories.map((c) => [c.category_id, c]));

    const optionsHtml = categories
      .map((c) => `<option value="${c.category_id}">${escapeHtml(c.name)}</option>`)
      .join("");
    searchForm.category_id.innerHTML = `<option value="">All categories</option>` + optionsHtml;
    productForm.category_id.innerHTML = `<option value="">Choose a category</option>` + optionsHtml;
  } catch (error) {
    toast(`Couldn't load categories. ${error.message}`, "error");
  }
}

/* ---------------- Add / edit dialog ---------------- */

const productDialog = document.querySelector("#product-dialog");
const productForm = document.querySelector("#product-form");
const productFormHeading = document.querySelector("#product-form-heading");
const productSubmitBtn = document.querySelector("#product-form-submit");
const productMessage = document.querySelector("#product-message");
const skuHint = document.querySelector("#sku-hint");

function showFormError(text) {
  productMessage.textContent = text;
  productMessage.classList.toggle("hidden", !text);
}

function openProductDialog(product = null) {
  productForm.reset();
  showFormError("");
  productForm.product_id.value = product ? product.product_id : "";
  productForm.sku.disabled = Boolean(product); // SKU can't be changed on update
  skuHint.classList.toggle("hidden", !product);

  if (product) {
    productForm.name.value = product.name;
    productForm.sku.value = product.sku;
    productForm.category_id.value = product.category_id;
    productForm.supplier_id.value = product.supplier_id;
    productForm.unit_price.value = product.unit_price;
    productForm.stock_quantity.value = product.stock_quantity;
    productForm.is_discontinued.checked = product.is_discontinued;
    productFormHeading.textContent = `Edit ${product.name}`;
    productSubmitBtn.textContent = "Save changes";
  } else {
    // Pre-select the category the user is currently filtering by.
    productForm.category_id.value = searchForm.category_id.value;
    productFormHeading.textContent = "Add a product";
    productSubmitBtn.textContent = "Add product";
  }

  productDialog.showModal();
  productForm.name.focus();
}

document.querySelector("#add-product-btn").addEventListener("click", () => openProductDialog());
document.querySelector("#product-form-cancel").addEventListener("click", () => productDialog.close());
document.querySelector("#product-form-close").addEventListener("click", () => productDialog.close());
closeOnBackdrop(productDialog);

productForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(productForm);
  const productId = data.get("product_id");

  const payload = {
    name: data.get("name").trim(),
    category_id: Number(data.get("category_id")),
    supplier_id: Number(data.get("supplier_id")),
    unit_price: data.get("unit_price"),
    stock_quantity: Number(data.get("stock_quantity")),
    is_discontinued: productForm.is_discontinued.checked,
  };
  if (!productId) {
    payload.sku = data.get("sku").trim();
  }

  showFormError("");
  await withLoading(productSubmitBtn, productId ? "Saving…" : "Adding…", async () => {
    try {
      const body = await api(productId ? `/products/${productId}` : "/products", {
        method: productId ? "PATCH" : "POST",
        body: JSON.stringify(payload),
      });
      productDialog.close();
      toast(productId ? `Updated “${body.name}”.` : `Added “${body.name}”.`);
      loadProducts();
    } catch (error) {
      showFormError(`Couldn't save product: ${error.message}`);
    }
  });
});

/* ---------------- Card / empty-state buttons ---------------- */

productList.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  const action = button.dataset.action;

  if (action === "add") return openProductDialog();
  if (action === "clear-filters") return clearFilters();
  if (action === "retry") return loadProducts();

  const productId = Number(button.closest("[data-product-id]").dataset.productId);
  const product = currentProducts.find((p) => p.product_id === productId);
  if (!product) return;

  if (action === "prev-image" || action === "next-image") {
    const card = button.closest("[data-product-id]");
    const step = action === "next-image" ? 1 : -1;
    showImage(card, product, Number(card.dataset.imageIndex) + step);
    return;
  }

  if (action === "edit") {
    openProductDialog(product);
  }

  if (action === "delete") {
    const ok = await confirmDialog({
      title: `Delete “${product.name}”?`,
      message: "It will be hidden from the shop and can't be ordered. Past orders that include it are kept.",
      confirmText: "Delete product",
    });
    if (!ok) return;
    try {
      await api(`/products/${productId}`, { method: "DELETE" });
      toast(`Deleted “${product.name}”.`);
      loadProducts();
    } catch (error) {
      toast(`Couldn't delete product: ${error.message}`, "error");
    }
  }
});

/* ---------------- Boot ---------------- */

async function boot() {
  productList.innerHTML = skeletonCards();
  await loadCategoryOptions();

  // Support links like index.html?category_id=3 (from the Categories page).
  const urlCategory = new URLSearchParams(location.search).get("category_id");
  if (urlCategory) searchForm.category_id.value = urlCategory;

  loadProducts();
}

boot();
