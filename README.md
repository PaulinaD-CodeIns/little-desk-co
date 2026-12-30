# The Little Desk Co.

*Little things for brighter workdays.*

![The Little Desk Co. Logo](static/images/logo-readme.png)

The Little Desk Co. is a full-stack business-to-consumer (B2C) e-commerce application specialising in thoughtfully chosen stationery, notebooks, planners, writing instruments and desk accessories.

The website has been designed to provide customers with a simple, welcoming and intuitive online shopping experience, combining functional stationery with a minimalist visual identity.

Developed using Python, Django, HTML, CSS, Bootstrap and Stripe, the application allows customers to browse products, manage a shopping basket, complete test purchases, create personalised stationery collections, leave product reviews and subscribe to a newsletter.

The project was developed as part of the Code Institute Full Stack Software Development programme.

**GitHub Repository:**  
https://github.com/PaulinaD-CodeIns/little-desk-co

**Live Application:**  
Deployment pending.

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

![The Little Desk Co. Branding](static/images/logo.png)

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

### Wireframes

The website layout was developed iteratively around the identified user needs and planned functionality.

Design decisions focused on consistent navigation, clear content hierarchy, responsive product grids and accessible customer interactions.

### Features

#### Homepage

The homepage introduces the brand through a prominent hero section, lifestyle imagery and a clear call to action directing visitors towards the product catalogue.

Product categories provide an additional navigation method, allowing customers to quickly discover relevant stationery collections.

An About section introduces the business concept and reinforces the brand's identity.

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

![Example Product – The Everyday Notebook](static/images/everyday-notebook.jpg)

#### Customer Registration and Authentication

Customers can register for an account using a username, email address and password.

Django's authentication system supports secure login, logout and password management.

Registration validation prevents duplicate usernames, duplicate email addresses and invalid password combinations.

Authenticated customers gain access to personalised DeskBoards and product review functionality.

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

#### Checkout and Payment

The checkout process collects customer contact and delivery information before redirecting the customer to Stripe Checkout.

Stripe provides a hosted payment interface, meaning payment card information is handled by Stripe rather than stored within the application's database.

The checkout process supports both guest and registered customers.

Order information is recorded in the database, including purchased products, quantities, prices, delivery details and payment status.

The application verifies successful payment information with Stripe before marking an order as paid through the order confirmation flow.

Stripe operates in test mode throughout this educational project.

#### Order Confirmation

Following a successful test payment, customers are presented with an order confirmation page containing:

- A unique order reference.
- Customer information.
- Purchased products.
- Product quantities.
- Total order value.
- Delivery address.

The confirmation process prevents repeated page refreshes from repeatedly removing purchased quantities from the customer's basket.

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

### Features Left to Implement

