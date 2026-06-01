from flask import Flask, render_template_string
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

def get_inventory_data():
    conn = mysql.connector.connect(
        host=os.environ.get('DB_HOST'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME'),
    )

    cursor = conn.cursor(dictionary=True)

    query = """
    WITH compress_inventory AS (
        SELECT product_id,
               SUM(change_amount) AS current_stock
        FROM inventory_logs
        GROUP BY product_id
    )
    SELECT p.product_name,
           c.current_stock,
           s.unit_cost_ng,
           p.reorder_level,
           (c.current_stock * s.unit_cost_ng) AS total_inventory_cost
    FROM products p
    JOIN compress_inventory c ON p.product_id = c.product_id
    JOIN supplier_orders s ON p.product_id = s.product_id
    """

    cursor.execute(query)
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result

@app.route('/')
def home():
    data = get_inventory_data()

    html_template = """
    <!DOCTYPE html>
    <html>
        <head>
            <title>Lab Inventory Portal</title>
            <style>
                body {
                    background-color: #f4f7f6;
                    margin: 40px;
                    font-family: Arial, sans-serif;
                }
                h2 {
                    color: #333;
                }
                table {
                    border-collapse: collapse;
                    width: 100%;
                    margin-top: 20px;
                    background: white;
                }
                th, td {
                    padding: 8px;
                    text-align: left;
                    border-bottom: 1px solid #ddd;
                }
                th {
                    background-color: #009879;
                    color: white;
                }
                tr:hover {
                    background-color: #f5f5f5;
                }
                .alert-row { 
                background-color: #ffeaea; 
                color: #c0392b; 
                font-weight: bold; 
                }
                .safe-badge { 
                color: #27ae60; 
                font-weight: bold; 
                }
                .danger-badge { 
                color: #c0392b; 
                text-transform: uppercase; 
                }
            </style>
        </head>
        <body>
            <h2>Live Chemical Inventory Dashboard</h2>
            <table>
                <tr>
                    <th>Chemical Name</th>
                    <th>Current Stock</th>
                    <th>Unit Cost (NGN)</th>
                    <th> Reorder Threshold </th>
                    <th>Total Inventory Value</th>
                    <th>Action Status</th>
                </tr>
                {% for row in inventory %}
                <tr class ="{% if row.current_stock < row.reorder_level %}alert-row{% endif %}">
                    <td>{{ row.product_name }}</td>
                    <td>{{ row.current_stock }}</td>
                    <td>{{ row.unit_cost_ng }}</td>
                    <td>{{ row.reorder_level }}</td>
                    <td>{{ row.total_inventory_cost }}</td>
                    <td> 
                    {% if row.current_stock < row.reorder_level %}
                    <span class='danger-badge'> Reorder Now</span>
                    {% else %}
                    <span class='safe-badge'> Adequate </span>
                    {% endif %}
                    </td>
                </tr>
                {% endfor %}
            </table>
        </body>
    </html>
    """

    return render_template_string(html_template, inventory=data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
 



