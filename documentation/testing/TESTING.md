# Testing – The Little Desk Co.

## 1. Testing Methodology

Testing was conducted incrementally throughout development, with individual features tested before progressing to subsequent user stories.

The following testing approaches were used:

- Manual functional testing
- User acceptance testing against Agile user stories
- Database and CRUD testing
- Authentication and authorisation testing
- Payment and checkout testing
- Responsive design testing
- Accessibility testing
- HTML, CSS and Python validation
- Production deployment testing
- Regression testing following bug fixes

Testing was undertaken in GitHub Codespaces and within the deployed Heroku application.

Stripe payments were tested exclusively using sandbox credentials and test card details. No real financial transactions were processed.

## 2. Functional Testing

### Homepage and Product Catalogue

| Test | Expected Result | Result |
|---|---|---|
| Open homepage | Homepage loads with branding and navigation | Pass |
| Browse categories | Relevant products are displayed | Pass |
| View product catalogue | Available products are displayed | Pass |
| Open product details | Correct product information and price appear | Pass |
| Product images | Corresponding product images load correctly | Pass |
| Category images | Images represent the relevant category | Pass |
| Mobile navigation | Navigation expands and collapses correctly | Pass |
| Continue shopping | Customer returns to the catalogue | Pass |

### User Authentication

| Test | Expected Result | Result |
|---|---|---|
| Register with valid details | Account is created | Pass |
| Duplicate username | Registration is rejected | Pass |
| Duplicate email | Registration is rejected | Pass |
| Password mismatch | Validation message appears | Pass |
| Invalid login credentials | Login is unsuccessful | Pass |
| Valid login credentials | Customer is authenticated | Pass |
| Logout | Customer session ends | Pass |
| Authentication navigation | Navigation reflects login status | Pass |
| Mobile authentication | Forms remain usable on mobile | Pass |

#### Final pass-criteria review – anonymous-only authentication pages

The original registration view already redirected authenticated customers to the homepage. Direct access to /accounts/login/ while signed in initially rendered the login form again. To satisfy handbook criterion 4.2, redirect_authenticated_user=True was added to the Django LoginView in accounts/urls.py.

| Test | Expected result | Result (development retest) |
|---|---|---|
| Authenticated customer opens /accounts/login/ | Redirect away from login form | Pass |
| Authenticated customer opens /accounts/register/ | Redirect away from registration form | Pass |
| Anonymous visitor opens login | Login form remains accessible | Pass |
| Anonymous visitor opens registration | Registration form remains accessible | Pass |

This supplementary test set is separate from the original authentication test count. The fixed version still requires redeployment and a final production check.

### Shopping Basket

| Test | Expected Result | Result |
|---|---|---|
| Add product | Product appears in basket | Pass |
| Update quantity | Quantity and subtotal are recalculated | Pass |
| Remove product | Product is removed from basket | Pass |
| Basket total | Total reflects selected products and quantities | Pass |
| Empty basket | Appropriate message is displayed | Pass |
| Proceed to checkout | Customer reaches checkout | Pass |
| Cancel payment | Basket contents are preserved | Pass |

## 3. Checkout and Payment Testing

Stripe Checkout was implemented to provide a hosted payment interface without collecting card details directly through the application.

A total of 17 manual checkout tests were completed successfully during development.

| Test | Expected Result | Result |
|---|---|---|
| Valid delivery details | Checkout can proceed | Pass |
| Required fields omitted | Form validation prevents submission | Pass |
| Order total | Correct basket total is displayed | Pass |
| Stripe redirect | Customer reaches Stripe Checkout | Pass |
| Successful test payment | Payment is accepted | Pass |
| Confirmation page | Order confirmation appears | Pass |
| Database order record | Order and associated items are stored | Pass |
| Payment status | Successful order is marked as paid | Pass |
| Basket clearance | Purchased items are removed | Pass |
| Confirmation refresh | Basket is not deducted repeatedly | Pass |
| Cancelled payment | Customer returns to their basket | Pass |
| Declined payment | Payment is not confirmed | Pass |
| Guest checkout | Unregistered customer can purchase | Pass |
| Registered checkout | Authenticated customer can purchase | Pass |
| Empty basket protection | Checkout cannot proceed | Pass |
| Mobile checkout | Forms remain usable | Pass |

