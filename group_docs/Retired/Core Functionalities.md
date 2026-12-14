# Core Functionalities

## Scope

These core functionalities define the main capabilities required for **Use
Case 1: Producer Product Listing and Inventory Management**. They describe
what the marketplace must do, rather than how it will be implemented.

## Primary functionalities

| Functionality | Definition | Main users |
|---|---|---|
| Product listing and validation | Allow a registered producer to enter product details and validate mandatory information such as name, description, category, price, quantity, availability period, and farm origin. | Producer and marketplace system |
| Organic certification verification | Check an organic certification claim using an external or simulated verification service. | Producer, verification service, and marketplace system |
| Product publication | Publish a product for customers once all required information has been validated and any required certification check has been resolved. | Marketplace system and customers |
| Inventory management | Allow producers to update available quantities and automatically prevent new orders when stock reaches zero. | Producer and marketplace system |
| Seasonal availability management | Allow producers to set or update the availability period and restrict new orders outside that period. | Producer and marketplace system |

## Supporting functionalities

| Functionality | Definition |
|---|---|
| Customer product availability | Show customers accurate product details and statuses such as available, out of stock, out of season, pending, or unpublished. |
| Validation feedback | Explain missing or invalid information so that producers can correct and resubmit their listings. |
| Verification failure handling | Record unavailable, failed, or timed-out certification checks and provide a pending, retry, or escalation path. |
| Product information display | Display relevant price, farm origin, allergen, harvest, organic certification, and best-before information to customers. |
| Change traceability | Record important product, stock, validation, and certification changes for support and review. |

## Core business rules

- A product cannot be published until mandatory information has passed
  validation.
- An organic claim must not be presented as verified unless the verification
  service confirms it.
- Quantity cannot be negative.
- A product with zero stock is unavailable for new orders.
- A product outside its seasonal availability period is unavailable for new
  orders.
- A replenished product can become available again only when it is within its
  seasonal availability period.
- A verification service failure must not be treated as a successful
  verification.

## Relationship to the product backlog

The primary functionalities are represented by the following backlog items:

- **Product listing and validation:** PB-01, PB-02, and PB-03
- **Organic certification verification:** PB-04 and PB-05
- **Product publication:** PB-06
- **Inventory management:** PB-07 and PB-14
- **Seasonal availability management:** PB-08 and PB-10
- **Supporting functions:** PB-09 and PB-11 to PB-13, PB-15
