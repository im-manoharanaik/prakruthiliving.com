# Prakruthi Living – Django E-Commerce

A fresh Django 5.2 project scaffold for Prakruthi Living / JM Sustainables.

## Included
- Dynamic homepage and editable site settings
- Product categories, products, images and Django admin
- Customer registration, login and profile
- Session/user shopping cart
- Checkout and customer order history
- Cashfree order creation and server-side payment status verification starter
- Responsive storefront templates and CSS

## 1. Create environment
```powershell
py -3.11 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2. Configure MySQL
Create a database using utf8mb4:
```sql
CREATE DATABASE prakruthi_living CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
Copy `.env.example` to `.env` and enter database credentials and a strong Django secret key.

## 3. Run migrations
```powershell
python manage.py makemigrations core catalog accounts cart orders payments
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000 and http://127.0.0.1:8000/admin/

## 4. Add catalogue content
In Django Admin:
1. Add top-level categories named `Siri Dhanaya` and `Handcrafted Products`.
2. Add subcategories if required.
3. Add products, unique SKU, price, stock and product image.
4. Mark products as Active and Featured.
5. Add a Site Setting record for brand contact information.

The category slugs generated from these names are `siri-dhanaya` and `handcrafted-products`.

## Important production checklist
- Set `DJANGO_DEBUG=False`, a strong secret key and exact allowed hosts.
- Configure HTTPS, secure cookies, email backend and database backups.
- Set Cashfree production credentials only after merchant onboarding and payment testing.
- The included webhook endpoint is a placeholder: implement Cashfree signature verification using the current official Cashfree SDK/documentation before enabling webhooks in production.
- Confirm payment status server-to-server; never trust a browser redirect as proof of payment.
- Configure GST tax classes/rates with your accountant before charging tax. This starter intentionally does not calculate GST.
- Add shipping carrier integration, refund workflow, invoice numbering, privacy/terms/returns pages and monitoring before public launch.
- Review inventory reservation/concurrency and idempotent payment handling before accepting live orders.

## Notes
This is a functional starter codebase, not a certified production deployment. Payment, tax, shipping and legal compliance require business-specific configuration and end-to-end testing.
