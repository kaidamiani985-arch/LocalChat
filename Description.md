# LocalChat Design Documents

This page shows the main design documents for LocalChat.

## Storyboard

![LocalChat storyboard](https://github.com/user-attachments/assets/4c42ba65-aa38-4949-afb4-62b3345b8316)

## ERD

Don't ask why I used colour for just this one

![LocalChat ERD](https://github.com/user-attachments/assets/689cd862-4db5-4f9b-8349-7bba8c1aaf2d)

## DFD

![LocalChat DFD](https://github.com/user-attachments/assets/b9da05a2-5f00-4bd3-833e-01ae995d5b10)

## Data Dictionary

This table includes the most important variables there were more in the code.

| Variable / Field | Data Type | Format / Example | Description |
|---|---|---|---|
| `userID` | Integer | `1` | Unique ID for each user. |
| `user_name` | String | `"Eggy"` | Username entered by the user. |
| `email` | String | `"eggy@gmail.com"` | User's email for signing up. |
| `password` | String | `"subscribe"` | User's account password. |
| `ID` | Integer | `1` | Unique ID for each message. |
| `message` | String | `"Hey everyone!"` | Text sent in the chat. |
| `results` | List | `[(1, "a@b.com", "pw", "Eggy")]` | Matching user found on login. |
| `rows` | List | `[("Eggy", "Hey!")]` | Messages loaded for the chat box. |
| `error` | String | `"Invalid username or password."` | Message shown after a failed login. |

## App.py - Sign in Program

### Sign In Flowchart

<img width="447" height="729" alt="Screenshot 2026-12-15 at 11 29 42 pm" src="https://github.com/user-attachments/assets/da6d7de9-386d-423a-ab81-012e4b2809f2" />

### Sign in IPO chart

| Input | Process | Output |
| :--- | :--- | :--- |
| `user_name`, `password` (from Sign In `POST` form) | Connect to `database.sqlite`, query `users` for a matching `name` and `password`, and check if `len(results) > 0`. If matched, store `results[0][0]` in `session["userID"]`. | `Chat.html` (if valid) or `signIn.html` with `"Invalid username or password."` (if invalid). |

### Sign in Pseudocode

```
BEGIN signIn_post
    GET user_name FROM request.form
    GET password FROM request.form

    connection ← connect()
    results ← QUERY database "SELECT * FROM users WHERE name = user_name AND password = password"
    CLOSE connection

    IF length(results) > 0 THEN
        SET session["userID"] ← results[0][0]
        RETURN render_template("Chat.html")
    ELSE
        RETURN render_template("signIn.html", error="Invalid username or password.")
    ENDIF
END signIn_post
```

## Backend Code Example

### Sample Code

```python
@app.route("/chat", methods=["POST"])
def signIn_post():
    user_name = request.form["user_name"]
    password = request.form["user_password"]

    connection = connect()
    cursor = connection.cursor()
    cursor.execute(
        f"SELECT * FROM users WHERE name = '{user_name}' AND password = '{password}'"
    )
    results = cursor.fetchall()
    connection.close()

    if len(results) > 0:
        session["userID"] = results[0][0]
        return render_template("Chat.html")
    else:
        return render_template("signIn.html", error="Invalid username or password.")
```

### Why I chose this code

I chose this because it is an important part of my backend (`app.py`). It handles the login process and shows sequence, selection and database querying.

### Description

It takes the username and password entered in the Sign In form and checks them with the `users` table in SQLite. If the details match an account, the user is taken to the chat room. Otherwise, they are sent back to the Sign In page with an error message.

### Explanation

When a `POST` request is sent to `/chat`, Flask gets the username and password using `request.form`. It then connects to the SQLite database using `connect()` and runs a `SELECT` query to find a matching account. The results are stored in `results`.

If a matching account is found, the user's `userID` (`results[0][0]`) is saved in the session so the website knows who is logged in. The user is then taken to `Chat.html`. If no matching account is found, the Sign In page is displayed again with an error message.

---

## SQL Sample

### Sample SQL

```sql
SELECT users.name, chats.message
FROM chats, users
WHERE chats.userID = users.userID
ORDER BY chats.ID ASC
```

### Why I chose this SQL

I chose this query because it is used to load messages in my chat room. It also shows how I connected two tables in my database using their related IDs.

### Description

This query gets all the messages from the `chats` table along with the username of the person who sent each message. It also sorts the messages from oldest to newest.

### Explanation

The `chats` table only stores the user's ID and their message, not their actual username. To get the username, I use `WHERE chats.userID = users.userID` to match the ID in both tables. This allows the query to get the correct username for each message.

I also use `ORDER BY chats.ID ASC` to make sure the messages appear in the order they were sent.

---

## HTML Sample

### Sample HTML

```html
<form action="/chat" method="POST">

    <p>{{ error }}</p>

    <div>
        <label for="name">Username:</label>
        <input type="text" id="name" name="user_name" required>
    </div>

    <div>
        <label for="password">Password:</label>
        <input type="password" id="password" name="user_password" required>
    </div>

    <button type="submit">Sign In</button>

    <div>
        <a href="/" class="button">Go back</a>
    </div>

</form>
```

### Why I chose this HTML

I chose this because it is the main Sign In form on my website. It connects the HTML page to my Python backend and allows users to log into their accounts. (or go back to log in if you missclick like somehow)

### Description

This code creates the Sign In form with two input fields for the username and password. It also includes a Sign In button, an area for error messages and a link to return to the homepage.

### Explanation

The `<form>` sends the information to `/chat` using a `POST` request when the user clicks Sign In. The `name` attributes on the input fields allow Flask to access the username and password using `request.form`.

I also used `type="password"` so the password is hidden while being typed. The `required` attribute makes sure the user cannot submit the form without filling in both fields.

---

## CSS Sample

### Sample CSS

```css
:root,
:host {
    --pico-font-family-sans-serif: system-ui, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, Helvetica, Arial, "Helvetica Neue", sans-serif, var(--pico-font-family-emoji);
    --pico-font-family: var(--pico-font-family-sans-serif);
    --pico-line-height: 1.5;
    --pico-font-weight: 400;
    --pico-font-size: 100%;
    --pico-border-radius: 0.25rem;
    --pico-border-width: 0.0625rem;
    --pico-transition: 0.2s ease-in-out;
    --pico-spacing: 1rem;
}
```

### Why I chose this CSS

I chose this section from my `static/stylesheet.css` file because it shows how I set up the general styling for my website using Pico CSS. This saves me from having to write lots of separate CSS for each page. (there is ALOT more CSS in pico CSS so this is just a tiny section)

### Description

This code sets the default styles for the website, including the font, font size, spacing, border thickness, rounded corners and transitions.

BUT I chose pico CSS as it is especially made for websites with forms which mine has alot.

### Explanation

The variables inside `:root` are used across the website, so the different pages have a similar appearance. For example, `--pico-font-family` sets the default font, while `--pico-spacing` controls the spacing used throughout the site.

---

## Javascript sample

### Sample Javascript

```javascript
async function send() {

    if (!msg.value.trim()) return;

    await fetch("/send", {
        method: "POST",
        body: msg.value
    });

    msg.value = "";
}

async function update() {

    const data = await (await fetch("/messages")).json();

    box.value = data.map(r => r.join(" - ")).join("\n");
}

update();
setInterval(update, 1000);
```

### Why I chose this JS

I chose this because it is what makes my chat room update without the user having to refresh the page. It also allows users to send messages to the backend.

### Description

This JavaScript sends messages to the server and regularly checks for new messages to display in the chat box.

### Explanation

The `send()` function first checks if the message is empty using `.trim()`. If it isn't empty, it sends the message to `/send` using a `POST` request and then clears the input field.

The `update()` function gets the messages from `/messages` and converts them into a readable format, showing the username followed by the message. It then displays them inside the chat box.

Finally, `setInterval(update, 1000)` makes the chat check for new messages every second, so the user doesn't need to refresh the page themselves. Although a downside is that it could lag the client once there are alot of chats.

---

## Jinja sample

### Sample Jinja

```html
<p>{{ error }}</p>
```

*(Used with `return render_template("signIn.html", error="Invalid username or password.")` in `app.py`.)*

### Why I chose this Jinja

I chose this because it shows how I used Jinja to display information from my Python code directly on an HTML page.

### Description

This displays an error message on the Sign In page if the user enters an incorrect username or password.

### Explanation

When someone enters the wrong login details, my Python code sends an error message to the Sign In page using `render_template()`. Jinja2 then replaces `{{ error }}` with the actual error message before the page loads.

This means I don't have to code the error message into the HTML.
