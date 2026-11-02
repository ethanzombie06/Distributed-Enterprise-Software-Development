# Stakeholder Analysis Introduction

This stakeholder analysis introduces the main people and organisations
affected by **Use Case 1: Producer Product Listing and Inventory Management**.
The use case focuses on producers adding products to the marketplace,
validating product and certification information, and managing stock and
seasonal availability.

The most important stakeholder is the **registered producer**, who needs a
clear process for creating listings, correcting invalid information, and
updating product quantities. **Customers** rely on the marketplace to show
accurate product, allergen, origin, certification, price, and availability
information.

Other important stakeholders include the **marketplace administrator**, who
manages errors and exceptional cases; the **certification verification
service**, which checks organic claims; and the **marketplace development
team**, which implements and tests the process. The **marketplace owner** and
relevant **food-safety or regulatory bodies** are also involved because they
set business, compliance, and trust requirements.

Understanding these stakeholders will help us decide what information
the system must collect, how validation and certification failures should be
handled, and when a product should be made available or unavailable to
customers. Further stakeholder analysis will be completed as the requirements
and business rules become clearer.

## Stakeholders and roles

| Stakeholder                         | Role                                                                                                 | Importance |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------- | ---------- |
| Registered producer                 | Creates product listings, provides product information, and updates stock and seasonal availability. | High       |
| Customer                            | Browses products and relies on accurate product, price, certification, and availability information. | High       |
| Marketplace administrator           | Manages listings, handles validation or certification issues, and supports users.                    | High       |
| Certification verification service  | Checks whether an organic certification claim is valid.                                              | Medium     |
| Marketplace development team        | Designs, implements, and tests the listing and inventory process.                                    | High       |
| Marketplace owner or sponsor        | Defines business priorities, policies, and success criteria.                                         | High       |
| Food-safety or regulatory authority | Provides compliance expectations for product, allergen, origin, and certification information.       | Medium     |

## Where stakeholders are referenced in the specification

The following table links each stakeholder to the wording in the supplied
Use Case 1 specification. Stakeholders marked **inferred** support the
process but are not directly named in the use-case text.

| Stakeholder                         | Reference in the specification                                                | Evidence                                                                                                                                                                                                                       |
| ----------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Registered producer                 | **Explicit: Use Case 1 opening sentence and product-submission requirements** | The specification states that “a registered producer wants to list a new product” and submits the product name, description, category, price, quantity, availability period, farm origin, and relevant additional information. |
| Customer                            | **Explicit: publication and availability requirements**                       | The specification states that, after validation, the product “becomes available to customers” and that stock reaching zero makes it unavailable for new orders.                                                                |
| Certification verification service  | **Explicit: organic certification requirement**                               | The specification says that an organic certification claim should be checked using “an external or simulated verification service.”                                                                                            |
| Marketplace administrator           | **Inferred: validation and service-failure handling**                         | The specification requires invalid information and verification failures to be handled, but does not name who manages corrections, retries, or escalations.                                                                    |
| Marketplace development team        | **Inferred: project delivery stakeholder**                                    | The use case defines system behaviour but does not name the team responsible for designing, building, or testing it.                                                                                                           |
| Marketplace owner or sponsor        | **Inferred: business and policy stakeholder**                                 | The specification describes marketplace rules and outcomes but does not identify the person or organisation setting priorities or approving those rules.                                                                       |
| Food-safety or regulatory authority | **Inferred: compliance stakeholder**                                          | The specification includes allergen details, farm origin, organic certification, harvest date, and best-before date, but does not explicitly name a regulator.                                                                 |

The primary evidence for this mapping is **Use Case 1: Producer Product
Listing and Inventory Management** in [`Task.md`](Task.md) and the supplied
[`Task-1-Use-Cases.pdf`](../spec/Task-1-Use-Cases.pdf). The case-study document
provides the wider marketplace context; it should be checked for any
additional stakeholders before this analysis is finalised.
