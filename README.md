# stripe-etl-lambda
Event-driven serverless ETL(Extract, Transform &amp; Load) pipeline that automatically processes Stripe transactions as soon as a file is uploaded to S3, transforming the data and storing both raw and processed CSVs.


stripe_etl_pipeline/
│
├── validator/                  # Validator Lambda
│   ├── lambda_function.py      # Lambda handler
│   ├── validator.py            # Validation logic
│   └── requirements.txt
│
├── transformer/                # Transformer Lambda
│   ├── lambda_function.py
│   ├── transformer.py          # Transformation logic
│   └── requirements.txt
│
├── loader/                     # Loader Lambda
│   ├── lambda_function.py
│   ├── loader.py               # Upload to data warehouse
│   └── requirements.txt
│
├── shared/                     # Shared code across Lambdas
│   ├── utils.py                # e.g., S3 helpers, logging setup
│   └── config.py
│
├── tests/                      # Unit tests for each Lambda
│
├── terraform/                  # Infrastructure as Code
│   └── main.tf
│
└── README.md