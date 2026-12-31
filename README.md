# The Little Desk Co.

*Little things for brighter workdays.*

![The Little Desk Co. Logo](static/images/logo-readme.png)

The Little Desk Co. is a full-stack business-to-consumer (B2C) e-commerce application specialising in thoughtfully chosen stationery, notebooks, planners, writing instruments and desk accessories.

The website has been designed to provide customers with a simple, welcoming and intuitive online shopping experience, combining functional stationery with a minimalist visual identity.

Developed using Python, Django, HTML, CSS, Bootstrap and Stripe, the application allows customers to browse products, manage a shopping basket, complete test purchases, create personalised stationery collections, leave product reviews and subscribe to a newsletter.

The project was developed as part of the Code Institute Full Stack Software Development programme.

**GitHub Repository:**
https://github.com/PaulinaD-CodeIns/little-desk-co

**Live application:**
https://little-desk-co-c0839e3bcaa4.herokuapp.com/

## Table of Contents

- [UX](#ux)
- [Agile Development](#agile-development)
- [E-commerce Business Model](#e-commerce-business-model)
- [Digital Marketing Strategy](#digital-marketing-strategy)
- [Database Design](#database-design)
- [Technologies Used](#technologies-used)
- [Project Evolution & Migration](#project-evolution--migration)
- [Security](#security)
- [Testing](#testing)
- [Deployment](#deployment)
- [Assessment Criteria Mapping](#assessment-criteria-mapping)
- [Future Enhancements](#future-enhancements)
- [Credits](#credits)
- [Contact](#contact)

## UX

The Little Desk Co. has been designed around simplicity, functionality and visual consistency.

The website aims to create a calm and welcoming shopping environment through a neutral colour palette, carefully selected typography, consistent navigation and product-focused imagery.

The user experience prioritises straightforward navigation, clear product information, accessible functionality and an uncomplicated purchasing process.

### Target Users

- Students seeking practical and aesthetically pleasing stationery.
- Office professionals looking to organise their working environment.
- Remote workers creating comfortable and productive home offices.
- Stationery enthusiasts interested in minimalist designs.
- Customers purchasing thoughtful and affordable gifts.

### User Needs Addressed

- Easily browse and discover stationery products.
- Filter products according to relevant categories.
- Access clear product descriptions, imagery and pricing.
- Add, update and remove products from a shopping basket.
- Complete purchases through a secure payment process.
- Receive clear order confirmation.
- Create and manage personalised stationery collections.
- Read and contribute product reviews.
- Subscribe to future product updates and promotions.
- Access customer support and order enquiry information.
- Navigate the website across different screen sizes.

### Design and Branding

The Little Desk Co. branding was developed to reflect organisation, creativity and everyday productivity.

The visual identity combines natural colours, elegant typography and minimalist product photography to create a consistent shopping experience.

The brand's tagline, "Little things for brighter workdays", reflects the business concept of improving everyday working and studying environments through functional stationery.

### Colour Palette

The colour palette was selected to create a calm, natural and approachable visual identity.

| Colour | Hex Code | Application |
| --- | --- | --- |
| Cream | #F8F5EF | Backgrounds and content areas |
| Sage Green | #A8B5A2 | Accents and newsletter section |
| Forest Green | #34483D | Navigation, buttons, headings and footer |
| Sand | #DCCDBD | Borders and complementary backgrounds |
| Charcoal | #292929 | Primary body text |
| White | #FFFFFF | Content backgrounds and contrast |

The combination of forest green and cream provides a consistent visual hierarchy, whilst sage and sand introduce softer accents throughout the website.

### Typography

Two complementary Google Fonts were selected:

- **Playfair Display:** Used for headings to create an elegant and distinctive brand identity.
- **DM Sans:** Used for body text, navigation and interactive elements to support readability.

The combination balances the decorative qualities of a serif typeface with the clarity of a modern sans-serif typeface.

### Imagery

Product and lifestyle imagery was developed using AI-assisted image generation to establish a consistent visual identity across the website.

Images reflect the brand's minimalist aesthetic through natural lighting, neutral backgrounds and coordinated stationery colours.

![Homepage Lifestyle Imagery](static/images/frontpage.jpeg)

Product images were converted into optimised image formats to reduce unnecessary file sizes and improve loading performance.

### Wireframes and Design Rationale

The layout was developed iteratively, beginning with the user stories and an agreed minimalist stationery-store aesthetic. Rather than preparing a separate formal wireframe pack before coding, the layout was refined directly in the browser during development.

The following low-fidelity diagrams retrospectively document the layout decisions made during development. They are reconstructions of the implemented design, not dated pre-development wireframes.

**Homepage layout**

```text
Desktop                          Mobile
+---------------------------+   +---------------+
| Logo | Navigation | Bag   |   | Logo | Menu  |
+---------------------------+   +---------------+
| Hero text   | Hero image  |   | Hero text     |
| Shop button |             |   | Shop button   |
+---------------------------+   | Hero image    |
| Shop by category          |   +---------------+
| [Card][Card][Card][Card]   |   | [Card] [Card] |
+---------------------------+   | [Card] [Card] |
| About the brand           |   +---------------+
+---------------------------+   | About         |
| Newsletter                |   | Newsletter    |
+---------------------------+   | Footer        |
| Footer / support links    |   +---------------+
+---------------------------+
```

**Product and purchasing layout**

```text
+--------------------------------+
| Shared navigation              |
+--------------------------------+
| Back to shop                   |
| Product image | Name / price   |
|               | Description    |
|               | Quantity / Add |
+--------------------------------+
| Ratings and reviews            |
+--------------------------------+
| Newsletter and footer          |
+--------------------------------+

Catalogue -> Product -> Basket -> Delivery details
          -> Stripe Checkout -> Order confirmation
```

On narrower screens, columns stack and navigation collapses into a menu. The consistent header and footer provide orientation across shopping, account and customer-support pages. Product-focused images, readable headings and prominent action buttons reduce the effort required to locate products and complete purchases.

The screenshots in the following sections show how these layout choices have been implemented. The accessibility and responsive testing outcomes are documented in [Testing](#testing).

### Features

#### Homepage

The homepage introduces the brand through a prominent hero section, lifestyle imagery and a clear call to action directing visitors towards the product catalogue.

Product categories provide an additional navigation method, allowing customers to quickly discover relevant stationery collections.

An About section introduces the business concept and reinforces the brand's identity.

![Desktop homepage showing the hero, category cards and brand navigation](documentation/screenshots/homepage-desktop.png)

![Mobile homepage showing the responsive navigation and stacked content](documentation/screenshots/homepage-mobile.png)

#### Navigation

The navigation bar provides consistent access to the main areas of the website, including:

- Home.
- Shop.
- About.
- Customer registration and login.
- Personal DeskBoards for authenticated users.
- Shopping basket.

Navigation adapts according to the user's authentication status.

The responsive navigation menu collapses on smaller screens to maintain usability.

#### Product Catalogue

The product catalogue displays available stationery products using a responsive card-based layout.

Each product card includes an image, product name, category, price and link to the individual product page.

The initial catalogue contains eight products across four categories:

| Category | Products |
| --- | --- |
| Notebooks | The Everyday Notebook, The Creative Notebook |
| Planners | The Weekly Planner, The Daily Focus Pad |
| Pens & Writing | The Everyday Pen Set, The Pastel Highlighter Set |
| Desk Accessories | The Minimal Desk Organiser, The Sticky Note Collection |

Customers can filter the catalogue by category to locate relevant products more efficiently.

![Product catalogue showing eight products and category browsing](documentation/screenshots/catalogue.png)

#### Product Details

Individual product pages provide customers with detailed information before making a purchasing decision.

Each page includes:

- Product photography.
- Product name and category.
- Product description.
- Price.
- Availability information.
- Quantity selection.
- Add to basket functionality.
- Customer reviews and average ratings.

![Product detail page showing its image, price, quantity selection and customer reviews](documentation/screenshots/product-detail.png)

#### Customer Registration and Authentication

Customers can register for an account using a username, email address and password.

Django's authentication system supports login, logout and password validation. Customers do not need to register to browse or purchase products.

Registration validation prevents duplicate usernames, duplicate email addresses and invalid password combinations.

Authenticated customers gain access to personalised DeskBoards and product review functionality. Registration and login are intended for anonymous visitors: an authenticated user accessing either URL directly is redirected away. This behaviour was corrected and retested during the final assessment-criteria review. Password reset is not implemented.

![Customer registration form with labelled input fields and password guidance](documentation/screenshots/registration.png)

#### Shopping Basket

The shopping basket allows customers to manage products before completing a purchase.

Customers can:

- Add products to their basket.
- Select product quantities.
- Update existing quantities.
- Remove individual products.
- View product subtotals.
- View the total basket value.
- Continue shopping or proceed to checkout.

Basket information is maintained using Django sessions, allowing both registered customers and guest visitors to shop.

Quantity validation prevents invalid quantities from being accepted.

![Shopping basket showing product quantities, subtotals and order total](documentation/screenshots/basket.png)

#### Checkout and Payment

The checkout process collects customer contact and delivery information before redirecting the customer to Stripe Checkout.

Stripe provides a hosted payment interface, meaning payment card information is handled by Stripe rather than stored within the application's database.

The checkout process supports both guest and registered customers.

Order information is recorded in the database, including purchased products, quantities, prices, delivery details and payment status.

The application verifies successful payment information with Stripe before marking an order as paid through the order confirmation flow.

Stripe operates in test mode throughout this educational project.

![Delivery details form and order summary before Stripe payment](documentation/screenshots/checkout.png)

#### Order Confirmation

Following a successful test payment, customers are presented with an order confirmation page containing:

- A unique order reference.
- Customer information.
- Purchased products.
- Product quantities.
- Total order value.
- Delivery address.

The confirmation process prevents repeated page refreshes from repeatedly removing purchased quantities from the customer's basket.

![Successful Stripe test order confirmation with fictitious customer details](documentation/screenshots/order-confirmation.png)

#### DeskBoards

DeskBoards are a custom feature designed to allow registered customers to create personalised collections of stationery products.

Customers can use DeskBoards to plan their ideal workspace, organise potential purchases or create themed stationery collections.

The functionality provides full front-end CRUD operations:

- Create a DeskBoard.
- Read and view existing DeskBoards.
- Update the board name, description and selected products.
- Delete an existing DeskBoard.

DeskBoards are associated with individual customer accounts.

Ownership checks prevent customers from viewing, editing or deleting another user's private DeskBoards.

![DeskBoard form showing editable board information and stationery selections](documentation/screenshots/deskboard-form.png)

![Saved DeskBoard displaying selected products and edit and delete actions](documentation/screenshots/deskboard-detail.png)

#### Product Reviews

Registered customers can contribute product reviews to support informed purchasing decisions.

The review functionality allows customers to:

- Submit a rating between one and five.
- Provide a written review.
- View existing product reviews.
- Edit their own reviews.
- Delete their own reviews.

Average ratings and review counts are calculated and displayed on individual product pages.

Validation and database constraints prevent multiple reviews from the same customer for the same product.

Ownership restrictions prevent customers from editing or deleting reviews submitted by other users.

#### Newsletter Subscription

A newsletter subscription section is displayed throughout the website.

Visitors can subscribe using an email address without registering for a customer account.

The functionality includes:

- Email address validation.
- Duplicate subscription prevention.
- Subscription confirmation messages.
- Database storage of subscriber information.
- Administrative management of subscriptions.

The feature demonstrates how a commercial business could collect and manage subscribers for future marketing campaigns.

#### Contact Us

A dedicated Contact Us page provides customer support information and guidance relating to:

- General enquiries.
- Existing orders.
- Delivery and returns.
- Proposed social media channels.

An illustrative customer support email address is provided.

The page clearly explains that the website is an educational project and does not provide real customer support or commercial deliveries.

#### Footer

The site-wide footer provides consistent access to shopping navigation, customer support information and proposed social media channels.

The footer includes links to Facebook, Instagram and Pinterest, using appropriate external link attributes.

The responsive layout adapts across desktop and mobile devices.

![Contact page and shared footer including newsletter and social media links](documentation/screenshots/contact-footer.png)

#### Administrative Management

Django's administration interface provides authorised administrators with access to the application's database records.

Administrators can manage:

- Product categories.
- Products.
- Customer accounts.
- Customer orders.
- DeskBoards.
- Product reviews.
- Newsletter subscribers.

Product availability can be controlled through the administration interface, allowing unavailable products to be excluded from the public catalogue.

![Django administration showing shop management with test data only](documentation/screenshots/administration.png)

### Features Left to Implement

Potential future commercial enhancements are documented in the [Future Enhancements](#future-enhancements) section.

## Agile Development

The project was developed using an iterative agile approach, with functionality divided into individual user stories and smaller development tasks.

GitHub Issues and GitHub Projects were used to plan, prioritise and track development.

### GitHub Project Board

[The Little Desk Co. – Agile Development board](https://github.com/users/PaulinaD-CodeIns/projects/5/views/1)
[All GitHub issues](https://github.com/PaulinaD-CodeIns/little-desk-co/issues?q=is%3Aissue)
[Git commit history](https://github.com/PaulinaD-CodeIns/little-desk-co/commits/main/)

The project board was organised into four workflow stages:

| Stage | Purpose |
| --- | --- |
| Backlog | User stories awaiting development |
| Ready | Prioritised stories prepared for implementation |
| In progress | Stories currently being developed or tested |
| Done | Stories with completed and verified acceptance criteria |

The board, issue descriptions, checked acceptance criteria, timestamps, comments and version control history provide complementary evidence of the development process.

![GitHub Projects board showing the application user stories and their workflow status](documentation/screenshots/agile-board.png)

### User Stories

The 15 user stories were created on 29 December 2026 at the planning stage. Each issue contains the original user story, acceptance criteria and priority. The following table summarises how each story maps to a project goal.

| ID and issue | User story | Project goal | Status at documentation review |
| --- | --- | --- | --- |
| [US01](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/1) | Homepage and navigation | Introduce the brand and enable navigation | Closed |
| [US02](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/2) | Browse product catalogue | Find suitable stationery | Closed |
| [US03](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/3) | View product details | Support informed purchase decisions | Closed |
| [US04](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/4) | User registration and authentication | Enable customer accounts and personalised features | Closed |
| [US05](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/5) | Shopping basket management | Manage products, quantities and totals before purchase | Closed |
| [US06](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/6) | Secure checkout and Stripe payments | Complete test purchases securely | Closed |
| [US07](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/7) | Order confirmation | Provide purchase feedback and a unique reference | Closed |
| [US08](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/8) | Create and manage personal desk boards | Plan and organise personalised workspaces | Closed |
| [US09](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/9) | Submit and manage product reviews | Share product feedback and manage own reviews | Closed |
| [US10](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/10) | Newsletter subscription | Collect validated email subscriptions | Closed |
| [US11](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/11) | Product and order administration | Maintain catalogue and access orders | Closed |
| [US12](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/12) | Responsive design and accessibility | Provide usable, responsive and accessible interactions | Closed |
| [US13](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/13) | SEO and custom error handling | Support discovery and graceful error handling | Closed |
| [US14](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/14) | E-commerce business model and digital marketing | Document business model and proposed marketing | Closed |
| [US15](https://github.com/PaulinaD-CodeIns/little-desk-co/issues/15) | Application testing and deployment | Verify and deploy a reliable application | Final verification |

By the documentation review, 14 user stories were closed and US15 remained in progress while documentation and final verification were being completed. The linked issues and board contain the latest status.

### MoSCoW Prioritisation

All 15 original user stories were marked **Must Have**. This reflects the decision to focus on the minimum viable e-commerce application and the pass requirements in the available development time. Additional commercial improvements were deferred rather than adding unnecessary scope.

### Iterative Development

Functionality was implemented and tested incrementally, with regular Git commits and GitHub issue updates. Examples evidenced in the issue comments include:

- **US02 and US03:** product browsing and detail functionality was developed first; the stories remained in progress until product imagery was added and tested.
- **US06:** Stripe sandbox and order models were implemented before checkout, followed by successful and alternative payment journeys. Independent webhook-based reconciliation was identified as a future reliability improvement, not claimed as implemented.
- **US08 and US09:** original models, front-end CRUD, authentication and ownership restrictions were implemented and tested.
- **US12:** descriptive product image alternative text and a site-wide accessibility review were completed before closing the story.
- **US14:** a Contact Us page and expanded footer were identified as enhancements, documented and tested without replacing the original business-model criteria.
- **US15:** a Heroku authentication blocker and validator outage were documented, priorities adjusted, alternative validation tools used and successful deployment subsequently achieved.

The issue history demonstrates planning, implementation, testing, scope control and response to technical blockers. Git commits record the actual code changes in parallel with the project board.

## E-commerce Business Model

The Little Desk Co. operates as a fictional business-to-consumer (B2C) e-commerce store specialising in stationery and desk accessories.

The business model focuses on selling products directly to individual customers through an online retail platform.

Customers can browse products, manage their shopping basket and complete purchases without requiring a physical retail location.

### Revenue Model

The primary revenue stream is the direct sale of individual stationery products.

Potential future revenue opportunities include:

- Stationery bundles and gift sets.
- Seasonal product collections.
- Promotional offers and discounts.
- Limited-edition stationery ranges.

The website has been developed for educational purposes. Stripe operates in test mode, and no real payments or deliveries are processed.

### Target Audience

The business primarily targets students, office professionals, remote workers, stationery enthusiasts and customers purchasing affordable gifts.

The brand's minimalist design, practical product selection and accessible pricing aim to appeal to customers who value organisation, creativity and everyday productivity.

Further details are provided within the [UX](#ux) section.

### Unique Selling Proposition

The Little Desk Co. combines functional stationery with a thoughtfully designed online shopping experience.

The personalised DeskBoard feature provides a distinctive customer experience by allowing users to organise products into individual collections.

This functionality encourages customers to explore the catalogue, plan their ideal workspace and return to the website.

Product reviews, consistent branding and accessible customer support information further contribute to customer confidence.

## Digital Marketing Strategy

The proposed digital marketing strategy focuses on increasing brand awareness, attracting potential customers, encouraging purchases and supporting long-term customer retention.

### Search Engine Optimisation (SEO)

The SEO strategy focuses on improving website discoverability through relevant product content, descriptive page titles, metadata, accessible image descriptions and a clear website structure.

Proposed target keywords include:

- Minimalist stationery.
- Aesthetic notebooks.
- Weekly planners.
- Desk organisation accessories.
- Stationery for students.
- Home office stationery.
- Affordable stationery gifts.

These keywords have been selected based on relevance to the product range and target audience rather than verified search-volume research.

Technical SEO measures include descriptive metadata, responsive design, semantic HTML, a sitemap and a robots.txt file.

Technical SEO implementation is tracked through US13.

#### Technical SEO implementation

| Item | Implementation |
| --- | --- |
| Page titles | Shared title block in templates/base.html with branding and page-specific titles |
| Meta tags | Descriptive description and keywords in the base template |
| Sitemap | Django sitemap views list the homepage, catalogue, contact page and available products |
| Robots | Crawler directives exclude administrative, account and transactional routes and reference the sitemap |
| Internal navigation | Shared header and footer, category links, product links, basket and contextual customer actions |
| Error handling | Branded custom 404 page returns HTTP 404 and offers navigation back to the shop/homepage |
| External links | Social media links open externally with rel="noopener noreferrer" |

- [Live robots.txt](https://little-desk-co-c0839e3bcaa4.herokuapp.com/robots.txt)
- [Live sitemap.xml](https://little-desk-co-c0839e3bcaa4.herokuapp.com/sitemap.xml)

No paid or compensated external advertising links are implemented. If such links were introduced, rel="sponsored" and/or rel="nofollow" would be used as appropriate; distrusted content would also use nofollow. The current external social links are illustrative links to the platforms, not sponsored advertisements or active business profiles.

The robots file is a crawler instruction, not an access-control mechanism. Private records are protected by authentication and ownership checks in Django.

### Social Media Marketing

Facebook has been selected as a primary proposed social media marketing channel due to its suitability for visual product promotion, customer engagement and directing potential customers towards an online store.

The proposed Facebook content strategy includes:

- New product announcements.
- Stationery and workspace inspiration.
- Organisation and productivity tips.
- Seasonal promotions.
- Product photography and collection highlights.
- Customer engagement through comments and discussions.

Instagram and Pinterest have also been identified as complementary marketing channels due to their visual nature and suitability for stationery and lifestyle content.

External links to these platforms are provided within the website footer and Contact Us page.

These links lead to the platforms themselves rather than active business profiles.

### Facebook Business Page Mockup

A Facebook business page mockup has been created to demonstrate how The Little Desk Co. could establish a consistent social media presence.

The mockup incorporates the website's existing branding, colour palette, product photography and promotional messaging.

![The Little Desk Co. Facebook Business Page Mockup](documentation/marketing/facebook-mockup.png)

The mockup was created using AI-assisted image generation with the project's existing branding and product imagery as references.

It represents a proposed business page rather than an active Facebook account.

Any website addresses, social media handles and engagement figures displayed within the mockup are illustrative and do not represent actual business activity or marketing performance.

### Newsletter Marketing

A custom newsletter subscription feature has been implemented to support customer retention and future email marketing campaigns.

Visitors can subscribe using their email address without creating a customer account.

Potential newsletter content includes:

- New product announcements.
- Exclusive promotions.
- Seasonal stationery collections.
- Organisation and productivity advice.
- Workspace inspiration.

The current implementation demonstrates subscriber collection and management.

No marketing emails are sent as part of this educational project.

A commercial implementation would require an appropriate email marketing service, privacy information, consent management and unsubscribe functionality.

### Customer Support and Retention

A dedicated Contact Us page has been implemented to improve customer confidence and demonstrate how the business would provide after-sales support.

The page provides information relating to general enquiries, existing orders, delivery and returns.

An illustrative customer support email address is provided, with clear information explaining that the website is an educational demonstration.

The site-wide footer provides consistent access to customer support information, shopping navigation and proposed social media channels.

Customer retention would also be supported through personalised DeskBoards, product reviews and newsletter subscriptions.

### Measuring Marketing Performance

In a commercial implementation, the effectiveness of the digital marketing strategy could be evaluated using the following key performance indicators:

| Metric | Purpose |
| --- | --- |
| Website traffic | Measure the number of visitors attracted to the store |
| Conversion rate | Evaluate the proportion of visitors completing purchases |
| Newsletter subscriptions | Measure interest in ongoing communication |
| Social media engagement | Assess interaction with promotional content |
| Repeat purchase rate | Evaluate customer retention and loyalty |
| Average order value | Monitor customer spending per transaction |

These metrics represent proposed performance measures.

No actual commercial performance data has been collected for this educational project.

## Database Design

The application uses Django's Object Relational Mapping (ORM) system to manage database records and relationships.

SQLite is used within the local development environment. The deployed Heroku application uses PostgreSQL through its environment-based DATABASE_URL configuration.

### Database Architecture

The application is organised into individual Django apps, each responsible for a specific area of functionality.

| Application | Responsibility |
| --- | --- |
| products | Product catalogue and categories |
| accounts | Customer registration and authentication |
| basket | Session-based shopping basket |
| checkout | Orders and payment processing |
| boards | Personalised DeskBoards |
| reviews | Product reviews and ratings |
| newsletter | Newsletter subscription management |

### Entity Relationship Diagram

The following logical entity relationship diagram reflects the actual Django models. Cardinalities describe optional and required relationships; selected fields are shown, rather than every field in Django's built-in authentication tables. The DeskBoard–Product junction represents Django's automatically managed many-to-many table.

```mermaid
erDiagram
    CATEGORY ||--o{ PRODUCT : categorises
    USER |o--o{ CUSTOMER_ORDER : places
    CUSTOMER_ORDER ||--o{ ORDER_ITEM : contains
    PRODUCT |o--o{ ORDER_ITEM : references
    USER ||--o{ DESK_BOARD : owns
    DESK_BOARD ||--o{ DESK_BOARD_PRODUCT : contains
    PRODUCT ||--o{ DESK_BOARD_PRODUCT : selected_in
    USER ||--o{ PRODUCT_REVIEW : writes
    PRODUCT ||--o{ PRODUCT_REVIEW : receives

    USER {
        bigint id PK
        string username UK
        string email
        string password "stored hash"
        boolean is_staff
    }
    CATEGORY {
        bigint id PK
        string name UK
    }
    PRODUCT {
        bigint id PK
        bigint category_id FK
        string name
        text description
        decimal price
        string image
        string image_alt
        boolean is_available
        datetime created_at
    }
    CUSTOMER_ORDER {
        bigint id PK
        uuid order_number UK
        bigint user_id FK "nullable"
        string full_name
        string email
        string address_line_1
        string address_line_2
        string town_or_city
        string postcode
        datetime created_at
        decimal total
        string status
        string stripe_session_id
    }
    ORDER_ITEM {
        bigint id PK
        bigint order_id FK
        bigint product_id FK "nullable"
        string product_name
        int quantity
        decimal price
    }
    DESK_BOARD {
        bigint id PK
        bigint owner_id FK
        string title
        text description
        datetime created_at
        datetime updated_at
    }
    DESK_BOARD_PRODUCT {
        bigint id PK
        bigint deskboard_id FK
        bigint product_id FK
    }
    PRODUCT_REVIEW {
        bigint id PK
        bigint product_id FK
        bigint user_id FK
        int rating
        text comment
        datetime created_at
        datetime updated_at
    }
    NEWSLETTER_SUBSCRIBER {
        bigint id PK
        string email UK
        datetime subscribed_at
        boolean is_active
    }
```

### Database Models

| Model | Purpose and relationships |
| --- | --- |
| User | Django's built-in authentication model. One user can own many DeskBoards, write many reviews and place many orders. |
| Category | Unique name; one category can contain many products. Category deletion is protected while products reference it. |
| Product | Stores name, description, price, image path, descriptive image alternative text, availability and creation timestamp. |
| Order | Unique UUID reference, optional customer account, contact/delivery information, total, status and Stripe session ID. A guest order may have no associated user. |
| OrderItem | Belongs to one order. Stores quantity, unit price and a snapshot of the product name; the product relationship is nullable. |
| DeskBoard | Belongs to one customer and can contain zero or more products. Products can appear in multiple boards. |
| ProductReview | Belongs to a product and a customer. The product/customer combination is unique. |
| NewsletterSubscriber | Independent model storing a unique email, subscription date and active status. Registration is not required. |

The order-to-item relationship uses cascading deletion. Order user and item product links use SET_NULL, preserving order and product snapshot information if the original user or product is deleted. DeskBoard ownership and review relationships use cascading deletion. Basket contents are held in Django sessions rather than duplicated in a separate basket product table.

Decimal fields are used for monetary values. The OrderItem subtotal property multiplies price by quantity; the server calculates the final order total using product prices and quantities rather than trusting a client-submitted total.

The schema is managed through Django migrations. The catalogue fixture in products/fixtures/catalogue.json contains the initial four categories and eight products, including their image paths and alternative text.

### Custom Models

Three custom models were developed to provide additional functionality beyond the standard e-commerce purchasing process.

#### DeskBoard

The DeskBoard model allows authenticated customers to create personalised stationery collections.

| Field | Description |
| --- | --- |
| owner | Foreign key linking the board to its owner |
| title | Name of the DeskBoard |
| description | Optional description |
| products | Many-to-many relationship with products |
| created_at | Date and time the board was created |
| updated_at | Date and time the board was last updated |

Each customer can create multiple DeskBoards, and each DeskBoard can contain multiple products.

#### ProductReview

The ProductReview model allows authenticated customers to submit ratings and written feedback for products.

| Field | Description |
| --- | --- |
| product | Foreign key linking the review to a product |
| user | Foreign key linking the review to its author |
| rating | Numerical rating between one and five |
| comment | Written customer review |
| created_at | Date and time the review was created |
| updated_at | Date and time the review was last updated |

A unique constraint prevents the same customer from submitting multiple reviews for the same product.

Rating validation and a database constraint ensure that ratings remain within the permitted range.

#### NewsletterSubscriber

The NewsletterSubscriber model stores email addresses collected through the website's newsletter subscription form.

| Field | Description |
| --- | --- |
| email | Unique subscriber email address |
| subscribed_at | Date and time of subscription |
| is_active | Indicates whether the subscription is active |

Email addresses are normalised and validated to prevent duplicate subscriptions.

### CRUD Functionality

CRUD functionality has been implemented through both the front-end website and Django's administration interface.

| Functionality | Create | Read | Update | Delete |
| --- | --- | --- | --- | --- |
| DeskBoards – customer | Yes | Yes | Yes | Yes |
| Product Reviews – customer | Yes | Yes | Yes | Yes |
| Products – administrator | Yes | Yes | Yes | Yes |
| Newsletter – visitor | Yes | No | No | No |
| Newsletter – administrator | Yes | Yes | Yes | Yes |

DeskBoard and ProductReview functionality provides full front-end CRUD operations without requiring customers to access Django's administration interface.

Ownership restrictions ensure customers can only modify or delete their own records.

## Technologies Used

### Languages

- **Python 3.12:** Backend application logic.
- **HTML5:** Website structure and semantic content.
- **CSS3:** Custom styling and responsive design.
- **JavaScript:** Interactive behaviour provided through Bootstrap components.
- **SQL:** Relational database operations managed through Django's ORM.

### Frameworks and Libraries

- **Django:** Full-stack web application framework.
- **Bootstrap 5:** Responsive layouts and interface components.
- **Stripe:** Test payment processing and hosted checkout.
- **Pillow:** Image processing and optimisation.
- **python-dotenv:** Environment variable management during development.
- **dj-database-url:** Database configuration.
- **psycopg:** PostgreSQL database connectivity.
- **WhiteNoise:** Static file serving.
- **Gunicorn:** Production web server dependency.

### Development Tools

- **Git:** Version control.
- **GitHub:** Repository hosting and development tracking.
- **GitHub Codespaces:** Cloud-based development environment.
- **GitHub Projects:** Agile project management.
- **Google Chrome Developer Tools:** Responsive design and browser testing.
- **Google Fonts:** Playfair Display and DM Sans typography.
- **AI-assisted tools:** Development support, debugging, documentation and image generation.

### Hosting and Production Technologies

- **Heroku:** Cloud hosting platform.
- **PostgreSQL:** Production relational database.
- **Gunicorn:** Production WSGI web server.
- **WhiteNoise:** Static asset serving.

The working production application is hosted on Heroku. Python 3.12 is specified for deployment; the dependency versions are pinned in requirements.txt.

### Project Structure

```text
little-desk-co/
├── accounts/          # registration and authentication URLs
├── basket/            # session-based basket and context processor
├── boards/            # personal DeskBoard model, forms and views
├── checkout/          # orders, payment form and Stripe Checkout views
├── config/            # Django project settings, root URLs and WSGI
├── newsletter/        # subscriptions
├── products/          # catalogue models, fixtures, views and sitemap
├── reviews/           # review model, forms and views
├── templates/         # shared and feature-specific Django templates
├── static/            # custom CSS and images
├── documentation/     # marketing, screenshots and testing evidence
├── manage.py
├── requirements.txt
├── Procfile
├── .python-version
└── README.md
```

The project follows Django's model-template-view conventions. App-specific models and forms manage data and validation; views process requests and business logic; templates render the user interface; and app-specific URL configurations are included from config/urls.py.

Examples of custom Python logic include conditional validation of basket quantities, iteration through basket items to calculate totals, creating associated order items inside a database transaction, checking Stripe session details and reconciling purchased quantities, and enforcing record ownership in customer-facing CRUD views.

## Project Evolution & Migration

The Little Desk Co. was developed iteratively as a Django-based e-commerce application.

The project progressed from initial planning and repository configuration to the implementation of core shopping functionality, custom models, marketing features and visual enhancements.

### Development Stages

1. Project planning and agile user story creation.
2. Django environment and application configuration.
3. Product catalogue and administrative functionality.
4. Customer registration and authentication.
5. Shopping basket and checkout functionality.
6. Stripe payment integration and order confirmation.
7. DeskBoard custom model and front-end CRUD functionality.
8. Product review functionality.
9. Newsletter subscription functionality.
10. Product imagery and visual improvements.
11. Customer support and digital marketing enhancements.
12. Final testing, SEO and deployment.

### Technical Challenges and Solutions

#### Development Environment Configuration

The project was developed using GitHub Codespaces and a Python virtual environment.

Initial virtual environment configuration issues were resolved by installing the required Python virtual environment support and configuring project dependencies.

#### Stripe Payment Integration

During checkout development, changes to the Stripe API required adjustments to the payment session configuration.

The checkout implementation was updated to use the supported payment method configuration.

Additional development was required to ensure successful payment redirects returned customers to the correct Codespaces application URL.

Environment-based site URL configuration and trusted origin settings were used to resolve these issues.

#### Product Image Management

Product and lifestyle imagery was introduced following the implementation of the core shopping functionality.

Images were converted into optimised formats and integrated consistently across the catalogue, product details, shopping basket and DeskBoards.

#### Customer Support and Marketing Improvements

During development, a review of the website identified an opportunity to improve customer confidence through a dedicated Contact Us page and expanded footer.

These enhancements were incorporated into the existing agile workflow and tested before completion.

This iterative approach demonstrates adaptability, problem-solving and continuous improvement throughout development.

## Security

Security considerations were incorporated throughout development to protect customer information, restrict access to private records and support secure payment processing.

### Authentication and Authorisation

Django's built-in authentication system is used to manage customer accounts and passwords.

Authentication restrictions protect functionality requiring a registered account.

Ownership checks prevent unauthorised access to private DeskBoards and prevent customers from editing or deleting reviews belonging to other users.

Ordinary customers register as non-staff users. Django admin requires staff authorisation; customers use the public application views rather than accessing the database directly. On the final criteria review, Django LoginView was configured with redirect_authenticated_user=True, complementing the existing authenticated-user redirect in the registration view. Both behaviours were successfully retested in development.

### Form and Input Validation

Server-side validation is used to process customer input and prevent invalid data from being accepted.

Validation includes:

- Customer registration information.
- Email addresses.
- Shopping basket quantities.
- Required checkout fields.
- DeskBoard titles.
- Product review ratings.
- Duplicate product reviews.
- Duplicate newsletter subscriptions.

Database constraints provide additional protection against invalid or duplicate records.

### CSRF Protection

Django's Cross-Site Request Forgery protection is applied to forms that submit or modify application data.

POST requests are used for operations such as adding products to the basket, deleting records and submitting newsletter subscriptions.

### Payment Security

Stripe Checkout provides a hosted payment interface.

Payment card information is processed by Stripe and is not stored within the application's database.

Payment verification checks are performed before orders are marked as paid through the confirmation flow.

The application uses Stripe test credentials and does not process real commercial transactions.

### Environment Variables

Sensitive configuration values are managed through environment variables.

These include:

- Django secret key.
- Stripe public and secret keys.
- Database connection information.
- Debug configuration.
- Allowed hosts.
- Trusted origins.
- Application site URL.

Local environment files and the development database are excluded from version control using the project's .gitignore file.

Production uses Heroku Config Vars. DEBUG=False was confirmed in the deployed application, alongside PostgreSQL and secure session/CSRF cookie settings.

## Testing

Testing was conducted continuously throughout development and recorded against the relevant user stories. The full test procedures, expected outcomes, reported results, known limitations, bug fixes and validation evidence are available in:

**[Detailed testing documentation – TESTING.md](documentation/testing/TESTING.md)**

### Development Testing (Codespaces)

Manual checks covered catalogue browsing, forms, invalid input, authentication, basket calculations, checkout success/decline/cancellation, order confirmation, DeskBoard and review CRUD, other-user access restrictions, newsletter subscriptions, admin permissions, SEO and mobile usability.

| Testing area | Reported checks passed |
| --- | ---: |
| Customer authentication (original test set) | 11/11 |
| Checkout and order confirmation | 17/17 |
| DeskBoard model, CRUD and ownership | 26/26 |
| Product review model and frontend | 21/21 |
| Newsletter model and frontend | 20/20 |
| Contact page | 11/11 |
| Footer | 18/18 |
| Image accessibility | 15/15 |
| Form accessibility | 13/13 |
| Responsive layouts | 33/33 |
| Readability and navigation | 15/15 |
| robots.txt | 6/6 |
| sitemap.xml | 11/11 |
| Custom 404 | 12/12 |
| Targeted credential audit | 7/7 |

These are the reported results from incremental test sets, not a count of unique automated tests. Some test sets cover overlapping functionality. The full report includes detailed scenarios and further checks. After reviewing pass criterion 4.2, logged-in and anonymous access to login and registration were also retested successfully following the authenticated login redirect fix.

### Responsive and Accessibility Testing

The customer-facing site was checked at representative mobile (375px), tablet (768px) and desktop (1440px) viewport widths. The tests included responsive grids, readable content, labelled form controls, keyboard navigation, visible focus indicators and descriptive image alternative text.

The Product model was extended with image_alt, and descriptive alternatives were added across the catalogue, product details, shopping basket and DeskBoards. These values were also included in the catalogue fixture.

The 76 reported responsiveness and accessibility checks are targeted manual checks, not a formal WCAG conformance certification.

### Deployment Testing (Heroku)

The initial production deployment was tested successfully using the PostgreSQL database and Stripe test mode. The catalogue displayed all eight products, and registration, login, reviews, DeskBoards, newsletter subscriptions, admin and a complete test purchase were verified. The production robots.txt, sitemap.xml and custom 404 were also checked.

Production DEBUG=False, the PostgreSQL backend, secure cookies and HTTPS redirect configuration were verified via the Heroku console. Final regression checks after the latest validation and authentication changes are recorded in the final section of TESTING.md.

### Validator Testing

The online W3C validation services were unavailable during the project following a [reported security incident](https://status.w3.org/incidents/rldclvrkyfxb). Local tools were used to avoid omitting validation.

| Tool | Initial result | Corrected result | Evidence |
| --- | --- | --- | --- |
| Flake8 (79-character line limit) | 51 findings | Zero | [Before](documentation/testing/python-validation-before.txt) / [After](documentation/testing/python-validation-after.txt) |
| Nu HTML Checker 26.12.22 | Registration and DeskBoard markup findings | 11/11 public pages and 17/17 additional scenarios with zero findings | [Public](documentation/testing/html-public-pages.txt) / [Additional before](documentation/testing/html-additional-pages-before.txt) / [Additional after](documentation/testing/html-additional-pages.txt) |
| Stylelint 18.3.0 / stylelint-config-standard | 49 findings | Zero outstanding with eight documented, narrowly scoped exceptions | [Before](documentation/testing/css-validation-before.txt) / [After](documentation/testing/css-validation-after.txt) |
| Django system checks | — | No issues at validation stage | [Testing report](documentation/testing/TESTING.md) |
| Migration consistency and Git whitespace checks | — | No changes detected and no whitespace findings at validation stage | [Testing report](documentation/testing/TESTING.md) |

Rendered HTML was tested, not raw Django template syntax. Public HTML was fetched from the initial production site; the additional scenarios used Django's test client and a temporary SQLite database, including a mocked payment confirmation. The temporary database was deleted. Stylelint checks the configured stylesheet syntax/style rules and is not a claim that the online W3C CSS Validator was run.

The Stylelint corrections included 31 automated fixes, 10 manual corrections and eight justified exceptions: one generated Django widget ID and seven specificity checks involving independent components. Final validation included reporting unnecessary rule disables.

Two deployment-check advisories, W005 (HSTS subdomains) and W021 (HSTS preload), were retained rather than setting broader HSTS commitments for a Heroku-managed host. No deployment-check errors were reported.

### Known Bugs and Limitations

| Issue identified | Resolution |
| --- | --- |
| Virtual environment creation and inactive environment | Installed Python 3.12 venv support; activated the environment |
| Stripe rejected checkout parameter | Used the supported payment-method configuration |
| Stripe returned to localhost | Configured the environment-specific SITE_URL |
| CSRF origin mismatch | Corrected trusted development origins |
| Contact page indentation error | Corrected the function indentation |
| Sitemap showed localhost addresses | Switched to the configured site domain |
| Production product catalogue was empty initially | Loaded the catalogue fixture into PostgreSQL |
| Generic product alt text | Added image_alt to model, fixture and templates |
| Flake8 findings | Cleaned unused imports, whitespace and line lengths |
| Registration and DeskBoard invalid HTML | Replaced form.as_p with form.as_div in affected templates |
| Duplicate CSS rules | Consolidated rules and reviewed the cascade |
| Logged-in customer could reopen login form | Enabled redirect_authenticated_user and retested both authentication pages |

Detailed tests and retest outcomes are in [TESTING.md](documentation/testing/TESTING.md). The [credential audit](documentation/testing/credential-audit.txt) contains targeted Git checks; it is not a comprehensive security audit.

The remaining material payment limitation is that paid status is verified when the customer returns from Stripe, rather than through an independently delivered signed webhook. A successful payment without the return visit can leave the order pending. Cancelled or abandoned orders may also remain pending. This is documented in US06 and would be addressed before any real commercial use.

### Testing Documentation

The repository retains before-and-after validation results and manual test write-ups under documentation/testing/. Final approval of the updated production release requires completing the regression checks recorded there.

## Deployment

### Live Application

The website is deployed to Heroku:

https://little-desk-co-c0839e3bcaa4.herokuapp.com/

The application uses the Heroku Python runtime, Gunicorn, WhiteNoise and Heroku Postgres. The production database is separate from the SQLite development database. Stripe is configured with test-mode credentials only.

### Deployment Process

The following procedure documents the successful deployment and provides reproducible instructions for a fresh deployment.

1. Create a Heroku account and an application. The original deployment uses the application name little-desk-co.
2. In the Heroku application Resources tab, provision the Heroku Postgres add-on (the Essential tier was selected). Check current hosting charges before provisioning. Heroku supplies DATABASE_URL automatically.
3. In Settings, configure the necessary Config Vars as shown below. Generate a unique secret and use Stripe sandbox credentials. Never commit real values.
4. In Deploy, select GitHub as the deployment method, connect the little-desk-co repository and select main.
5. Verify that requirements.txt, .python-version and Procfile are present in the repository root. The deployment uses the Python buildpack/runtime, and the release process applies Django migrations.
6. Deploy the main branch. Heroku installs dependencies and collects static files; WhiteNoise serves the collected application assets.
7. When the initial release succeeds, open Heroku's Run Console and load the catalogue into the new database:

   ```bash
   python manage.py loaddata catalogue
   ```

   Only seed a fresh database or intentionally restore the catalogue. Re-running the fixture can overwrite existing catalogue data.
8. Create an authorised administrator using the Heroku Run Console:

   ```bash
   python manage.py createsuperuser
   ```

9. Open the deployed app and verify the catalogue, static assets, database-backed functionality, payment return URL, robots.txt, sitemap and custom 404.
10. Verify the actual production settings from the Heroku console without printing sensitive values:

    ```bash
    python manage.py shell -c "from django.conf import settings; print('DEBUG:', settings.DEBUG); print('Database:', settings.DATABASES['default']['ENGINE']); print('Secure session:', settings.SESSION_COOKIE_SECURE); print('Secure CSRF:', settings.CSRF_COOKIE_SECURE); print('HTTPS redirect:', settings.SECURE_SSL_REDIRECT)"
    ```

11. For updates, push the new commits to GitHub and deploy the latest main branch in Heroku (or enable automatic deployments if desired). Verify the release has succeeded and run final production smoke tests. The existing database should not be re-seeded on every deployment.

#### Heroku Config Vars

| Name | Value or purpose |
| --- | --- |
| SECRET_KEY | Newly generated private Django secret |
| DEBUG | False |
| IS_PRODUCTION | True |
| DATABASE_URL | Supplied by Heroku Postgres |
| ALLOWED_HOSTS | little-desk-co-c0839e3bcaa4.herokuapp.com |
| CSRF_TRUSTED_ORIGINS | https://little-desk-co-c0839e3bcaa4.herokuapp.com |
| SITE_URL | https://little-desk-co-c0839e3bcaa4.herokuapp.com |
| STRIPE_PUBLIC_KEY | Stripe publishable test key |
| STRIPE_SECRET_KEY | Private Stripe secret test key |

For a different app name, replace the host and URL values with that application's actual domain. ALLOWED_HOSTS uses the hostname without a scheme; CSRF_TRUSTED_ORIGINS and SITE_URL use the full HTTPS origin. The production flag forces DEBUG=False and enables secure proxy, redirect and cookie settings.

The Procfile uses a release process for migrations and a web process with Gunicorn:

```text
release: python manage.py migrate
web: gunicorn config.wsgi:application --log-file -
```

The production Python specification is 3.12. The dependency list includes Django, Stripe, WhiteNoise, Gunicorn, python-dotenv, dj-database-url and psycopg.

### Local Deployment

To run locally with Python 3.12 and SQLite:

1. Clone the repository and create a virtual environment.

   ```bash
   git clone https://github.com/PaulinaD-CodeIns/little-desk-co.git
   cd little-desk-co
   python3.12 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   On Windows, use the equivalent virtual environment activation command for your shell.

2. Generate a private Django secret:

   ```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

3. Create a .env file in the project root. Use your generated secret and Stripe sandbox keys; never use production keys for this educational checkout:

   ```dotenv
   SECRET_KEY=replace-with-your-own-secret
   DEBUG=True
   IS_PRODUCTION=False
   STRIPE_PUBLIC_KEY=replace-with-your-stripe-publishable-test-key
   STRIPE_SECRET_KEY=replace-with-your-stripe-secret-test-key
   SITE_URL=http://localhost:8000
   ```

   Leave DATABASE_URL unset to use the local SQLite database. For Codespaces, use the actual forwarded HTTPS origin in SITE_URL and run the server on 0.0.0.0:8000. The settings include Codespaces host and trusted-origin configuration. Keep .env, local SQLite databases and virtual environments out of Git.

4. Apply migrations, load the catalogue, and optionally create an administrator.

   ```bash
   python manage.py migrate
   python manage.py loaddata catalogue
   python manage.py createsuperuser
   python manage.py check
   ```

5. Start the development server:

   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

6. For a local installation, open http://localhost:8000/. In Codespaces, open the forwarded port 8000 in the browser.

7. Authorised administrators can sign in at /admin/. Ordinary visitors can register through the public registration page and use customer functionality.

### Testing the Payment Feature

The deployed shop is a sandbox demonstration. Add a product to the basket, proceed to checkout, enter fictitious delivery details and use a Stripe **test** card:

| Field | Test value |
| --- | --- |
| Card number | 4242 4242 4242 4242 |
| Expiry | Any valid future date |
| CVC | Any three digits |
| Name and address | Fictitious test details |

Do not enter real card details or real customer information. The successful test flow returns to the order confirmation page, shows an order reference and updates the shopping basket. If testing cancellation, use the Stripe return/cancel link and check that the basket is retained. The payment status limitation is described in Testing.

## Assessment Criteria Mapping

The following cross-reference is based on the numbered **Pass Performance** criteria in the Code Institute Portfolio Project 5 assessment handbook supplied during development. It is a navigation guide to project evidence, not an assertion of an awarded grade. User story links above provide the original acceptance criteria and development history; TESTING.md provides the detailed results. Final production regression verification must be recorded before submission.

### LO1 – E-commerce and Full-Stack Development

| Criterion | Implementation and evidence |
| --- | --- |
| 1.1 Payment integration | Checkout app and Stripe hosted sandbox checkout; US06, US07; checkout/views.py |
| 1.2 Purchase feedback | Success confirmation, cancellation and validation/error messaging; US06–US07; TESTING.md section 3 |
| 1.3 Django, relational database, interactive frontend, multiple apps | Database Design, Project Structure, UX Features; PostgreSQL deployment |
| 1.4 Validated create and edit form | DeskBoardForm and ProductReviewForm; US08–US09; frontend forms and TESTING.md section 4 |
| 1.5 Logical Django structure | Project Structure; config and seven feature apps, app-specific URLs, forms, models and views |
| 1.6 Clean code | Meaningful names, separated responsibilities, Flake8 results and documented corrections; Validator Testing |
| 1.7 Consistent URLs | config/urls.py and feature URLs; named Django paths and template URL tags |
| 1.8 Main navigation and structure | UX Navigation, shared templates/base.html and responsive layouts; US01 |
| 1.9 Custom Python logic | Server-calculated totals, session basket, payment checks, ownership enforcement, review validation |
| 1.10 Functions using conditions/loops | basket/views.py and checkout/views.py; validation branches, item loops and subtotal calculations |
| 1.11 Relational schema | Database Design and entity relationship diagram; Django migrations and model relationships |
| 1.12 Three original custom models | DeskBoard, ProductReview and NewsletterSubscriber; Database Design and US08–US10 |
| 1.13 Full CRUD | Front-end DeskBoards and ProductReview create/read/update/delete; admin products; TESTING.md section 4 |
| 1.14 Deployment and equivalence testing | Live Heroku app, Deployment and TESTING.md sections 12 and 14; final release regression required |
| 1.15 No obsolete commented-out code or broken internal links | Validation, manual navigation checks and final source/link review in testing documentation |
| 1.16 Sensitive settings and DEBUG=False | Security, Config Vars, credential-audit.txt, production configuration verification |
| 1.17 Git and documentation | Git commit history, Agile issue history and README |
| 1.18 Structured Markdown README | This document and table of contents |
| 1.19 Document deployment, database, tests and purpose | Deployment, Database Design, UX and Testing |

### LO2 – User Experience and Agile Development

| Criterion | Implementation and evidence |
| --- | --- |
| 2.1 Accessible, usable frontend | UX, screenshots, descriptive labels and alt text, responsive layout; US12 and testing section 7 |
| 2.2 User stories and goal mapping | Agile Development table links every issue and its project goal |
| 2.3 Functional, usability, responsiveness and data testing | Detailed TESTING.md; CRUD, permissions, payments, responsive and validation checks |
| 2.4 Rationale, purpose and audience | UX, Target Users, User Needs Addressed and E-commerce Business Model |
| 2.5 UX design work and diagrams | Branding, palette, typography, retrospective layout diagrams, ERD and implementation screenshots; no separate original wireframe pack claimed |
| 2.6 Agile management of primary functions | Four-stage GitHub Projects workflow, issue priorities, timestamps and comments |
| 2.7 User stories documented and implemented | US01–US15, acceptance criteria and development updates; US15 final completion follows regression checks |

### LO3 – Search Engine Optimisation

| Criterion | Implementation and evidence |
| --- | --- |
| 3.1 Findable page links | Shared navigation, category/product links, footer and contextual actions; protected actions require login |
| 3.2 Meta description | templates/base.html |
| 3.3 Parent-template site title | templates/base.html title block |
| 3.4 Appropriate external link relationships | External rel attributes documented under Technical SEO; no paid/sponsored links are implemented |
| 3.5 Sitemap | Live sitemap.xml, products/sitemaps.py and sitemap tests |
| 3.6 robots.txt | Live robots.txt, templates/robots.txt, crawler directives and tests |
| 3.7 404 response and recovery | Branded HTTP 404 page with return navigation; templates/404.html and US13 |
| 3.8 Relevant text content | Original stationery descriptions, brand text and customer-support content |

### LO4 – Authentication and Authorisation

| Criterion | Implementation and evidence |
| --- | --- |
| 4.1 Login, registration and clear purpose | Customer access to DeskBoards and reviews; US04 |
| 4.2 Anonymous-only registration and login pages | Registration view guard and LoginView redirect_authenticated_user=True; successful direct-URL retest in development |
| 4.3 Non-admin datastore protection | Django ORM and authorised staff-only admin; environment database credentials |
| 4.4 Role-based authentication and registration | Customer registration and Django staff/admin permissions; US04 and US11 |
| 4.5 Visible current login state | Conditional navigation and logout control in base template |
| 4.6 Restricted access until appropriate login | login_required decorators, owner-filtered queries and administrative authorisation; US08–US11 |

### LO5 – Marketing

| Criterion | Implementation and evidence |
| --- | --- |
| 5.1 Facebook business presence | Facebook Business Page Mockup embedded under Digital Marketing Strategy (mockup permitted in the project brief) |
| 5.2 Newsletter form | Front-end subscription form, NewsletterSubscriber model, duplicate checks and US10 |

### LO6 – E-commerce Business Model

| Criterion | Implementation and evidence |
| --- | --- |
| 6.1 Documented e-commerce business model | B2C E-commerce Business Model, revenue model, target audience and Digital Marketing Strategy |

## Future Enhancements

The current application establishes the core functionality of an online stationery store.

Potential future improvements include:

- Signed Stripe webhook integration and independent payment reconciliation.
- Product search and advanced sorting.
- Customer account profiles and order history.
- Saved delivery addresses.
- Stock quantity management.
- Promotional discount codes.
- Product bundles and seasonal collections.
- Verified-purchase product reviews.
- Automated order confirmation emails.
- Newsletter email delivery and unsubscribe functionality.
- Real customer support services.
- Active business social media profiles.
- Commercial privacy and returns policies.
- Marketing analytics and performance monitoring.

These enhancements would support the transition from an educational demonstration to a commercial e-commerce platform.

## Credits

### Code and Development

- [Code Institute](https://codeinstitute.net/) – course materials and the foundational student workspace template.
- [Django documentation](https://docs.djangoproject.com/en/5.2/) – framework conventions, authentication, models, forms, security and deployment guidance.
- [Bootstrap 5 documentation](https://getbootstrap.com/docs/5.3/) – responsive layout and navigation components.
- [Stripe documentation](https://docs.stripe.com/) – hosted Checkout and sandbox payment integration.
- [Heroku documentation](https://devcenter.heroku.com/) – application hosting, PostgreSQL and deployment.
- [WhiteNoise documentation](https://whitenoise.readthedocs.io/) – static asset serving.
- [Google Fonts](https://fonts.google.com/) – Playfair Display and DM Sans.
- [Nu HTML Checker](https://validator.github.io/validator/), [Stylelint](https://stylelint.io/) and [Flake8](https://flake8.pycqa.org/) – validation and linting tools.

#### AI assistance and attribution

ChatGPT was used extensively as an AI-assisted development partner. Its assistance included code suggestions and generated code for Django models, forms, views and URL configurations; HTML templates; CSS; Stripe integration and deployment configuration; debugging and explanations; test procedure and validation assistance; and drafting/refining the README and supporting documentation. Code and documentation were adapted and integrated incrementally in the project repository, with feature behaviour and testing outcomes checked during development.

The logo, stationery photography, marketing mockup and other visual assets were also created with AI assistance. The application concept, aesthetic direction, implementation decisions, integration and user-reported testing were undertaken by Paulina Dolder. AI assistance is explicitly acknowledged rather than represented as wholly unaided work.

### Media

The Little Desk Co. logo, product photography, lifestyle imagery and Facebook business page mockup were developed using AI-assisted image generation.

The imagery was created specifically for this educational project to establish a consistent brand identity.

### Acknowledgements

Acknowledgements are extended to Code Institute for the learning resources and guidance provided throughout the Full Stack Software Development programme.

## Contact

If you have any questions or feedback regarding this project, feel free to reach out:

- GitHub: [PaulinaD-CodeIns](https://github.com/PaulinaD-CodeIns)
- Email: o4bhm9f4@students.codeinstitute.net
- LinkedIn: [Paulina Dolder](https://www.linkedin.com/in/paulina-dolder-065677251/)

The Little Desk Co. is a fictional business created for educational purposes. No real commercial transactions, deliveries or marketing campaigns are conducted through the application.
