## LocalChat Design Documents
---
Here is a small description of how LocalChat was made:
---
### Storyboard
<img width="774" height="684" alt="Screenshot 2026-12-14 at 4 13 06 pm" src="https://github.com/user-attachments/assets/4c42ba65-aa38-4949-afb4-62b3345b8316" />
---
### ERD
Dont ask why I used colour for this one
<img width="312" height="189" alt="Screenshot 2026-12-14 at 4 31 56 pm" src="https://github.com/user-attachments/assets/689cd862-4db5-4f9b-8349-7bba8c1aaf2d" />
---
### DFD
<img width="726" height="390" alt="Screenshot 2026-12-14 at 4 54 47 pm" src="https://github.com/user-attachments/assets/b9da05a2-5f00-4bd3-833e-01ae995d5b10" />
---
### Data Dictionary
There were alot more variables i just put in the most important ones
| Variable / Field | Data Type | Format / Example | Description |
| :--- | :--- | :--- | :--- |
| `userID` | Integer | `1` | Unique ID for each user. |
| `user_name` | String | `"Eggy"` | Username entered by the user. |
| `email` | String | `"eggy@gmail.com"` | User's email for signing up. |
| `password` | String | `"subscribe"` | User's account password. |
| `ID` | Integer | `1` | Unique ID to order each message. |
| `message` | String | `"Hey everyone!"` | Text sent in the chat. |
| `results` | List | `[(1, "a@b.com", "pw", "Eggy")]` | Matching user found on login. |
| `rows` | List | `[("Eggy", "Hey!")]` | Messages loaded for the chat box. |
| `error` | String | `"Invalid username or password."` | Message shown on failed login. |
