# Sample Bug Reports (Practice Documentation)

*Note: These are sample defect reports formatted to demonstrate clear QA documentation standards. They use hypothetical/demo scenarios and do not contain confidential company data.*

---

## Bug Report 1: Added Bundle Item Not Displayed on UI After Save

- **Bug Title:** [Bundle Module] Newly added product does not appear in the UI list even though it saves in the database
- **Module:** Product Bundles / Inventory
- **Environment:** Staging / Web Application
- **URL:** `https://demo-app.example.com/admin/bundles` *(hypothetical example)*
- **Browser / Device:** Google Chrome (Latest), Windows 10
- **Severity:** High
- **Priority:** High

### Preconditions
1. User is logged in with Admin permissions.
2. At least one active product exists in the catalog.

### Steps to Reproduce
1. Navigate to the **Bundles** module.
2. Click **Create Bundle** and enter a valid bundle name and price.
3. Add an active product to the bundle and click **Save**.
4. Observe the confirmation toast ("Bundle saved successfully").
5. Check the bundle details list on the UI.

### Expected Result
The newly added product should be saved in the database and immediately visible inside the bundle list on the UI.

### Actual Result
A success message appears, and the database record is created, but the product does not display on the UI even after reloading the page.

### Evidence / Additional Comments
- Verified via SQL (`SELECT * FROM bundle_items WHERE bundle_id = <id>`) that the record exists in the database.
- Indicates a frontend rendering or API response mapping issue rather than a database write failure.

---

## Bug Report 2: Server Error (501) Displayed on Product Page Refresh

- **Bug Title:** [Product Page] Browser refresh triggers HTTP 501 server error instead of reloading product details
- **Module:** Product Details
- **Environment:** Beta / Web Application
- **URL:** `https://demo-app.example.com/products/101` *(hypothetical example)*
- **Browser / Device:** Google Chrome (Latest), Windows 10
- **Severity:** High
- **Priority:** High

### Preconditions
1. User is logged in and viewing any product details page.

### Steps to Reproduce
1. Open the Products list and click on any product to open its detail page.
2. Press `F5` or click the browser Refresh button.

### Expected Result
The product details page should reload normally and display the same product information.

### Actual Result
The page fails to load and displays a `501` server error screen with a "Go to Home Page" prompt.

### Evidence / Additional Comments
- Reproducible consistently on page reload.
- Checked Browser DevTools Network tab to confirm the `501` HTTP status code.
