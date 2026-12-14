# LocalChat Design Documents

This page shows the main design documents for LocalChat.

## Storyboard

![LocalChat storyboard](https://github.com/user-attachments/assets/4c42ba65-aa38-4949-afb4-62b3345b8316)

## ERD

I used colour to make this one easier to read.

![LocalChat ERD](https://github.com/user-attachments/assets/689cd862-4db5-4f9b-8349-7bba8c1aaf2d)

## DFD

![LocalChat DFD](https://github.com/user-attachments/assets/b9da05a2-5f00-4bd3-833e-01ae995d5b10)

## Data Dictionary

This table includes the most important variables; there are more in the code.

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
