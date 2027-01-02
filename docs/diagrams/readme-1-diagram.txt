Pipeline/
│
├── airflow/
│   ├── dags/                     # Airflow DAGs
│   │   └── customer_pipeline.py
│   ├── data/
│   ├── log/
│   └── airflow.cfg
│
├── my_project/                   # DBT models
│   ├── models/
│   │   ├── my_first_dbt_model.sql
│   │   ├── anomalies.sql
│   │   ├── top_customers.sql
│   │   └── product_category_sales.sql
│   └── dbt_project.yml
│
├── analytics/                    # SQL reports & notebooks
│   └── sample_reports.sql
│
├── Dashboards                    # Streamlit dashboard + screenshots
│   └── app.py
│
├── README.md                     # Project story, architecture diagrams
└── docs/                         # ERD & pipeline diagrams (png/drawio)