Potential future commercial enhancements are documented in the [Future Enhancements](#future-enhancements) section.

## Agile Development

The project was developed using an iterative agile approach, with functionality divided into individual user stories and smaller development tasks.

GitHub Issues and GitHub Projects were used to plan, prioritise and track development.

### GitHub Project Board

The project board was organised into four workflow stages:

| Stage | Purpose |
| --- | --- |
| Backlog | User stories awaiting development |
| Ready to be picked up | Prioritised stories prepared for implementation |
| In Progress | Stories currently being developed or tested |
| Done | Stories with completed and verified acceptance criteria |

User stories were progressed through the board as functionality was implemented and tested.

Development updates and testing outcomes were recorded through GitHub issue comments.

### User Stories

The project was divided into 15 core user stories covering the main customer, administrator and business requirements.

| ID | User Story |
| --- | --- |
| US01 | Homepage and navigation |
| US02 | Product catalogue |
| US03 | Product details |
| US04 | Customer authentication |
| US05 | Shopping basket |
| US06 | Stripe checkout |
| US07 | Order confirmation |
| US08 | Personalised DeskBoards |
| US09 | Product reviews |
| US10 | Newsletter subscription |
| US11 | Administrative management |
| US12 | Responsiveness and accessibility |
| US13 | SEO and error handling |
| US14 | Business model and digital marketing |
| US15 | Testing and deployment |

The descriptions above summarise the scope of each user story. The original user stories, acceptance criteria and development comments are maintained within GitHub Issues.

### MoSCoW Prioritisation

User stories were prioritised according to their importance to the project's functionality and assessment requirements.

Essential e-commerce functionality, authentication, custom models, CRUD operations, testing and deployment were prioritised to establish a functional minimum viable product.

Additional improvements were considered according to their value and available development time.

### Iterative Development

Functionality was implemented in stages, with individual features tested before progressing to the next development task.

Meaningful Git commits were created throughout development to maintain a clear record of changes.

During development, additional improvements were identified, including enhanced product imagery, a dedicated Contact Us page and expanded footer navigation.

These enhancements were documented within the relevant user stories without replacing the original acceptance criteria.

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

SQLite is used within the local development environment, with PostgreSQL intended for production deployment.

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

A database relationship diagram will be included following the final database review.

### Database Models

| Model | Purpose |
| --- | --- |
| User | Django's built-in customer authentication model |
| Category | Organises products into categories |
| Product | Stores product information, pricing and availability |
| Order | Stores customer order and payment information |
| OrderItem | Stores individual products purchased within an order |
| DeskBoard | Stores personalised customer product collections |
| ProductReview | Stores customer ratings and written reviews |
| NewsletterSubscriber | Stores newsletter subscriber information |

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

### Deployment

- **Heroku:** Intended cloud hosting platform.
- **PostgreSQL:** Intended production database.
- **Gunicorn:** Intended production web server.
- **WhiteNoise:** Static asset serving.

Production deployment will be documented following successful completion and testing.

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

Administrative functionality is restricted to authorised staff accounts.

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

Production deployment will require DEBUG to be disabled.

## Testing

Testing was conducted continuously throughout development.

Individual features were tested following implementation, with additional testing undertaken to identify invalid input, unauthorised access and potential usability issues.

### Development Testing (Codespaces)

Development testing focused on verifying that functionality operated as intended before progressing to subsequent user stories.

Testing included:

- Product catalogue and category filtering.
- Customer registration, login and logout.
- Shopping basket calculations and quantity management.
- Successful and unsuccessful Stripe test payments.
- Order creation and confirmation.
- DeskBoard CRUD operations.
- Product review creation, editing and deletion.
- Newsletter subscription and duplicate prevention.
- Administrative functionality.
- Customer support navigation.
- Responsive website layouts.

### Manual Functional Testing

Manual testing was conducted throughout development using defined test scenarios.

| Feature | Testing Scope |
| --- | --- |
| Authentication | Registration, login, logout, invalid credentials and duplicate accounts |
| Shopping basket | Product quantities, updates, removal and total calculations |
| Checkout | Successful payments, declined payments, cancellation and validation |
| Order confirmation | Order details, payment status and basket updates |
| DeskBoards | Creation, viewing, editing, deletion and ownership protection |
| Product reviews | Ratings, review management, duplicate prevention and permissions |
| Newsletter | Valid subscriptions, invalid emails and duplicate prevention |
| Administration | Product management, order access and access restrictions |
| Contact Us | Information display, navigation, external links and responsive layout |
| Footer | Navigation, authentication-dependent links, keyboard accessibility and responsive layout |

Confirmed manual testing results include:

| Feature | Tests Passed |
| --- | --- |
| Customer authentication | 11/11 |
| Checkout and order confirmation | 17/17 |
| DeskBoard functionality | 26/26 |
| Newsletter functionality | 20/20 |
| Contact Us page | 11/11 |
| Redesigned footer | 18/18 |

Further detailed test results and final regression testing will be documented during the final testing stage.

### Responsive and Accessibility Testing

The website has been developed using Bootstrap's responsive grid system and custom CSS.

Manual testing has been conducted throughout development to assess layouts across desktop and mobile screen sizes.

Accessibility considerations include:

- Descriptive form labels.
- Readable typography.
- Consistent navigation.
- Keyboard-accessible interactive elements.
- Visible focus indicators.
- Responsive layouts.
- Image alternative text.

A final site-wide responsiveness and accessibility review is tracked through US12.

### Deployment Testing (Heroku)

Production deployment testing is pending.

Following deployment, the live application will be tested to confirm that core functionality operates correctly within the production environment.

Testing will include static assets, authentication, database connectivity, shopping basket functionality, Stripe payments and custom models.

### Validator Testing

Final validator testing is pending.

The final review will include HTML, CSS and Python validation, alongside Django system checks.

Any identified warnings or errors will be documented together with their resolution or justification.

### Known Bugs

Technical issues identified during development have been investigated and addressed as functionality has progressed.

A final review of unresolved issues and limitations will be completed before submission.

### Testing Documentation

Detailed manual testing, validation results and production testing evidence will be consolidated within the project documentation during US15.

## Deployment

### Live Application

Production deployment is pending.

The live application URL will be added following successful deployment and testing.

### Deployment Process

The intended deployment process is:

1. Push the completed project to GitHub.
2. Create a Heroku application.
3. Configure the production PostgreSQL database.
4. Configure the required environment variables.
5. Configure Gunicorn and the production startup command.
6. Ensure static assets are configured correctly.
7. Apply database migrations.
8. Load the initial product catalogue.
9. Create an authorised administrative account.
10. Disable Django DEBUG mode.
11. Deploy and test the production application.

The final deployment instructions will be updated to reflect the actual successful deployment process.

### Local Deployment

To run the project locally:

1. Clone the GitHub repository.

       git clone https://github.com/PaulinaD-CodeIns/little-desk-co.git

2. Navigate to the project directory.

       cd little-desk-co

3. Create a Python virtual environment.

       python3 -m venv .venv

4. Activate the virtual environment.

       source .venv/bin/activate

5. Install the project dependencies.

       pip install -r requirements.txt

6. Create a local .env file containing the required environment variables.

   Example configuration:

       SECRET_KEY=your-secret-key
       DEBUG=True
       STRIPE_PUBLIC_KEY=your-stripe-test-public-key
       STRIPE_SECRET_KEY=your-stripe-test-secret-key
       SITE_URL=http://localhost:8000

   Replace the illustrative values with appropriate development credentials.

   The .env file must not be committed to GitHub.

7. Apply database migrations.

       python manage.py migrate

8. Load the initial product catalogue using the provided fixture.

       python manage.py loaddata catalogue

9. Create a superuser to access Django's administration interface.

       python manage.py createsuperuser

10. Start the development server.

        python manage.py runserver

11. Open the application in a browser.

        http://localhost:8000/

12. Access the administration interface using the superuser credentials.

        http://localhost:8000/admin/

## Future Enhancements

The current application establishes the core functionality of an online stationery store.

Potential future improvements include:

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

- Code Institute for providing educational resources and project guidance.
- Django documentation for framework functionality and development guidance.
- Bootstrap documentation for responsive layouts and interface components.
- Stripe documentation for payment integration.
- Heroku documentation for deployment guidance.
- AI-assisted tools for development support, debugging, code explanations and documentation assistance.
- Paulina Dolder for project conception, implementation, testing and design decisions.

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