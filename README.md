# Asopalav (Django)

---
## Table of contents
- Overview
- Tech stack
- Features & screenshots
- Project structure
- Local setup
- Environment variables
- Media & static
- How to run
- How to contribute / take the project
- Push to GitHub (commands)
- Notes (production) & Quick Start


## Overview
Asopalav is a Django-based shopping experience with categories, product browsing, wishlist, cart/checkout, user auth, an optional admin dashboard, and a Home Service flow for curated assistance. The repo excludes local artifacts like SQLite and uploaded media.

## Tech stack
- Backend: Django 5.x
- Frontend: Bootstrap 5, Bootstrap Icons, custom CSS (`static/css/style.css`)
- Images: Pillow
- Config: python-dotenv (loads `.env` locally)


## Features & screenshots
- Login & signup

## Login & signup

```markdown
- **Login**
  - Simple form with username/email and password.
  - Secure server-side authentication with clear error feedback on invalid credentials.
  - CSRF-protected submissions and session-based login using Django’s auth system.
  - Redirects users after successful login to the appropriate landing page (e.g., home). Staff users are redirected to the Admin Dashboard.

- **Signup**
  - Minimal registration form collecting required fields (e.g., username, email, password).
  - Server-side validation for required fields, unique username/email, and password rules.
  - Clear inline errors and success messaging on submission.
  - Creates a user account and readies it for standard login via the same auth flow.

- **UX & safety**
  - Consistent styling with the rest of the site; mobile-friendly forms.
  - Graceful handling of common states (already logged in, invalid input, etc.).
  - Uses Django’s built-in auth and CSRF protections for secure handling of credentials.
```
## Signup Page
![Signup Page](docs/images/Asopalav_Signup.png)

## Login Page
![Login Page](docs/images/Asopalav_Login.png)


- Landing sections and Categories navigation

## Landing sections and Categories navigation

```markdown
- **Landing sections (Home)**
  - Hero banner with clear value prop and primary CTA to start shopping or explore categories.
  - Featured collections/products section to highlight new arrivals, bestsellers, or offers.
  - Trust signals (badges, delivery info, support) to build confidence.
  - Responsive layout and fast-loading assets for a smooth first impression.
  - Deep links from buttons/cards route users directly to relevant category or product lists.

- **Categories navigation**
  - Prominent categories bar that surfaces top-level categories for quick discovery.
  - Consistent, sticky placement so users can jump categories from anywhere on the page.
  - Category pages list products with sorting and filtering (where applicable) for faster narrowing.
  - SEO-friendly navigation structure for better indexing of category pages.
  - Mobile-optimized behavior (tap targets, wrap/scroll) for easy one-handed browsing.
  - Clear empty-state and feedback patterns when a category has no products or filters remove all results.
```
## Home Page
![Home Page](docs/images/Asopalav_HomePage.png)

## Categories
![Categories](docs/images/Asopalav_CategoryPage.png)


- Product listing and detail pages

## Product listing and detail pages

```markdown
- **Product listing**
  - Grid layout with responsive cards showing image, name, price, and rating.
  - Sorting by price, popularity, or newest; optional pagination/infinite scroll.
  - Filtering by category, price range, availability, and other attributes (where applicable).
  - Quick actions: add to cart, add to wishlist, and view details.
  - Visual cues: discount badges, out-of-stock labels, and “New” tags.
  - Fast image loading with proper sizing; graceful empty states when no results match filters.

- **Product detail**
  - Image gallery with multiple photos; optional zoom/lightbox.
  - Core info: title, price (with discount breakdown), stock status, SKU.
  - Variant selection (size, color, etc.) with dynamic price/stock updates.
  - Quantity selector and clear CTAs (Add to Cart, Add to Wishlist).
  - Detailed description, specs, and care/instructions sections.
  - Reviews/ratings summary with user feedback (if enabled).
  - Related/recommended products to encourage discovery.
  - SEO-friendly metadata and breadcrumbs for navigation and indexing.
```
## Product Page
![Product Page](docs/images/Asopalav_ProductPage1.png)

- Search suggestions (AJAX) on the home page

## Search suggestions (AJAX) on the home page

```markdown
- **Live suggestions while typing**
  - As users type in the home page search input, a lightweight AJAX request fetches matching items.
  - Suggestions appear in a dropdown beneath the input for quick discovery.

- **Relevant matches**
  - Returns closely matching product or category names to speed up navigation.
  - Clicking a suggestion routes the user to the relevant product, category, or consolidated results page.

- **User experience**
  - Clear “no results” state when nothing matches.
  - Fast responses and minimal page reloads for a smooth flow.
  - Works well on both desktop and mobile layouts.

- **Behavior and safety**
  - Handles empty/short queries gracefully (no unnecessary requests).
  - Server-side filtering prevents exposing unnecessary data and ensures consistency with catalog.
``` 