The complete successful payment journey was also tested following deployment to Heroku.

### Payment Security

- Stripe secret credentials are stored in environment variables.
- Payment totals are calculated on the server.
- Payment confirmation is verified against the Stripe Checkout session.
- The amount, currency and order reference are checked before marking an order as paid.
- Card details are handled by Stripe rather than stored in the application database.

### Payment Limitations

Payment confirmation currently depends on the customer returning to the confirmation page after completing Stripe Checkout.

A signed Stripe webhook has not been implemented. Consequently, an order may remain pending if a customer completes payment but closes their browser before returning to the website.

Cancelled, declined and abandoned checkout attempts may also remain as pending orders.

Webhook-based payment reconciliation would be a priority before operating the application as a real commercial store.

## 4. Custom Model and CRUD Testing

### DeskBoard

DeskBoard allows authenticated customers to create and manage personalised stationery collections.

| Test | Expected Result | Result |
|---|---|---|
| Create DeskBoard | New database record is created | Pass |
| View DeskBoard list | Customer's boards are displayed | Pass |
| View DeskBoard details | Saved products and information appear | Pass |
| Edit board name | Updated name is displayed | Pass |
| Edit description | Updated description is saved | Pass |
| Change selected products | Board contents are updated | Pass |
| Delete DeskBoard | Record is removed following confirmation | Pass |
| Cancel deletion | Original record remains | Pass |
| Required field validation | Invalid submissions are rejected | Pass |
| Optional description | Board can be saved without description | Pass |
| Unauthenticated access | Visitor is redirected to login | Pass |
| Another customer's board | Unauthorised access is prevented | Pass |
| Unauthorised editing | Another customer's record cannot be edited | Pass |
| Unauthorised deletion | Another customer's record cannot be deleted | Pass |
| Mobile usability | Forms and board layouts remain usable | Pass |

A total of 26 DeskBoard-related model, administration, CRUD and ownership checks were completed successfully.

### ProductReview

ProductReview allows authenticated customers to provide a rating and written feedback.

| Test | Expected Result | Result |
|---|---|---|
| Submit valid review | Review is saved and displayed | Pass |
| Select rating | Rating is associated with the review | Pass |
| Edit review | Updated review is displayed | Pass |
| Delete review | Review is removed from the database | Pass |
| Cancel deletion | Review remains available | Pass |
| Duplicate review | Duplicate submission is prevented | Pass |
| Rating below permitted range | Invalid rating is rejected | Pass |
| Rating above permitted range | Invalid rating is rejected | Pass |
| Multiple customer ratings | Average rating is calculated correctly | Pass |
| Review display | Reviews appear on relevant product pages | Pass |
| Mobile usability | Review forms remain usable | Pass |

Review editing and deletion views require authentication and filter records by the authenticated user.

A total of 21 model, administration and frontend review checks were reported as passed.

### NewsletterSubscriber

NewsletterSubscriber stores email addresses submitted through the frontend newsletter form.

| Test | Expected Result | Result |
|---|---|---|
| Valid email | Subscription is saved | Pass |
| Empty email | Submission is rejected | Pass |
| Invalid email | Validation prevents subscription | Pass |
| Duplicate email | Duplicate subscription is prevented | Pass |
| Email case variation | Duplicate is detected regardless of case | Pass |
| Guest subscription | Visitor can subscribe | Pass |
| Registered customer subscription | Authenticated customer can subscribe | Pass |
| Direct GET request to subscription endpoint | Unsupported method is rejected | Pass |
| Django administration | Subscriber records are accessible | Pass |
| Mobile newsletter form | Form remains usable | Pass |

A total of 20 newsletter model, administration and frontend checks were completed successfully.

The feature collects subscriptions but does not currently send marketing campaigns.

## 5. Administrative Testing

| Test | Expected Result | Result |
|---|---|---|
| Administrator login | Authorised administrator can access Django admin | Pass |
| Create product | Product is stored in the database | Pass |
| Update product | Changes are saved and reflected in the shop | Pass |
| Delete temporary product | Product is removed | Pass |
| View customer orders | Order records and payment status are accessible | Pass |
| Guest access to admin | Unauthorised access is prevented | Pass |
| Ordinary customer access to admin | Administrative access is restricted | Pass |

Administrative functionality was also successfully verified in the deployed application.

## 6. Contact and Digital Marketing

