<div align="center">

<img src="website/favicon.svg" alt="czepiel.dev raccoon logo" width="96"/>

# czepiel.dev

### Learning AWS by shipping it.

[![Deploy](https://img.shields.io/github/actions/workflow/status/filekk/czepiel-dev/deploy.yml?branch=main&style=for-the-badge&label=deploy)](https://github.com/filekk/czepiel-dev/actions/workflows/deploy.yml)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fczepiel.dev&style=for-the-badge&label=czepiel.dev)](https://czepiel.dev)
[![AWS Certified Solutions Architect – Associate](https://img.shields.io/badge/AWS%20Certified-SAA--C03-FF9900?style=for-the-badge)](https://www.credly.com/badges/49116c60-005f-4b99-bd33-87f067e0293f/public_url)

[![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge)](https://aws.amazon.com/)
[![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white)](https://www.terraform.io/)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

My portfolio and my take on the Cloud Resume Challenge: a static site on AWS with a serverless visitor counter, where every resource is defined in Terraform and every push to `main` deploys itself.

[Live site](https://czepiel.dev) · [Write-up on dev.to](https://dev.to/filekk/from-reverse-engineering-ais-terraform-to-writing-my-own-k2p)

</div>

---

## Architecture

```mermaid
%%{init: {"flowchart": {"rankSpacing": 28, "nodeSpacing": 30, "padding": 8}}}%%
flowchart TB
  subgraph deploy ["Every push to main"]
    direction LR
    push([git push]) --> gha[GitHub Actions<br/>OIDC role] --> tf[Terraform<br/>apply]
  end

  subgraph visit ["One visit, two requests"]
    direction LR
    browser([Browser]) -->|HTTPS| cf[CloudFront<br/>TLS via ACM] -->|OAC| s3[(S3<br/>private bucket)]
    browser -->|POST /count| api[API Gateway<br/>HTTP API] --> lambda[Lambda<br/>Python] --> ddb[(DynamoDB<br/>on-demand)]
  end

  deploy -. provisions, syncs, invalidates .-> visit
```

- **The page** is served by CloudFront from a private S3 bucket that only CloudFront can read (Origin Access Control).
- **The visitor counter** is a separate request: API Gateway calls a Lambda that increments a counter in DynamoDB. The browser counts itself once per session - CORS allows calls only from czepiel.dev, and API Gateway throttling caps how fast anyone can bump the number.

## How a deploy works

1. A push to `main` starts the workflow, which assumes an AWS role through **OIDC**: no access keys are stored in GitHub.
2. It builds the CSS, then runs **`terraform apply`** (remote state in S3) to create or update every resource.
3. It **stamps the page** with values read back from what was just deployed: commit, branch and time, plus regions, the Lambda runtime and the API endpoint from Terraform outputs. If any placeholder is left unstamped, the deploy fails.
4. It syncs `website/` to S3 and invalidates the CloudFront cache.

That is why the "This site on AWS" panel on the website shows real values - nothing in it is typed by hand.

## Repository layout

```
.github/workflows/deploy.yml   build, terraform apply, stamp, sync
backend/lambda_function.py     visitor counter
infra/main.tf                  every AWS resource built by Terraform
src/input.css                  Tailwind source for website/style.css
website/                       the static site that gets deployed
```

---

<div align="center">

<a href="https://www.credly.com/badges/49116c60-005f-4b99-bd33-87f067e0293f/public_url"><img src="https://images.credly.com/size/110x110/images/0e284c3f-5164-4b21-8660-0d84737941bc/image.png" alt="AWS Certified Solutions Architect – Associate (SAA-C03), verify on Credly" width="72"/></a>

[czepiel.dev](https://czepiel.dev) · [LinkedIn](https://www.linkedin.com/in/filip-czepiel) · [Credly](https://www.credly.com/badges/49116c60-005f-4b99-bd33-87f067e0293f/public_url)

</div>
