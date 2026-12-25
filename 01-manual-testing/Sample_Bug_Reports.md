# Bug Reports - SauceDemo (problem_user)

All defects below were identified during manual exploratory testing on [SauceDemo](https://www.saucedemo.com/) using the `problem_user` test account.

**Screen Recording Proof:** [Watch Bug Evidence Video](https://screenrec.com/share/QKNehYkJ8A)

---

## Bug 1: Incorrect Product Images Displayed Across Inventory Page

- **Module:** Product Catalog / Inventory
- **Environment:** Web (Google Chrome, Windows 11)
- **URL:** `https://www.saucedemo.com/inventory.html`
- **Severity:** High
- **Priority:** High

### Steps to Reproduce
1. Open `https://www.saucedemo.com/`.
2. Log in with username `problem_user` and password `secret_sauce`.
3. Observe the product images on the Products page.

### Expected Result
Each product should display its own matching product image (Backpack, Bike Light, T-Shirt, Fleece Jacket, etc.).

### Actual Result
All 6 products display the same placeholder dog image instead of their actual product photos.

### Evidence
- Visible at `00:00` in the attached [screen recording](https://screenrec.com/share/QKNehYkJ8A).

---

## Bug 2: Clicking "Sauce Labs Backpack" Opens "Sauce Labs Fleece Jacket"

- **Module:** Product Details / Navigation
- **Environment:** Web (Google Chrome, Windows 11)
- **URL:** `https://www.saucedemo.com/inventory.html`
- **Severity:** High
- **Priority:** High

### Steps to Reproduce
1. Log in as `problem_user`.
2. On the Products page, click on **Sauce Labs Backpack** ($29.99).

### Expected Result
The product detail page for **Sauce Labs Backpack** ($29.99) should open.

### Actual Result
The page opens **Sauce Labs Fleece Jacket** ($49.99) instead, showing the wrong product name, description, and price.

### Evidence
- Visible at `00:02 - 00:04` in the attached [screen recording](https://screenrec.com/share/QKNehYkJ8A).

---

## Bug 3: Product Link Redirects to Broken "ITEM NOT FOUND" Page With Invalid Price

- **Module:** Product Details
- **Environment:** Web (Google Chrome, Windows 11)
- **URL:** `https://www.saucedemo.com/inventory.html`
- **Severity:** High
- **Priority:** Medium

### Steps to Reproduce
1. Log in as `problem_user`.
2. Click on the product item from the inventory list to open its detail page.

### Expected Result
A valid product detail page with the correct title, description, and numeric price should load.

### Actual Result
An **ITEM NOT FOUND** page loads with a placeholder phone error message, an invalid price (`$√-1`), and an active **Add to cart** button.

### Evidence
- Visible at `00:32` in the attached [screen recording](https://screenrec.com/share/QKNehYkJ8A).

---

## Bug 4: Checkout Flow Allowed Even When Cart Is Empty

- **Module:** Shopping Cart / Checkout
- **Environment:** Web (Google Chrome, Windows 11)
- **URL:** `https://www.saucedemo.com/cart.html`
- **Severity:** Medium
- **Priority:** High

### Steps to Reproduce
1. Log in as `problem_user` and add **Sauce Labs Backpack** to the cart.
2. Open the Cart page and click **Remove** to empty the cart.
3. Click the **Checkout** button while the cart has 0 items.

### Expected Result
The **Checkout** button should be disabled, or the system should show a validation message stating that the cart is empty.

### Actual Result
The system allows navigation to the **Checkout: Your Information** page even with an empty cart.

### Evidence
- Visible at `00:48 - 00:52` in the attached [screen recording](https://screenrec.com/share/QKNehYkJ8A).