### Contact Us Page

11 manual checks were completed successfully, covering:

- Navigation to the Contact Us page.
- Customer support information.
- Order enquiry guidance.
- Delivery and returns information.
- Email link functionality.
- Responsive layout.
- Readability and consistency with the website branding.

### Footer

18 manual checks were completed successfully, covering:

- Customer support navigation.
- Shop navigation.
- External social media links.
- Appropriate rel attributes.
- Footer responsiveness.
- Readability and branding consistency.

The customer support email and Facebook business page are illustrative elements of the proposed business model.

## 7. Responsive Design and Accessibility

The website was tested using browser developer tools at representative mobile, tablet and desktop viewport widths.

| Device | Viewport Width |
|---|---|
| Mobile | 375px |
| Tablet | 768px |
| Desktop | 1440px |

Testing covered the homepage, product catalogue, product details, authentication pages, shopping basket, checkout, DeskBoards, reviews and contact functionality.

| Testing Area | Checks Passed |
|---|---:|
| Responsive design | 33/33 |
| Image accessibility | 15/15 |
| Form accessibility | 13/13 |
| Readability and navigation | 15/15 |
| Total | 76/76 |

### Image Accessibility

Descriptive alternative text was added to homepage and category imagery.

An image_alt field was introduced to the Product model so that descriptive alternative text could be stored independently of product names and reused throughout the application.

Product alternative text was verified across:

- Product catalogue
- Product detail pages
- Shopping basket
- DeskBoard detail pages

All eight product image descriptions were included in the catalogue fixture to ensure consistency between development and production databases.

### Form Accessibility

Forms were reviewed to ensure that controls had descriptive labels and appropriate input types.

Django-generated labels were inspected alongside manually implemented quantity and newsletter inputs.

Validation also included the presentation of required fields, error messages and checkbox groups.

### Accessibility Scope

These checks demonstrate targeted manual accessibility testing. They do not constitute a comprehensive WCAG compliance audit.

## 8. Search Engine Optimisation and Error Handling

| Test | Expected Result | Result |
|---|---|---|
| Meta description | HTML contains descriptive metadata | Pass |
| Page titles | Titles identify the relevant page | Pass |
| robots.txt | File is accessible | Pass |
| Private URL exclusions | Administrative and customer routes are excluded | Pass |
| Sitemap reference | robots.txt references the correct sitemap | Pass |
| sitemap.xml | Valid XML document is displayed | Pass |
| Public pages | Homepage, catalogue and contact URLs appear | Pass |
| Product URLs | All eight available products appear | Pass |
| Production domain | Sitemap uses the deployed domain | Pass |
| External link attributes | Appropriate rel attributes are present | Pass |
| Invalid URL | Custom 404 page is displayed | Pass |
| HTTP response status | Invalid URL returns HTTP 404 | Pass |
| Error page navigation | Customer can return to the website | Pass |

Detailed manual checks included:

- 11 successful sitemap tests.
- 12 successful custom 404 tests.

The robots.txt file, sitemap.xml and custom 404 page were also verified following deployment.

## 9. Code Validation

### Validator Availability

During development, the online W3C validation services were unavailable following a reported security incident.

Rather than omit validation, locally executed alternative tools were used.

The incident report can be found at:

https://status.w3.org/incidents/rldclvrkyfxb

### Python Validation

Python code was checked using Flake8 with a maximum line length of 79 characters.

Django-generated migrations and Python cache directories were excluded.

| Stage | Result |
|---|---|
| Initial validation | 51 findings |
| Following corrections | Zero findings |
| Django system check | No issues |
| Migration consistency check | No changes detected |
| Git whitespace check | No issues |

Corrections included:

- Removing unused imports from empty Django-generated modules.
- Adding missing end-of-file newlines.
- Removing unnecessary whitespace.
- Correcting blank-line spacing.
- Splitting long lines without changing their behaviour.

Evidence:

- [Initial Python validation](python-validation-before.txt)
- [Final Python validation](python-validation-after.txt)

### HTML Validation

Rendered HTML was validated using the locally installed Nu HTML Checker, version 26.12.22.

Rendered pages were checked rather than validating Django template syntax directly.

#### Public Pages

11 public pages were retrieved from the deployed application:

- Homepage
- Product catalogue
- Contact page
- Eight individual product pages

