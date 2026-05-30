# 🌍 23. CDN

> **For example, imagine you're in India trying to watch a YouTube video that's hosted on a server in California.**

---

Since the video data has to **travel across the world**, this could lead to **buffering and slow load times**.

A **Content Delivery Network (or CDN)** solves this problem by **delivering content faster** to users based on their location.

![CDN](images/23_cdn.jpg)

A CDN is a global network of distributed servers that work together to deliver **web content** (like HTML pages, JavaScript files, stylesheets, images, and videos) to users based on their **geographic location**.

Instead of serving content from a **single data center**, a CDN **caches static contents** on multiple **edge servers located worldwide**.

When a user requests content, the **nearest CDN server** delivers it instead of reaching all the way to the **origin server**.

Since content is served from the **closest CDN node**, users experience **faster load times** with minimal buffering.