- Wishlist

## Wishlist

```markdown
- **Add to wishlist**
  - One-click action from product cards and detail pages to save items for later.
  - Prevents duplicates; updating an existing item is idempotent.

- **Manage saved items**
  - View a dedicated Wishlist page with product image, title, price, and stock status.
  - Quick actions: move to cart, remove item, or view product details.
  - Shows “Out of stock” and price-change indicators when applicable.

- **User-scoped & secure**
  - Wishlist is tied to the logged-in user; requires authentication.
  - Server-side checks ensure only the owner can view or modify their wishlist.

- **UX details**
  - Clear empty state with a prompt to continue shopping.
  - Fast interactions with minimal page reloads and consistent feedback messages.
```
## Wishlist Page
![Wishlist Page](docs/images/Asopalav_Wishlist.png)


- Cart and checkout

## Cart and checkout

```markdown
- **Cart**
  - Add products from listings or detail pages with chosen quantity/variant (where applicable).
  - View a cart page showing item image, name, price, quantity, and subtotal per line.
  - Update quantities or remove items with instant recalculation of totals.
  - Shows clear subtotal and total; handles out-of-stock or unavailable items gracefully.
  - Cart is tied to the user session/account to preserve items between visits.

- **Checkout**
  - Guided flow to confirm shipping/contact details and review the order.
  - Validates availability and pricing at checkout to avoid stale data.
  - Clear summary: items, quantities, prices, and total before placing the order.
  - Creates an order record and returns a confirmation page upon success.
  - Requires authentication to complete checkout for order history and tracking.
```
## Cart Page
![Cart Page](docs/images/Asopalav_Cart.png)

## Payment Page
![Payment Page](docs/images/Asopalav_Payment.png)

- Orders and history

## Orders and history

```markdown
- **Order placement**
  - Captures a snapshot of items, quantities, prices, and user details at checkout.
  - Generates a unique order ID and confirmation screen upon success.

- **Order status tracking**
  - Orders move through clear states (e.g., Pending → Processing → Shipped → Delivered/Cancelled).
  - Users can view current status and last update timestamps.

- **Purchase history**
  - Dedicated page showing a chronological list of past orders with totals and dates.
  - Click into any order to see detailed line items, prices, and delivery info.

- **Order details**
  - Displays itemized breakdown, shipping address/contact, and payment summary.
  - Shows stock/price at the time of purchase to preserve historical accuracy.

- **Actions and receipts**
  - Download/print order summary or invoice (where enabled).
  - Reorder shortcuts or add items back to cart for convenience.

- **Security**
  - Requires authentication; users only see their own orders.
  - Server-side validation ensures data integrity and prevents tampering.
```

- Profile

## Profile

```markdown
- **Account overview**
  - Shows user info (name/username, email) and a quick summary of recent activity.
  - Central hub to navigate wishlist, cart, and purchase history.

- **Order history**
  - Lists past orders with ID, total, status, and date.
  - Drill down to see line items and pricing captured at purchase time.

- **Account options**
  - Quick links to Profile, Wishlist, Shopping Bag, Purchase History, and Logout.
  - Streamlined access for common actions (view details, continue shopping).

- **Security**
  - Requires authentication; users only see and manage their own data.
  - CSRF-protected actions and server-side checks for safety.

- **UX**
  - Clean, responsive layout with clear empty states when no data is available.
  - Consistent styling and navigation with the rest of the site.
```
## Profile Page
![Profile Page](docs/images/Asopalav_Profile.png)

- Admin dashboard (for staff)

## Admin dashboard (for staff)

```markdown
- **Access control**
  - Staff-only area protected by authentication and permissions.
  - Admins are redirected to the dashboard as their default landing page.

- **Overview & insights**
  - High-level snapshot of key metrics (orders, users, products) to monitor activity.
  - Quick links to common admin tasks.

- **Catalog management**
  - Create/edit categories and products, manage stock, prices, and images.
  - Toggle visibility/availability and maintain clean product data.

- **Order operations**
  - View and update order status (e.g., Pending → Processing → Shipped).
  - Inspect order details, totals, and timestamps for support and fulfillment.

- **Users & roles**
  - View user accounts; restrict sensitive actions to staff/superusers.
  - Maintain data accuracy with server-side validation.

- **UX & safety**
  - Clean, responsive layout for desktop and tablet workflows.
  - CSRF protection, permission checks, and audit-friendly changes.
  - Admin navbar hides customer-only links (e.g., Services, Wishlist) for a focused workspace.
```
## Admin Dashboard
![Admin Dashboard](docs/images/Asopalav_AdminDashboard.png)

