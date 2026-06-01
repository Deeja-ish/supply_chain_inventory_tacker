# Survey Inventory

A simple Flask-based lab inventory dashboard that displays chemical inventory status and total inventory cost from a MySQL database.

## Features

- Connects to a MySQL database using environment variables
- Aggregates current stock from `inventory_logs`
- Joins product and supplier order data to calculate inventory value
- Highlights out-of-stock or low-stock items with a reorder alert
- Displays a clean HTML dashboard via Flask

## Requirements

- Python 3.8+
- Flask
- python-dotenv
- mysql-connector-python
- MySQL database

## Setup

1. Clone or download the project.
2. Create a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install flask python-dotenv mysql-connector-python
```

4. Create a `.env` file in the project root with your database credentials:

```text
DB_HOST=localhost
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_NAME=your_db_name
```

## Database Expectations

The app expects these tables and columns in your MySQL database:

- `inventory_logs`
  - `product_id`
  - `change_amount`

- `products`
  - `product_id`
  - `product_name`
  - `reorder_level`

- `supplier_orders`
  - `product_id`
  - `unit_cost_ng`

The dashboard uses a query that sums `change_amount` per `product_id` to compute current stock and then joins that with product and supplier order information.

## Run the App

Start the Flask app with:

```powershell
python app.py
```

Then open your browser at `http://127.0.0.1:5000/`.

## Notes

- The app currently renders HTML directly using `render_template_string`.
- For production use, consider moving templates to `templates/`, improving error handling, and securing database credentials.
