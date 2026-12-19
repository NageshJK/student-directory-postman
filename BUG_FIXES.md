# Bug fixes and regression checks

The following issues have been fixed:

- `GET /api/students?branch=CSE` now reads the query parameter and returns only CSE students.
- `PUT /api/students/<id>` persists the `semester` field.
- The React form sends the API's expected lowercase `name` property.
- `DELETE /api/students/<missing-id>` returns 404 with a not-found error.

Run the backend regression tests from the project root:

```powershell
python -m unittest discover -s backend -p "test_*.py"
```

Build the frontend from the project root:

```powershell
npm --prefix frontend run build
```
