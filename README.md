# User Profile Card Generator

A responsive profile-card generator built with **Python, Flask, HTML, CSS and JavaScript Fetch API**. Users submit their name, a short bio and an image URL. Flask validates the JSON request and returns a profile object; the browser builds a styled card from that server response without reloading the page.

## Features

- Form fields for name, bio and profile image URL.
- Sends JSON to `POST /profile` using `fetch()`.
- Server-side validation for required fields, bio length and HTTPS image URL.
- Clear field-level and general error messages.
- Displays the generated card using the JSON returned by Flask.
- Uses DOM methods and `textContent` to display user text safely (HTML is not executed).
- Responsive design for desktop and mobile.

## Project structure

```text
user-profile-card-generator/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── screenshots/
    ├── valid-submission.png
    └── invalid-submission.png
```

## Requirements

- Python 3.9 or newer
- pip
- A modern web browser
- Internet access for loading a remote profile image

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/user-profile-card-generator.git
cd user-profile-card-generator
```

Or download and extract the ZIP, then open the extracted folder in VS Code.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal session and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Flask app

```bash
python app.py
```

On Windows, if `python` is not recognized, try `py app.py`.

Open http://127.0.0.1:5000 in your browser. Stop the server with `Ctrl + C`.

## API documentation

### `POST /profile`

Send a JSON request:

```json
{
  "name": "Alex Morgan",
  "bio": "Designer, learner and coffee enthusiast.",
  "image_url": "https://example.com/profile.jpg"
}
```

Successful response: HTTP `201 Created`.

```json
{
  "message": "Profile created successfully.",
  "profile": {
    "name": "Alex Morgan",
    "bio": "Designer, learner and coffee enthusiast.",
    "image_url": "https://example.com/profile.jpg"
  }
}
```

Invalid input returns HTTP `400 Bad Request` with an `error` message and a `fields` object describing field-level errors.

## Validation rules

- Name is required and must be 80 characters or fewer.
- Bio is required and must be 250 characters or fewer.
- Image URL is required and must be a valid URL beginning with `https://`.
- Validation is performed by Flask, not only by browser-side JavaScript.

## Test the requirements

### Test 1: Valid submission

Enter a name, a short bio and an HTTPS image URL, for example:

- Name: `Alex Morgan`
- Bio: `Designer, learner and coffee enthusiast.`
- Image URL: `https://images.unsplash.com/photo-1535713875002-d1d0cf377c4f?w=400`

Select **Generate profile card**. A card should appear below the form. The browser renders the `profile` object returned by the server.

Take a screenshot and save it as `screenshots/valid-submission.png`.

### Test 2: Invalid submission

Try one or more invalid values, such as:

- Empty name
- Empty bio
- Bio longer than 250 characters
- Image URL: `http://example.com/photo.jpg` (HTTP, not HTTPS)

The page should display clear validation errors. The backend responds with HTTP 400.

Take a screenshot and save it as `screenshots/invalid-submission.png`.

### Test 3: Confirm server-side validation

With the Flask app running, open a second PowerShell terminal and send an invalid request:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/profile -ContentType "application/json" -Body '{"name":"","bio":"Hello","image_url":"http://example.com/photo.jpg"}'
```

The request should return HTTP 400 with an error message. PowerShell may display the response body inside its error details.

### Test 4: Confirm HTML is displayed as text

Enter this exact bio:

```html
<b>hi</b>
```

Generate the card. The card should show the literal text `<b>hi</b>`, not bold text. This is implemented using `textContent`, not `innerHTML`.

## Screenshots

Add your actual screenshots after running the app:

- `screenshots/valid-submission.png` — generated card after a valid form submission.
- `screenshots/invalid-submission.png` — visible validation errors after an invalid submission.

The ZIP includes preview placeholders to show where screenshots belong. Replace them with real screenshots before submitting.

## GitHub submission

1. Create a new GitHub repository named `user-profile-card-generator`.
2. Set repository visibility to **Public**.
3. Upload the contents of this project folder (not the ZIP file itself).
4. Include `app.py`, `requirements.txt`, `README.md`, `templates/`, `static/` and both screenshot files.
5. Do not upload `.venv/` or `__pycache__/`.
6. Open the public repository page and confirm that the README and screenshots are visible.

## Technologies used

Python · Flask · HTML5 · CSS3 · JavaScript Fetch API
