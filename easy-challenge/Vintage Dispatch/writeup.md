# Vintage Dispatch

## What I noticed

This challenge is similar to the roster leak, but with a twist. It is hosted in a Next.js framework, which makes the code in the view-source page much messier. We can still read it, though.

As usual, I started by checking the view page source.

![Image](image.png)

Because Next.js bundles its JavaScript files for optimization, identifying the file that handles the dispatch API was a bit tricky. I used the **Initiator** tab to determine where `/api/dispatch` was being called.

![Image2](image2.png)

## Inspecting the request

After opening that file, I could see the code inside it.

![Image3](image3.png)

Although the code was messy and indented improperly, I only needed to identify the `fetch()` function, the API endpoint, and how the request was called. There was a header included, which led me to assume that I needed to change the role from `sailor` to `captain`.

![Image4](image4.png)

![Image5](image5.png)

With that change, I found the flag for this challenge.
