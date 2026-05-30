# 📦 22. Blob Storage

> **Most modern applications don't just store text records, they also need to handle images, videos, pdfs and other large files.**

---

But here's the problem: **Traditional databases are not designed to store large, unstructured files efficiently**.

***So, what's the solution?***

We use **Blob Storage like Amazon S3** — a **highly scalable and cost-effective** way to store **large, unstructured files** in the cloud.

![Blob Storage](images/22_blob_storage.png)

Blobs are the individual files like images, videos or documents.

These blobs are stored inside **logical containers or buckets** in the cloud.

Each file gets a **unique URL**, making it easy to retrieve and serve over the web.

There are several advantages with using blob storage like:

- **Scalability** → It can store petabytes of data effortlessly.
- **Pay-as-you-go pricing** → You only pay for storage and retrieval that you actually use.
- **Automatic replication** → Data is copied across multiple data centers and availability zones for durability.
- **Easy access** → Files can be retrieved using REST APIs or direct URLs.

A common use case is to stream audio or video files to user application in real-time.

But streaming directly from blob-storage can be slow, especially if the data is stored in a **distant location**.
