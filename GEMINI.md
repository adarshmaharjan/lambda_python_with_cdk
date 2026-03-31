# Lambda Python with CDK Project

This project is an AWS CDK application developed in Python. It demonstrates a simple architectural pattern: a Python Lambda function exposed via a Lambda Function URL.

## Project Overview

- **Cloud Provider:** AWS
- **Infrastructure as Code (IaC):** AWS CDK v2
- **Runtime:** Python 3.9 (Lambda), Python 3.9+ (CDK)
- **Main Components:**
  - **Lambda Function:** A simple "Hello Lambda" handler located in the `lambda/` directory.
  - **Function URL:** The Lambda is configured with a public Function URL (Auth: NONE) for easy access.
  - **CDK Stack:** Defines the Lambda function, its URL, and outputs the resulting URL.

## Directory Structure

- `app.py`: The entry point for the CDK application.
- `lambda_python_with_cdk/`: Contains the infrastructure stack definition.
  - `lambda_python_with_cdk_stack.py`: The core CDK stack defining resources.
- `lambda/`: Contains the source code for the AWS Lambda function.
  - `lambda_function.py`: The Lambda handler logic.
- `tests/`: Unit tests for the infrastructure stack.
- `cdk.json`: Configuration file for the CDK Toolkit.
- `pyproject.toml` & `uv.lock`: Project metadata and dependency management (configured for use with `uv` or `pip`).

## Building and Running

### Prerequisites

- [AWS CLI](https://aws.amazon.com/cli/) configured with appropriate credentials.
- [Node.js](https://nodejs.org/) and [AWS CDK Toolkit](https://docs.aws.amazon.com/cdk/v2/guide/getting_started.html#getting_started_install) (`npm install -g aws-cdk`).
- [Python 3.9+](https://www.python.org/).
- Recommended: [uv](https://github.com/astral-sh/uv) for fast dependency management.

### Local Setup

1. **Activate Virtual Environment:**
   ```bash
   # Using standard venv
   source .venv/bin/activate
   
   # Or using uv
   uv venv && source .venv/bin/activate
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   # For dev dependencies
   pip install -r requirements-dev.txt
   ```

### CDK Commands

- `cdk synth`: Synthesizes the CloudFormation template.
- `cdk deploy`: Deploys the stack to your AWS account.
- `cdk diff`: Compares the local state with the deployed stack.
- `cdk destroy`: Removes the deployed stack.

## Development Conventions

- **Infrastructure:** All AWS resources should be defined within `LambdaPythonWithCdkStack` or specialized constructs in the `lambda_python_with_cdk/` directory.
- **Lambda Logic:** Keep Lambda function logic isolated in the `lambda/` directory. If dependencies are needed for the Lambda, consider using CDK Lambda Layers or a bundling strategy (e.g., `_lambda.PythonFunction` from `@aws-cdk/aws-lambda-python-alpha`).
- **Testing:** Unit tests for infrastructure are located in `tests/unit/`. Use `pytest` to run them.
  ```bash
  pytest
  ```
- **Naming:** Follow standard Python (PEP 8) naming conventions for both infrastructure and application code.
