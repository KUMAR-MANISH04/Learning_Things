# 🕸️ 9. GraphQL

> **Unlike REST, which forces clients to retrieve fixed sets of data, GraphQL lets clients ask for exactly what they need — nothing more, nothing less.**

---

With a REST API, if you need a user details, user profile details along with their recent posts, you might have to **make multiple requests** to different endpoints:

1. `GET /api/users/123` → fetch user details
2. `GET /api/users/123/profile` → fetch user profile
3. `GET /api/users/123/posts` → fetch user's posts

With GraphQL, you can **combine those requests into one** and fetch exactly the data you need in a single query:

![GraphQL](images/09_graphql.jpg)

The **server responds with only the requested fields**, reducing unnecessary data transfer and improving efficiency.

However, GraphQL also comes with trade-offs — it **requires more processing on the server side** and isn't as easy to cache as REST.

Learn more about REST vs GraphQL here:

When a client makes a request, they usually want to **store or retrieve data**.

But this brings up another question — ***where is the actual data stored?***
