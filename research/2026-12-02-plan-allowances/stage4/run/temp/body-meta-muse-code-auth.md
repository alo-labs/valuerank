> PROVENANCE: text extracted from raw bytes archived by a plain HTTP GET (no JS executed) at 2026-12-02T15:15:21Z UTC; sha256 8b513e9779087f517a785d4e906c2ed8a9df1b5e9fc3fb2ba127aa437a5444ba; source https://dev.meta.ai/docs/muse-code/auth. Headless crawl was blocked; no challenge was solved or bypassed.

Skip to content

Contact Sales
Login

Documentation

Start here

Overview

Quickstart

Authentication

Pricing and rate limits

SDKs and libraries

Capabilities

Tool calling

Search grounding

Computer use

Media understanding

File handling

Reasoning

Structured output

Caching and token counting

API-hosted models

All models

Choose a model

Muse Wonder

Muse Spark

Muse Ember

Muse Image

Muse Voice Transcribe

Segment Anything Model

Segment Anything Model
Overview

Segmenting with prompts

Reading segmentation output

Client libraries

Open-weight models

Overview

Muse Spark Open

Muse Spark Open
Overview

Get the model

Prompting guide

Recommended settings

Run inference

Hardware platforms

Post-training

Muse Glimmer

Muse Glimmer
Overview

Get the model

Prompting guide

Quantization

Speculative decoding

Run inference

Hardware platforms

Post-training

Protocols

Choosing an API

Responses API

Chat Completions API

Messages API

Cookbook

All recipes

Meta Model API

Meta Model API
API fundamentals

Agent patterns

Use cases

Building with Muse Code

Muse Image

Muse Voice Transcribe

Segment Anything Model

Muse Ember

Open-weight models

Open-weight models
Run locally

Post-training

Muse Code

Overview

Authentication and billing

Subscriptions

Permissions and safety

Working with the agent

Create 3D assets

Workflows

Session messaging

Rewind a conversation

Configuration and context

Extending and automating

Custom agents

Changelog

Agent guides

Coding agents

Agent frameworks

API reference

Introduction

Error handling

Responses

Responses
Overview

Create a response

Retrieve a response

Delete a response

Cancel a response

Count input tokens

Schemas

Chat completions

Chat completions
Overview

Create a chat completion

Schemas

Messages

Messages
Overview

Create a message

Count tokens

Schemas

Files

Files
Overview

Upload a file

List files

Retrieve a file

Retrieve file content

Delete a file

Schemas

Images

Images
Overview

Generate an image

Edit an image

Schemas

Voice

Voice
Overview

Transcribe a recording

Transcribe in realtime

Schemas

Models

Models
Overview

List models

Retrieve a model

Schemas

Status

Help

Help Center

# Authentication and billing

Muse Code needs a Meta credential before it can call the model. On first run it prompts you to choose how to authenticate: a browser sign-in or an API key. For scripts and CI, use an API key.

## Sign in

The first time you run Muse Code, start it in your project:

bash

muse

On first run, Muse Code prompts you to authenticate and offers two options:

- 
Sign in with your browser: opens your web browser to approve the session, then returns you to the terminal.

- 
Paste an API key: paste a Meta API key directly, without the browser flow.

Muse Code stores the credential for you and resumes where you stopped. Reopen these options any time from an interactive session with /login.

MMA accounts need an API key

Meta Managed Account (MMA) users, who sign up through Business & Enterprise on the Model API sign-in screen, must authenticate with an API key: MMA accounts can't use the browser sign-in flow. Choose Paste an API key at first run, or set META_API_KEY in your environment as shown in Use an API key.

## Use an API key

For a non-interactive environment, or to avoid the browser flow, authenticate with an API key. Set it in the environment:

bash

export META_API_KEY="<your-key>"

Or store it with:

bash

muse auth set

An API key always takes priority over a browser sign-in. Muse Code uses META_API_KEY if set, then a stored key, and only then a stored browser session. If an environment key hides a browser session you created, Muse Code tells you.

## Authenticate in CI

A pipeline has no browser, so provide META_API_KEY in the environment (from your CI secret store):

bash

META_API_KEY="$MUSE_KEY" muse exec "Run the test suite and summarize failures."

See headless and CI for non-interactive runs.

## Sign out

Remove the stored Meta credential with:

bash

muse logout

muse logout clears the stored browser session and any stored key. It does not unset a META_API_KEY you exported in your environment. Remove that from your shell or secret store separately.

## Billing and plans

Muse Code supports pay-as-you-go billing and a monthly subscription. Every subscription plan includes 3D asset creation. It isn't available with pay-as-you-go API keys.

The setup and payment details below cover pay-as-you-go billing.

### Billing setup

With pay-as-you-go billing, reasoning-model requests are billed for the tokens they consume. For step-by-step instructions, see how to set up billing and download invoices in the Help Center.

### How to add payment

A team admin needs to complete two steps:

- 
Add a payment method. Go to Billing and add a payment method. See How to set up billing for detailed instructions.

- 
Create an API key. See Authentication for instructions.

Only team admins can manage payment methods and business information.

### How billing works

Pay-as-you-go reasoning-model requests are billed for:

- 
Input tokens: your prompt, system instructions, and conversation history.

- 
Output tokens: the text the model generates. Output tokens typically cost more than input tokens.

Costs may vary by model. For current per-model rates, see Pricing and rate limits.

What counts as a token

A token is roughly 3–4 characters of English text. Non-English text and code often use more tokens per word, so equivalent requests can cost more depending on the language and content type. Use the Usage dashboard to see how many tokens your requests consume.

### When you're charged

Charges accrue as you use the API. Your payment method is charged in one of two situations:

- 
Payment threshold reached. Whenever your current balance reaches your payment threshold amount, your payment method is charged for that amount. As you make successful payments, your payment threshold may be raised until your account reaches a final threshold amount.

- 
Monthly bill date. Any remaining balance is automatically charged on the first of each month.

If you have a current balance, you can use Pay now on the Billing page to make an early payment before you reach your payment threshold or monthly bill date.

## Next steps

- 
Start your first session in the overview.

- 
Set your default model and preferences in configuration and context.

On this page
