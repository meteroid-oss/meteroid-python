# Meteroid Python SDK

The official Python SDK for [Meteroid](https://meteroid.com), the open-source billing and pricing platform. Meteroid manages subscriptions, usage-based billing and metering, invoicing and revenue analytics; this library calls its REST API and verifies its webhooks, against Meteroid Cloud (`https://api.meteroid.com`) or a self-hosted instance.

[Website](https://meteroid.com) · [Documentation](https://docs.meteroid.com) · [API reference](https://docs.meteroid.com/api-reference) · [Meteroid on GitHub](https://github.com/meteroid-oss/meteroid)

This is the SDK of Meteroid's API v2 (`/api/v2`), from 1.0.0. The API v1 SDK is maintained on the [`v1` branch](https://github.com/meteroid-oss/meteroid-python/tree/v1), released as 0.x.

## Installation

```sh
pip install meteroid
```

Python 3.10 or newer. The SDK depends on `httpx` only and is fully typed. Every method of the API
is listed in [api.md](api.md).

## Usage

```python
from meteroid import Meteroid

client = Meteroid(api_key="your-api-key")

add_on = client.add_ons.retrieve("id_or_code")
print(add_on)
```

Without `api_key`, the client reads `METEROID_API_KEY`, and `METEROID_BASE_URL`
overrides the default base URL (required, or `base_url=`, when the API has none). Every argument
is a keyword argument. The constructor also takes `base_url`, `timeout`,
`max_retries`, `default_headers`, `http_client` (an `httpx.Client` of yours), `middleware`, and
the credentials the API accepts (`token_provider`, `basic_auth`, `api_keys`). Close the client,
or use it as a context manager, to release its connections.

`AsyncMeteroid` has the same resources for asyncio:

```python
from meteroid import AsyncMeteroid

async with AsyncMeteroid() as client:
    add_on = await client.add_ons.retrieve("id_or_code")
```

## Requests

The fields of a JSON, form or multipart request body are keyword arguments, next to the query and
header parameters; path parameters come first:

```python
client.cancellation_flow.submit_reason("id", reason="reason")
```

An optional argument left out is not sent; `None` sends `null` where the API accepts it. An enum
argument takes the enum or its value as a string. A model argument also takes its JSON as a
dict, typed by the model's `...Param` `TypedDict`. Other bodies (lists, unions, binary files) are
one `body` argument.

Every method also takes, for that request only, `extra_headers=`, `extra_query=`, `extra_body=`
(merged into the body), `timeout=` and `max_retries=`. These headers, like `default_headers`, win
over the client's credentials.

## Models

Models are keyword-only dataclasses with `from_dict`/`to_dict`. In models only requests send
and in PATCH bodies, an optional field that accepts `null` defaults to `UNSET` (from
`meteroid.models`): it is left out of the request, while `None` sends `null`. In models
responses carry too it is simply `None` when absent or `null`, and `None` is left out of the
request; the keyword arguments of methods still send `null` for `None`. A field holding a string or an object, such as an expandable id, is typed `str | Model`.
A discriminated union is the union of its variant models (`Circle | Square | UnknownVariant`),
decoded into the variant the tag names; when its variants share fields, it is a model holding the
discriminator and the variant, and passing `content=` alone fills in the tag.

Properties the API added after this SDK was generated are kept in `extra_fields` (and read
as attributes at runtime), and sent back when the model is serialized. A property named
after a model member, such as `extra_fields` or `to_dict`, gets a trailing `_`.

## Pagination

List methods return their first page, which is also the response of the request: a
subclass of the response model, such as `AddOnsListPage` (in `meteroid.api`),
whose properties are read on the page. Iterating it walks every item of every page,
fetching the next ones on demand:

```python
for add_on in client.add_ons.list():
    print(add_on)

page = client.add_ons.list()
print(page.next_cursor)  # a property of the response
page.items  # this page's items
if page.has_next_page():
    page = page.get_next_page()
for page in client.add_ons.list().iter_pages():
    print(len(page.items))
```

A response property named like a paging member (`items`, `has_next_page`, `get_next_page`,
`iter_pages` or `body`) is read on `page.body`, the response as decoded.

With the async client, `async for item in client.add_ons.list()` walks the items, and
`page = await client.add_ons.list()` returns the first page, whose `get_next_page()` is
awaited and `iter_pages()` walked with `async for`.

## Downloads

A binary response comes as a `BinaryResponse`, its body unread until you consume it: `read()`
gives the bytes, `iter_bytes()` the chunks as they arrive and `write_to_file(path)` streams them
to disk. Use it in a `with` block when the body may be left unread:

```python
content = client.credit_notes.download_pdf("id").read()

with client.credit_notes.download_pdf("id") as response:
    response.write_to_file("download.bin")
```

An error status raises before any body, retries end once the headers arrive, and the timeout
applies to each read, not to the whole download.

Multipart bodies take `Upload(content, filename, content_type)` files, and binary bodies bytes or
file objects.

## Raw responses

Prefix a call with `with_raw_response` for the HTTP response next to the decoded result:

```python
response = client.with_raw_response.add_ons.retrieve("id_or_code")
print(response.status_code, response.headers, response.request_id)
add_on = response.parse()
```

## Errors

Every error derives from `MeteroidError`. A non-2xx response raises an `APIStatusError`
subclass named after its status (`BadRequestError`, `AuthenticationError`,
`PermissionDeniedError`, `NotFoundError`, `ConflictError`, `UnprocessableEntityError`,
`RateLimitError`, `InternalServerError`), whose `body` is the error response decoded into its
schema (its JSON when the API declares none) and `request_id` the id to quote to support.

```python
from meteroid import APIConnectionError, APITimeoutError, NotFoundError

try:
    client.add_ons.retrieve("id_or_code")
except NotFoundError as error:
    print(error.status_code, error.request_id, error.body)
except APITimeoutError:
    ...  # the request timed out, after retries
except APIConnectionError:
    ...  # no response, after retries
```

A successful response that does not decode raises `APIResponseValidationError`.

## Retries and timeouts

Connection errors, timeouts, 408, 429 and 5xx responses are retried twice with exponential
backoff, honoring `Retry-After`, when replaying the request is safe: for idempotent methods
and requests with an `Idempotency-Key` header. A 429 is retried whatever the method, as the
server refused the request. Requests time out after
60 seconds.

```python
client = Meteroid(max_retries=5, timeout=20.0)
client.with_options(max_retries=0).add_ons.retrieve("id_or_code")
client.add_ons.retrieve("id_or_code", timeout=5.0, max_retries=0)  # for one call
```

## Middleware

`middleware=[...]` wraps every HTTP attempt: a callable receiving the `httpx.Request` and
`next`, returning an `httpx.Response`, to cache, log or sign requests.

_Generated by [perseid](https://github.com/meteroid-oss/perseid)._
