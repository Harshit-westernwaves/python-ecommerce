# Prompt for Generating an ER Diagram Image

**Copy and paste the following prompt into an AI Image Generator (like Midjourney, DALL-E 3, or Bing Image Creator) or a Diagramming AI (like Eraser.io, Lucidchart AI) to generate an Entity-Relationship (ER) Diagram for your project.**

---

**Prompt:**

"Create a professional, high-quality Entity-Relationship (ER) Diagram for an E-commerce Web Application named 'ShopWithMe'. The diagram should clearly show the following entities, their attributes, and relationships. Use standard Crow's Foot notation or UML class diagram style. The design should be clean, modern, and easy to read with a white background.

**Entities & Attributes:**

1.  **User**
    *   Attributes: id (PK), email (Unique), phone_number (Unique), password_hash, role (Customer/Admin).
    *   Relationships: One-to-Many with Address, CartItem, Order, Wishlist.

2.  **Product**
    *   Attributes: id (PK), name, description, price, discount, stock, images, rating.
    *   Relationships: One-to-Many with CartItem, OrderItem, Wishlist, Review.

3.  **Address**
    *   Attributes: id (PK), user_id (FK), address_line, city, zip_code.
    *   Relationship: Many-to-One with User.

4.  **CartItem**
    *   Attributes: id (PK), user_id (FK), product_id (FK), quantity.
    *   Relationship: Many-to-One with User, Many-to-One with Product.

5.  **Order**
    *   Attributes: id (PK), user_id (FK), total_price, status, date_ordered.
    *   Relationship: Many-to-One with User, One-to-Many with OrderItem.

6.  **OrderItem**
    *   Attributes: id (PK), order_id (FK), product_id (FK), quantity, price_at_purchase.
    *   Relationship: Many-to-One with Order, Many-to-One with Product.

7.  **Wishlist**
    *   Attributes: id (PK), user_id (FK), product_id (FK).
    *   Relationship: Many-to-One with User, Many-to-One with Product.

8.  **Review**
    *   Attributes: id (PK), product_id (FK), user_name, rating, comment.
    *   Relationship: Many-to-One with Product.

**Visual Style:**
*   Use rectangular boxes for Entities.
*   List attributes inside the boxes.
*   Use connecting lines to show relationships (1:N, 1:1).
*   Color scheme: Professional blue and grey tones for entities, black lines for relationships."

---