All 11 pages passed with zero validation findings.

[Public page validation evidence](html-public-pages.txt)

#### Additional Application Pages

17 additional scenarios were validated using Django's test client and an isolated temporary SQLite database.

These included:

- Registration and login.
- Filtered product catalogue.
- Empty and populated baskets.
- Checkout and order confirmation.
- DeskBoard list, detail, creation, editing and deletion confirmation.
- Review creation, editing and deletion confirmation.
- Product details containing reviews.
- Custom 404 page.

The order confirmation scenario used a mocked successful Stripe session rather than initiating a financial transaction.

Initial findings identified invalid HTML generated by form.as_p in registration and DeskBoard forms.

The affected templates were changed to use form.as_div, allowing help text and grouped checkbox controls to be rendered using appropriate HTML structures.

All 17 scenarios subsequently passed without validation findings.

The temporary testing database was removed after validation.

Evidence:

- [Initial additional page validation](html-additional-pages-before.txt)
- [Final additional page validation](html-additional-pages.txt)

In total, 28 rendered page scenarios passed across the development and production testing environments.

### CSS Validation

The custom stylesheet was checked using Stylelint 18.3.0 with stylelint-config-standard.

| Stage | Findings |
|---|---:|
| Initial validation | 49 |
| Following automatic formatting corrections | 18 |
| Final validation | 0 outstanding |

Corrections included:

- Standardising hexadecimal colour notation.
- Modernising media query notation.
- Standardising colour functions.
- Removing duplicated selectors.
- Improving selector organisation.
- Correcting unnecessary whitespace.

Eight narrowly scoped lint exceptions were retained where appropriate.

One exception accommodates Django's automatically generated id_products widget identifier. The remaining exceptions relate to specificity warnings between independent website components.

Each exception is documented within the stylesheet.

The final validation was run with unnecessary rule-disable reporting enabled.

Evidence:

- [Initial CSS validation](css-validation-before.txt)
- [Final CSS validation](css-validation-after.txt)

Stylelint checks the stylesheet against the configured syntax and style rules. It was used as an alternative to the unavailable online W3C CSS Validator.

## 10. Security Testing

Sensitive credentials are stored in environment variables rather than committed within the application source code.

| Check | Result |
|---|---|
| .env excluded from Git | Pass |
| Local SQLite database excluded from Git | Pass |
| Virtual environment excluded from Git | Pass |
| Generated staticfiles directory excluded from Git | Pass |
| Sensitive local configuration files not tracked | Pass |
| Relevant sensitive file history checked | Pass |
| Targeted search for Stripe secret keys | No matches found |

[Credential audit evidence](credential-audit.txt)

The credential audit represents targeted repository checks rather than a comprehensive penetration test.

### Production Security

The deployed application was verified to use:

- DEBUG set to False.
- PostgreSQL.
- Environment-based configuration.
- Secure session cookies.
- Secure CSRF cookies.
- HTTPS redirect configuration.

Django's deployment check identified two advisory HSTS warnings relating to subdomains and browser preloading.

These settings were not enabled because the application is hosted on a Heroku-managed domain and does not require an HSTS preload commitment for this educational deployment.

## 11. Identified Bugs and Resolutions

| Issue | Cause | Resolution | Retest |
|---|---|---|---|
| Virtual environment creation failed | Python 3.12 venv support was missing | Installed the required venv package | Pass |
| Django import error | Virtual environment was inactive | Reactivated the virtual environment | Pass |
| Stripe payment could not start | Deprecated payment method parameter | Updated Stripe Checkout configuration | Pass |
| Payment redirected to localhost | Incorrect checkout redirect domain | Introduced environment-based SITE_URL | Pass |
| Basket submission returned HTTP 403 | Development origin mismatch | Corrected trusted origin configuration | Pass |
| Contact page failed system check | Incorrect Python indentation | Corrected function indentation | Pass |
| Sitemap contained localhost addresses | Incorrect domain selection | Used configured website domain | Pass |
| Production catalogue was empty | Production database had not been seeded | Loaded the catalogue fixture | Pass |
| Product alternative text was insufficient | Product names used as image descriptions | Added image_alt field and updated templates | Pass |
| Python validation findings | Formatting and unused imports | Corrected Flake8 findings | Pass |
| Invalid registration markup | Password help text nested in inappropriate elements | Replaced form.as_p with form.as_div | Pass |
| Invalid DeskBoard markup | Checkbox groups nested within paragraphs | Replaced form.as_p with form.as_div | Pass |
| Duplicate CSS rules | Styles accumulated during incremental development | Consolidated duplicate selectors | Pass |
| Authenticated user could access login form | LoginView did not redirect authenticated users by default | Set redirect_authenticated_user=True in accounts/urls.py | Pass (development) |

