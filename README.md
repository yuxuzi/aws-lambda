# AWS SAM serverless HTTP API

A reference pack provided by the pytemplate-hub maintainer. Adapted from
[aws-samples/cookiecutter-aws-sam-python](https://github.com/aws-samples/cookiecutter-aws-sam-python) (MIT-0);
not affiliated with or endorsed by its authors.

A serverless HTTP API for AWS: an API Gateway HTTP API and a Python Lambda function that uses Powertools for
AWS Lambda (Logger, Tracer, Metrics, and a typed route resolver) and a Pydantic v2 model for parsing requests.
Tests call the handler in process with a fake Lambda context, so the checks need no AWS account, SAM CLI, or
Docker.

## What you get

Generated project with `-p sam`:

```text
my-app/
  pyproject.toml          # uv_build, ruff, strict mypy, pytest
  template.yaml           # SAM: HttpApi, function, events, outputs
  samconfig.toml          # sam build and sam deploy defaults
  events/                 # sample HTTP API (payload 2.0) events
  README.md  AGENTS.md  CLAUDE.md  .gitignore
  my_app/
    app.py                # Lambda handler: routes, Pydantic models, Powertools
    requirements.txt      # runtime dependencies that sam build packages
  tests/                  # handler tests with a fake Lambda context
```

With the `dynamodb` component, the tree also gains two sample events and `tests/test_items.py`, and the
template gains a `SimpleTable` and the function's CRUD policy.

## Profiles and components

| Kind | Id | Status | What it adds |
| --- | --- | --- | --- |
| Profile | `sam` | stable | HTTP API, Python 3.12 or 3.13 Lambda, Powertools, Pydantic v2, offline tests |
| Component | `dynamodb` | stable | `boto3`, a DynamoDB-backed item resource, `SimpleTable`, CRUD policy, moto tests |

## Supported Python versions

The profile supports Python 3.12 and 3.13, because those are the versions the pack selects for the Lambda
runtime (`python3.12` and `python3.13`). The template takes the runtime from the `python_version` answer. Later
runtimes are left out until you verify that AWS lists them and that the dependencies install on them. The
generated checks run on the Python that `uv` selects for the project.

## Create a project

```bash
uvx pytemplate-uv@latest create my-app -p sam --template gh:yuxuzi/aws-lambda --template-ref v1.0.0 -y
```

Add the DynamoDB example with `-c dynamodb`.

## Build and deploy

These steps are not run by the checks. They need the AWS SAM CLI, Docker is not required for `sam build`
with the default Python builder, and AWS credentials:

```bash
sam build
sam deploy --guided
```

The generated `README.md` lists the routes and the deployment notes.

## What the generated checks run

The lifecycle runs, in order: `uv sync`, `uv run ruff check .`, `uv run ruff format --check .`,
`uv run mypy <package> tests`, and `uv run pytest`. The tests are offline and call the handler in process.
They do not run `sam build`, `sam validate`, `sam local`, or `sam deploy`, do not call AWS, and do not test the
HTTP API's behaviour in API Gateway itself.

## Customizing

Fork the repository or copy the profile, edit the files under `sam/template/`, and tag your own version.
Keep `pytemplate-pack.toml`, `copier.yml`, `questions.yml`, `components/*.toml`, and `sam/profile.toml`
consistent with the template files.

## License

The pack is MIT under yuxuzi: see [LICENSE](LICENSE). The source is MIT-0; this pack's license is the plain
MIT license under yuxuzi, as the pack brief directs. The generated project's license is the `license` answer
you give when creating it.