## Add Category Page
![Add Category Page](docs/images/Asopalav_AddCategory.png)

## Add Product Page
![Add Product Page](docs/images/Asopalav_AddProduct.png)

## Remove Category Page
![Remove Category Page](docs/images/Asopalav_RemoveCategory.png)

- Home Service flow (request, selection, summary)

## Home Service flow (request, selection, summary)

```markdown
- **Request**
  - Simple form to collect user details (name, contact, address, preferred time, notes).
  - Validates inputs and creates a request session to start the guided flow.
  - Clean, distraction-free UI (no search/sub-nav) to keep users focused.

- **Category & product selection**
  - Browse curated service categories relevant to home assistance.
  - Select one or more recommended products/services needed for the visit.
  - Clear feedback for selections; handles stock/availability gracefully.

- **Summary**
  - Review all entered details and selected items before submission.
  - Shows estimated totals (where applicable) and allows editing any step.
  - One-click confirm to lock in the request.

- **Scheduling & confirmation**
  - Preferred time/date captured; conflicts or invalid slots are flagged early.
  - Confirmation screen with a unique request reference and next steps.

- **User experience & safety**
  - Responsive flow with server-side validation at each step.
  - Minimal page reloads; consistent messaging for errors and empty states.
  - Authenticated context ties the request to the user for later tracking.
```
## Home Service Page
![Home Service Page](docs/images/Asopalav_HomeService.png)

## Selected Product Page
![Selected Product Page](docs/images/Asopalav_SelectedProduct.png)



```

## Project structure
```
Asopalav/
├─ Asopalav/                # Project settings, URLs, WSGI/ASGI
│  ├─ settings.py
│  ├─ urls.py
├─ asopalavapp/             # Main app (models, views, urls, templates)
│  ├─ migrations/
│  ├─ templates/
│  │  └─ asopalavapp/
│  │     ├─ home.html
│  │     ├─ login.html
│  │     ├─ signup.html
│  │     ├─ product_list.html, product_detail.html
│  │     ├─ wishlist.html, cart.html, checkout.html
│  │     ├─ admin_dashboard.html, profile.html, purchase_history.html
│  │     └─ home_service_*.html
│  ├─ models.py
│  ├─ views.py
│  ├─ urls.py
├─ static/
│  ├─ css/style.css
│  └─ images/               # MEDIA_ROOT (gitignored)
├─ manage.py
├─ requirements.txt
├─ .env.example             # Template for local env
└─ .gitignore
```

## Local setup (Windows PowerShell)
1) Create and activate a virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
2) Install dependencies
```powershell
pip install -r requirements.txt
```
3) Create your `.env` from the template and set values
```powershell
Copy-Item .env.example .env
```
- DJANGO_SECRET_KEY: set a strong random string
- DJANGO_DEBUG: True for local
- DJANGO_ALLOWED_HOSTS: e.g. localhost,127.0.0.1

4) Apply migrations and create a superuser
```powershell
python manage.py migrate
python manage.py createsuperuser
```
5) Run the server
```powershell
python manage.py runserver
```

## How to run (summary)
- Ensure venv is active and `.env` exists
- `python manage.py migrate`
- `python manage.py runserver`
- Open http://127.0.0.1:8000/


## How to contribute / take the project
- Fork the repo or clone it locally.
- Follow Local setup above.
- Use a new branch for features/fixes, open a PR if collaborating.

## Push to GitHub (commands)
Create a new GitHub repository first (empty). Then run in the project root (PowerShell):
```powershell
git init
git add .
git commit -m "Initial commit: Asopalav Django app"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```
Already initialized and want to change the remote?
```powershell
git remote set-url origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## Notes (production)
- Do not commit your real `.env` or `db.sqlite3` (both are gitignored).
- For production, set `DEBUG=False`, set a real `DJANGO_SECRET_KEY`, and configure `ALLOWED_HOSTS`.

A Django project. This repo excludes local artifacts like the SQLite DB and media uploads.

## Quick start

1. Create and activate a virtual environment (recommended)
2. Install deps:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` from the template:
   ```bash
   copy .env.example .env   # Windows PowerShell: cp .env.example .env
   ```
   - Set `DJANGO_SECRET_KEY`
   - Optionally set `DJANGO_ALLOWED_HOSTS`
4. Run migrations and start server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

## Environment variables
- `DJANGO_SECRET_KEY` (required in production)
- `DJANGO_DEBUG` (default True)
- `DJANGO_ALLOWED_HOSTS` (comma-separated)

## Media & static
- Static files served from `static/`
- User-uploaded media is saved to `static/images/` and is gitignored

## Commit & push
Create a new GitHub repo, then run (PowerShell):
```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```