### Development and Deployment Challenges

Access to the original Heroku account was temporarily unavailable because of an authentication issue. Deployment was completed using a new Heroku account.

The unavailability of the online W3C validators was addressed through locally executed alternative validation tools.

## 12. Production Deployment Testing

Live application:

https://little-desk-co-c0839e3bcaa4.herokuapp.com/

The application was successfully deployed to Heroku using PostgreSQL, Gunicorn and WhiteNoise.

| Test | Result |
|---|---|
| Application deploys successfully | Pass |
| Database migrations complete | Pass |
| Catalogue fixture loads | Pass |
| All eight products appear | Pass |
| Product imagery loads | Pass |
| Registration | Pass |
| Login | Pass |
| DeskBoard functionality | Pass |
| Review functionality | Pass |
| Newsletter subscriptions | Pass |
| Django administration | Pass |
| Stripe test checkout | Pass |
| Order confirmation | Pass |
| robots.txt | Pass |
| sitemap.xml | Pass |
| Custom 404 page | Pass |
| DEBUG is False | Pass |
| PostgreSQL database confirmed | Pass |
| Secure cookie settings confirmed | Pass |
| HTTPS redirect setting confirmed | Pass |

These results relate to the initial successful production deployment. Following the subsequent HTML and CSS corrections, a final production regression check is required.

## 13. Known Limitations and Future Improvements

The Little Desk Co. is an educational e-commerce application rather than an operational retail business.

Potential future improvements include:

- Signed Stripe webhook implementation.
- Automated reconciliation of pending payment records.
- Order confirmation emails.
- Customer order history.
- Password reset functionality.
- Automated newsletter campaigns and unsubscribe management.
- Inventory quantity management.
- Expanded automated test coverage.
- Comprehensive accessibility and security auditing.

Product imagery and branding were created for the purposes of this project.

Social media links and customer support information represent the proposed marketing and customer support strategy.

## 14. Final Regression Testing

The initial production deployment passed the checks in section 12. HTML/CSS corrections and an authentication fix were made subsequently. The updated branch requires a final deployment and regression check to demonstrate that the live version matches development.

The following final checklist must be completed on the updated release. Results are left pending until tested; earlier successful tests remain recorded above.

| Check | Expected result | Final result |
|---|---|---|
| Live release matches latest GitHub main commit | Heroku release succeeds and current changes are visible | Pass |
| Homepage, categories, catalogue, images and mobile navigation | Pages render correctly; links and imagery work | Pass |
| Login and registration while anonymous | Forms display; valid account registration/login works | Pass |
| Direct login and registration URLs while authenticated | Both redirect away from the forms | Pass |
| Logout and restricted DeskBoard access | Logout works; anonymous visitors are redirected to login | Pass |
| DeskBoard create, view, edit and delete | Labelled form, checkbox choices and ownership restrictions work | Pass |
| Product review management | Own review can be created, edited and deleted; other users cannot alter it | Pass |
| Basket add/update/remove and payment | Correct totals; successful Stripe test purchase, order confirmation and paid admin record | Pass |
| Stripe cancellation | Customer receives feedback and basket is retained | Pass |
| Newsletter and contact/footer links | Valid submission, duplicate handling and internal links work | Pass |
| Sitemap, robots and 404 | Correct deployed domain and status; invalid URL shows branded 404 | Pass |
| Final source and internal link review | No stale commented-out code blocks or broken internal navigation found | Pass |
| Production configuration | DEBUG=False, PostgreSQL, secure cookies and HTTPS redirect configuration | Pass |

The final release checks supplement the existing comprehensive manual testing and validation evidence. No actual payments or customer details should be used.

### Final Deployment Outcome

The updated application was successfully redeployed to Heroku
on 31 December 2026 using GitHub commit 64c5488.

Final regression testing was conducted against the deployed
application following the HTML, CSS, documentation and
authentication improvements.