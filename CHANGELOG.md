# Changelog

All notable changes to this pack are recorded here.

## 1.0.0

- Initial release: one `sam` profile (API Gateway HTTP API, a Python 3.12 or 3.13 Lambda function with
  Powertools for AWS Lambda and Pydantic v2, sample events, offline unit tests with a fake Lambda
  context) and one optional component, `dynamodb` (SimpleTable, CRUD policy, moto-backed tests).
- Adapted from aws-samples/cookiecutter-aws-sam-python (MIT-0); rewritten for uv, current Powertools,
  Pydantic v2, and typed code. The pack's license is plain MIT under yuxuzi, as the source is MIT-0.
