# 📡 8. Rest API

> **Among the different API styles, REST (Representational State Transfer)is the most widely used.**

---

A **REST API** follows a set of rules that define how clients and servers communicate over HTTP in a structured way.

![Rest API](images/08_rest_api.jpg)

Rest is:

- **Stateless:** Every request is independent; the server doesn't store client state.
- **Resource-Based:** Everything is treated as a resource (e.g., /users, /orders, /products).
- **Uses Standard HTTP Methods:** Clients interact with resources using **HTTP methods** like:**GET** → Retrieves data (e.g., fetching a user profile).**POST** → Creates new data (e.g., adding a new user).**PUT/PATCH** → Updates existing data (e.g., changing user settings).**DELETE** → Removes data (e.g., deleting an account).
- **GET** → Retrieves data (e.g., fetching a user profile).
- **POST** → Creates new data (e.g., adding a new user).
- **PUT/PATCH** → Updates existing data (e.g., changing user settings).
- **DELETE** → Removes data (e.g., deleting an account).

REST APIs are great because they're **simple, scalable, and easy to cache**, but they have **limitations**, especially when dealing with complex data retrieval.

REST endpoints often return **more data than needed**, leading to inefficient network usage. If an API doesn't return related data, the client may need to **make multiple requests** to retrieve all required information.

To address these challenges, GraphQL was introduced in 2015 by Facebook.
