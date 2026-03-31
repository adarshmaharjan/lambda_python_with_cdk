# Welcome to your CDK Python project

This is a blank project for CDK development with Python.

The `cdk.json` file tells the CDK Toolkit how to execute your app.

This project is set up like a standard Python project. We recommend using [uv](https://github.com/astral-sh/uv) for dependency management, but standard `pip` and `venv` are also supported.

## Local Setup

### Using uv (Recommended)

To create a virtual environment and install dependencies using `uv`:

```bash
uv venv
source .venv/bin/activate
uv sync
```

### Using standard venv and pip

To manually create a virtualenv on MacOS and Linux:

```bash
python3 -m venv .venv
```

After the init process completes and the virtualenv is created, you can use the following step to activate your virtualenv.

```bash
source .venv/bin/activate
```

If you are a Windows platform, you would activate the virtualenv like this:

```powershell
.venv\Scripts\activate.bat
```

Once the virtualenv is activated, you can install the required dependencies.

```bash
pip install -r requirements.txt
```

## Working with CDK

At this point you can now synthesize the CloudFormation template for this code.

```bash
cdk synth
```

To add additional dependencies, for example other CDK libraries:

- **uv:** Use `uv add <package-name>`
- **pip:** Add them to your `requirements.txt` file and rerun `pip install -r requirements.txt`.

## Useful commands

- `cdk ls` list all stacks in the app
- `cdk synth` emits the synthesized CloudFormation template
- `cdk deploy` deploy this stack to your default AWS account/region
- `cdk diff` compare deployed stack with current state
- `cdk docs`compare deployed stack with current state
- `cdk docs` open CDK documentation

Enjoy!
