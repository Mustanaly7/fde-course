let allCategories = [];
let productCounts = {};

const categoryList = document.querySelector("#category-list");
const categoryCount = document.querySelector("#category-count");
const categoryFilter = document.querySelector("#category-filter");

/* ---------------- Category tiles ---------------- */

function categoryCard(category) {
  const color = categoryColor(category.category_id);
  const count = productCounts[category.category_id];
  const countText =
    count === undefined ? "" : count === 1 ? "1 product" : `${count} products`;

  return `
    <li>
      <a href="index.html?category_id=${category.category_id}"
         class="group flex items-center gap-4 rounded-2xl border border-stone-200 bg-white p-4 shadow-sm transition hover:-translate-y-0.5 hover:border-emerald-200 hover:shadow-md focus-visible:ring-4 focus-visible:ring-emerald-500/25 focus-visible:outline-none">
        <span class="grid size-12 shrink-0 place-items-center rounded-xl text-xl font-bold ${color.tile}">
          ${escapeHtml(category.name.trim().charAt(0).toUpperCase())}
        </span>
        <span class="min-w-0 flex-1">
          <span class="block truncate font-semibold text-stone-900">${escapeHtml(category.name)}</span>
          <span class="block text-sm text-stone-500">${countText}</span>
        </span>
        <span class="text-stone-300 transition group-hover:translate-x-0.5 group-hover:text-emerald-600">
          ${icon("arrow", "size-5")}
        </span>
      </a>
    </li>
  `;
}

function emptyState(title, text) {
  return `
    <li class="col-span-full flex flex-col items-center rounded-2xl border-2 border-dashed border-stone-200 bg-white px-6 py-14 text-center">
      <span class="grid size-14 place-items-center rounded-full bg-stone-100 text-stone-400">${icon("tag", "size-7")}</span>
      <h3 class="mt-4 text-lg font-semibold text-stone-900">${title}</h3>
      <p class="mt-1 max-w-sm text-sm text-stone-500">${text}</p>
    </li>
  `;
}

function renderCategories() {
  const query = categoryFilter.value.trim().toLowerCase();
  const visible = allCategories.filter((c) => c.name.toLowerCase().includes(query));

  categoryCount.textContent =
    allCategories.length === 1 ? "1 category" : `${allCategories.length} categories`;

  if (allCategories.length === 0) {
    categoryList.innerHTML = emptyState("No categories yet", "Add your first category using the form.");
  } else if (visible.length === 0) {
    categoryList.innerHTML = emptyState("No match", `No category contains “${escapeHtml(query)}”.`);
  } else {
    categoryList.innerHTML = visible.map(categoryCard).join("");
  }
}

function skeletonTiles(count = 6) {
  return `
    <li class="flex items-center gap-4 rounded-2xl border border-stone-200 bg-white p-4">
      <div class="skeleton size-12 rounded-xl"></div>
      <div class="flex-1"><div class="skeleton h-4 w-2/3"></div><div class="skeleton mt-2 h-3 w-1/3"></div></div>
    </li>`.repeat(count);
}

/* ---------------- Loading ---------------- */

async function loadCategories() {
  try {
    allCategories = await api("/categories");
    allCategories.sort((a, b) => a.name.localeCompare(b.name));
    renderCategories();
  } catch (error) {
    categoryCount.textContent = "Couldn't load categories";
    categoryList.innerHTML = emptyState("Couldn't load categories", escapeHtml(error.message));
  }
}

// Product counts are a nice extra: if they fail, the page still works.
async function loadProductCounts() {
  try {
    const products = await fetchAll("/products");
    productCounts = {};
    for (const product of products) {
      productCounts[product.category_id] = (productCounts[product.category_id] || 0) + 1;
    }
    for (const category of allCategories) {
      productCounts[category.category_id] ??= 0;
    }
    renderCategories();
  } catch (error) {
    console.error("Couldn't load product counts.", error);
  }
}

categoryFilter.addEventListener("input", renderCategories);

/* ---------------- Add category ---------------- */

const categoryForm = document.querySelector("#category-form");
const categoryMessage = document.querySelector("#category-message");
const categorySubmit = document.querySelector("#category-submit");

categoryForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const name = new FormData(categoryForm).get("name").trim();
  categoryMessage.classList.add("hidden");

  await withLoading(categorySubmit, "Adding…", async () => {
    try {
      const body = await api("/categories", {
        method: "POST",
        body: JSON.stringify({ name }),
      });
      toast(`Added category “${body.name}”.`);
      categoryForm.reset();
      categoryFilter.value = "";
      await loadCategories();
      loadProductCounts();
    } catch (error) {
      categoryMessage.textContent = `Couldn't add category: ${error.message}`;
      categoryMessage.classList.remove("hidden");
    }
  });
});

/* ---------------- Boot ---------------- */

categoryList.innerHTML = skeletonTiles();
loadCategories().then(loadProductCounts);
