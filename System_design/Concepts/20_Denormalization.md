# 🏎️ 20. Denormalization

> **Most relational databases use Normalization to store data efficiently by breaking it into separate tables.**

---

For example, in an e-commerce system:

- The **Users table** stores user details.
- The **Orders table** stores their orders.
- The **Products table** stores product details.

While this **reduces redundancy**, it also **introduces joins.**When retrieving data from multiple tables, the database must **combine them using JOIN operations**, which can slow down queries as the dataset grows.

**Denormalization** reduces the number of joins by combining related data into a single table, even if it means some data gets duplicated.

![Denormalization](images/20_denormalization.png)

**Example:** Instead of keeping `Users`and`Orders` in separate tables, we create `UserOrders` table that stores user details along with their latest orders.

Now, when retrieving a user's order history, we don't need a **JOIN operation** — the data is already stored together leading to faster queries and better read performance.

Denormalization is often used in read-heavy applications where speed is more critical but the downside is it leads to **increases storage usage** and more **complex update requests**.
