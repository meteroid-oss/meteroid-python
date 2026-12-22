# Changelog

## [2.8.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.7.0...v2.8.0) (2026-12-22)


### Bug Fixes

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#59](https://github.com/meteroid-oss/meteroid-python/issues/59)) ([d18d90c](https://github.com/meteroid-oss/meteroid-python/commit/d18d90c30961d6a3ae4a1fa2b51459c3a4dcc176))

## [2.7.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.6.0...v2.7.0) (2026-12-20)


### Features

* **api:** add `GET /api/v2/customers/{id_or_external_id}/payment-method-options`, `POST /api/v2/customers/{id_or_external_id}/payment-method-setups` ([6c7dcc0](https://github.com/meteroid-oss/meteroid-python/commit/6c7dcc03be390c4828596d39cafb195fafd13b1f))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#57](https://github.com/meteroid-oss/meteroid-python/issues/57)) ([6c7dcc0](https://github.com/meteroid-oss/meteroid-python/commit/6c7dcc03be390c4828596d39cafb195fafd13b1f))

## [2.6.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.5.0...v2.6.0) (2026-12-17)


### Features

* **api:** update `POST /api/v2/customers/{id_or_external_id}/portal-token` ([c714f6b](https://github.com/meteroid-oss/meteroid-python/commit/c714f6b7567681a6e991ef4b49ce356fcc553996))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#55](https://github.com/meteroid-oss/meteroid-python/issues/55)) ([c714f6b](https://github.com/meteroid-oss/meteroid-python/commit/c714f6b7567681a6e991ef4b49ce356fcc553996))

## [2.5.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.4.0...v2.5.0) (2026-12-17)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#53](https://github.com/meteroid-oss/meteroid-python/issues/53))
* **api:** `GET /api/v2/webhooks/events`: added `#/components/schemas/InvoiceMarkedUncollectibleEvent` to the `data/items/` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v2/webhooks/events/{id}`: added `#/components/schemas/InvoiceMarkedUncollectibleEvent` to the response body `oneOf` list for the response status `200`

### Features

* **api:** `GET /api/v2/webhooks/events/{id}`: added `#/components/schemas/InvoiceMarkedUncollectibleEvent` to the response body `oneOf` list for the response status `200` ([afab1f8](https://github.com/meteroid-oss/meteroid-python/commit/afab1f8dde5a6bc8beb298260130852f0dac6c81))
* **api:** `GET /api/v2/webhooks/events`: added `#/components/schemas/InvoiceMarkedUncollectibleEvent` to the `data/items/` response property `oneOf` list for the response status `200` ([afab1f8](https://github.com/meteroid-oss/meteroid-python/commit/afab1f8dde5a6bc8beb298260130852f0dac6c81))
* **api:** update `GET /api/v2/webhooks/endpoints`, `GET /api/v2/webhooks/endpoints/{id}`, `GET /api/v2/webhooks/events`, `GET /api/v2/webhooks/events/{id}`, `PATCH /api/v2/webhooks/endpoints/{id}` and 3 more ([afab1f8](https://github.com/meteroid-oss/meteroid-python/commit/afab1f8dde5a6bc8beb298260130852f0dac6c81))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#53](https://github.com/meteroid-oss/meteroid-python/issues/53)) ([afab1f8](https://github.com/meteroid-oss/meteroid-python/commit/afab1f8dde5a6bc8beb298260130852f0dac6c81))

## [2.4.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.3.0...v2.4.0) (2026-12-17)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#51](https://github.com/meteroid-oss/meteroid-python/issues/51))
* **api:** `DELETE /api/v2/subscriptions/{id_or_external_id}/schedule/{id}`: api path removed without deprecation
* **api:** `GET /api/v2/subscriptions/{id_or_external_id}/phases`: api path removed without deprecation
* **api:** `GET /api/v2/subscriptions/{id_or_external_id}/schedule`: api path removed without deprecation
* **api:** `POST /api/v2/licenses/{id}/offline`: api path removed without deprecation
* **api:** `POST /api/v2/subscriptions/{id_or_external_id}/phases`: api path removed without deprecation
* **api:** `POST /api/v2/subscriptions/{id_or_external_id}/phases/preview`: api path removed without deprecation

### Features

* **api:** `DELETE /api/v2/subscriptions/{id_or_external_id}/schedule/{id}`: api path removed without deprecation ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** `GET /api/v2/subscriptions/{id_or_external_id}/phases`: api path removed without deprecation ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** `GET /api/v2/subscriptions/{id_or_external_id}/schedule`: api path removed without deprecation ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** `POST /api/v2/licenses/{id}/offline`: api path removed without deprecation ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** `POST /api/v2/subscriptions/{id_or_external_id}/phases/preview`: api path removed without deprecation ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** `POST /api/v2/subscriptions/{id_or_external_id}/phases`: api path removed without deprecation ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** add `DELETE /api/v2/subscriptions/{id_or_external_id}/scheduled-changes/{id}`, `GET /api/v2/subscriptions/{id_or_external_id}/scheduled-changes`, `GET /api/v2/subscriptions/{id_or_external_id}/timeline`, `POST /api/v2/licenses/{id}/sign-offline`, `POST /api/v2/subscriptions/{id_or_external_id}/timeline` and 1 more ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#51](https://github.com/meteroid-oss/meteroid-python/issues/51)) ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))
* **api:** update the API definitions ([8a05897](https://github.com/meteroid-oss/meteroid-python/commit/8a0589734cf99b933cf509ad78a1222fff4c7f34))

## [2.3.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.2.0...v2.3.0) (2026-12-13)


### Bug Fixes

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#49](https://github.com/meteroid-oss/meteroid-python/issues/49)) ([e961d33](https://github.com/meteroid-oss/meteroid-python/commit/e961d3324f0267d65e8eb228de54779e36fecea6))

## [2.2.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.1.0...v2.2.0) (2026-12-11)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#47](https://github.com/meteroid-oss/meteroid-python/issues/47))
* **api:** `GET /api/v2/metrics`: removed the required property `data/items/counts_money` from the response with the `200` status
* **api:** `GET /api/v2/metrics/{id_or_code}`: removed the required property `counts_money` from the response with the `200` status
* **api:** `GET /api/v2/pricing-pages/{family}`: removed the required property `cards/items/price/levels/counts_money` from the response with the `200` status
* **api:** `GET /api/v2/webhooks/events`: added `#/components/schemas/InvoiceFinalizeFailedEvent` to the `data/items/` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v2/webhooks/events`: removed the required property `data/items/oneOf[#/components/schemas/MetricArchivedEvent]/data/counts_money` from the response with the `200` status
* **api:** `GET /api/v2/webhooks/events`: removed the required property `data/items/oneOf[#/components/schemas/MetricCreatedEvent]/data/counts_money` from the response with the `200` status
* **api:** `GET /api/v2/webhooks/events`: removed the required property `data/items/oneOf[#/components/schemas/MetricUpdatedEvent]/data/counts_money` from the response with the `200` status
* **api:** `GET /api/v2/webhooks/events/{id}`: added `#/components/schemas/InvoiceFinalizeFailedEvent` to the response body `oneOf` list for the response status `200`
* **api:** `GET /api/v2/webhooks/events/{id}`: removed the required property `oneOf[#/components/schemas/MetricArchivedEvent]/data/counts_money` from the response with the `200` status
* **api:** `GET /api/v2/webhooks/events/{id}`: removed the required property `oneOf[#/components/schemas/MetricCreatedEvent]/data/counts_money` from the response with the `200` status
* **api:** 8 more breaking changes

### Features

* **api:** `GET /api/v2/metrics/{id_or_code}`: removed the required property `counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/metrics`: removed the required property `data/items/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/pricing-pages/{family}`: removed the required property `cards/items/price/levels/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events/{id}`: added `#/components/schemas/InvoiceFinalizeFailedEvent` to the response body `oneOf` list for the response status `200` ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events/{id}`: removed the required property `oneOf[#/components/schemas/MetricArchivedEvent]/data/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events/{id}`: removed the required property `oneOf[#/components/schemas/MetricCreatedEvent]/data/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events`: added `#/components/schemas/InvoiceFinalizeFailedEvent` to the `data/items/` response property `oneOf` list for the response status `200` ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events`: removed the required property `data/items/oneOf[#/components/schemas/MetricArchivedEvent]/data/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events`: removed the required property `data/items/oneOf[#/components/schemas/MetricCreatedEvent]/data/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** `GET /api/v2/webhooks/events`: removed the required property `data/items/oneOf[#/components/schemas/MetricUpdatedEvent]/data/counts_money` from the response with the `200` status ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** 8 more breaking changes ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** update `GET /api/v2/credit-notes`, `GET /api/v2/credit-notes/{id}`, `GET /api/v2/invoices`, `GET /api/v2/invoices/{id}`, `GET /api/v2/metrics` and 55 more ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#47](https://github.com/meteroid-oss/meteroid-python/issues/47)) ([7d265fc](https://github.com/meteroid-oss/meteroid-python/commit/7d265fce7258a8b9a26022fad16d5b586e14ff88))

## [2.1.0](https://github.com/meteroid-oss/meteroid-python/compare/v2.0.0...v2.1.0) (2026-12-11)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#45](https://github.com/meteroid-oss/meteroid-python/issues/45))
* **api:** `POST webhook:metric.archived`: added the new required request property `data/counts_money`
* **api:** `POST webhook:metric.created`: added the new required request property `data/counts_money`
* **api:** `POST webhook:metric.updated`: added the new required request property `data/counts_money`

### Features

* **api:** `POST webhook:metric.archived`: added the new required request property `data/counts_money` ([0f3c94e](https://github.com/meteroid-oss/meteroid-python/commit/0f3c94e3b633260ac01c2e9a26f2312876993eb3))
* **api:** `POST webhook:metric.created`: added the new required request property `data/counts_money` ([0f3c94e](https://github.com/meteroid-oss/meteroid-python/commit/0f3c94e3b633260ac01c2e9a26f2312876993eb3))
* **api:** `POST webhook:metric.updated`: added the new required request property `data/counts_money` ([0f3c94e](https://github.com/meteroid-oss/meteroid-python/commit/0f3c94e3b633260ac01c2e9a26f2312876993eb3))
* **api:** add `DELETE /api/v2/customers/{id_or_external_id}/payment-methods/{id}` ([0f3c94e](https://github.com/meteroid-oss/meteroid-python/commit/0f3c94e3b633260ac01c2e9a26f2312876993eb3))
* **api:** update `DELETE /api/v2/plans/{id_or_code}/draft/term`, `DELETE /api/v2/subscriptions/{id_or_external_id}/schedule/{id}`, `GET /api/v2/coupons`, `GET /api/v2/coupons/{id_or_code}`, `GET /api/v2/metrics` and 112 more ([0f3c94e](https://github.com/meteroid-oss/meteroid-python/commit/0f3c94e3b633260ac01c2e9a26f2312876993eb3))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#45](https://github.com/meteroid-oss/meteroid-python/issues/45)) ([0f3c94e](https://github.com/meteroid-oss/meteroid-python/commit/0f3c94e3b633260ac01c2e9a26f2312876993eb3))

## [2.0.0](https://github.com/meteroid-oss/meteroid-python/compare/v1.1.0...v2.0.0) (2026-12-09)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#42](https://github.com/meteroid-oss/meteroid-python/issues/42))
* **api:** `POST webhook:invoice.accounting_pdf_generated`: added the new required request property `data/auto_collection`
* **api:** `POST webhook:invoice.closed`: added the new required request property `data/auto_collection`
* **api:** `POST webhook:invoice.consolidated`: added the new required request property `data/auto_collection`
* **api:** `POST webhook:invoice.created`: added the new required request property `data/auto_collection`
* **api:** `POST webhook:invoice.finalized`: added the new required request property `data/auto_collection`
* **api:** `POST webhook:invoice.paid`: added the new required request property `data/auto_collection`
* **api:** `POST webhook:invoice.voided`: added the new required request property `data/auto_collection`

### Features

* **api:** `POST webhook:invoice.accounting_pdf_generated`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** `POST webhook:invoice.closed`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** `POST webhook:invoice.consolidated`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** `POST webhook:invoice.created`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** `POST webhook:invoice.finalized`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** `POST webhook:invoice.paid`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** `POST webhook:invoice.voided`: added the new required request property `data/auto_collection` ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** add `GET /api/v2/dunning-policy`, `GET /api/v2/tenant`, `PATCH /api/v2/dunning-policy`, `PATCH /api/v2/tenant`, `POST /api/v2/credit-notes/{id}/finalize` and 1 more ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** update `GET /api/v2/credit-notes`, `GET /api/v2/credit-notes/{id}`, `GET /api/v2/invoices`, `GET /api/v2/invoices/{id}`, `GET /api/v2/pricing-pages/{family}` and 58 more ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#42](https://github.com/meteroid-oss/meteroid-python/issues/42)) ([2442ef2](https://github.com/meteroid-oss/meteroid-python/commit/2442ef2887a1155704bcda8585faacd73d81a8e6))

## [1.1.0](https://github.com/meteroid-oss/meteroid-python/compare/v1.0.0...v1.1.0) (2026-12-08)


### Features

* **api:** add `DELETE /api/v2/plans/{id_or_code}/entitlements/{id}`, `GET /api/v2/plans/{id_or_code}/entitlements`, `GET /api/v2/plans/{id_or_code}/entitlements/{id}`, `PATCH /api/v2/plans/{id_or_code}/entitlements/{id}`, `POST /api/v2/events/litellm` and 2 more ([3f106d1](https://github.com/meteroid-oss/meteroid-python/commit/3f106d12433fbf570c52184d63b493438277cfee))
* **api:** update `GET /api/v2/coupons`, `GET /api/v2/coupons/{id_or_code}`, `GET /api/v2/pricing-pages/{family}`, `GET /api/v2/test_clock`, `GET /api/v2/webhooks/events` and 12 more ([3f106d1](https://github.com/meteroid-oss/meteroid-python/commit/3f106d12433fbf570c52184d63b493438277cfee))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#40](https://github.com/meteroid-oss/meteroid-python/issues/40)) ([3f106d1](https://github.com/meteroid-oss/meteroid-python/commit/3f106d12433fbf570c52184d63b493438277cfee))

## [1.0.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.32.0...v1.0.0) (2026-12-07)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#35](https://github.com/meteroid-oss/meteroid-python/issues/35))
* **api:** `DELETE /api/v1/connected-accounts/{id}`: api path removed without deprecation
* **api:** `DELETE /api/v1/credit-units/{id}/prices/{currency}`: api path removed without deprecation
* **api:** `DELETE /api/v1/custom-property-definitions/{id}`: api path removed without deprecation
* **api:** `DELETE /api/v1/customers/{id_or_alias}`: api path removed without deprecation
* **api:** `DELETE /api/v1/entitlements/{entitlement_id}`: api path removed without deprecation
* **api:** `DELETE /api/v1/oauth-apps/{id}`: api path removed without deprecation
* **api:** `DELETE /api/v1/plans/versions/{plan_version_id}/minimum`: api path removed without deprecation
* **api:** `DELETE /api/v1/webhooks/endpoints/{endpoint_id}`: api path removed without deprecation
* **api:** `GET /api/v1/addons`: api path removed without deprecation
* **api:** `GET /api/v1/addons/{addon_id}`: api path removed without deprecation
* **api:** 90 more breaking changes

### Features

* **api:** `DELETE /api/v1/connected-accounts/{id}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/credit-units/{id}/prices/{currency}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/custom-property-definitions/{id}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/customers/{id_or_alias}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/entitlements/{entitlement_id}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/oauth-apps/{id}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/plans/versions/{plan_version_id}/minimum`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `DELETE /api/v1/webhooks/endpoints/{endpoint_id}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `GET /api/v1/addons/{addon_id}`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** `GET /api/v1/addons`: api path removed without deprecation ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** 90 more breaking changes ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** update SDKs to Meteroid API v2 2026-12-04 ([#35](https://github.com/meteroid-oss/meteroid-python/issues/35)) ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))
* **api:** update the API definitions ([373e296](https://github.com/meteroid-oss/meteroid-python/commit/373e296c6a19455cf8e0be1f870c2d1ad0e06fbf))


### Documentation

* the README of the API v2 SDK ([#36](https://github.com/meteroid-oss/meteroid-python/issues/36)) ([3b99cb1](https://github.com/meteroid-oss/meteroid-python/commit/3b99cb1f99ce1a2ab3af87b6d1f4b5ba58481c0e))

## [0.32.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.7...v0.32.0) (2026-12-03)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to meteroid 0.1.0 ([#32](https://github.com/meteroid-oss/meteroid-python/issues/32))
* **api:** `GET /api/v1/addons`: added `#/components/schemas/ResetPeriod, subschema #2` to the `data/items/entitlements/items/value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/addons/{addon_id}`: added `#/components/schemas/ResetPeriod, subschema #2` to the `entitlements/items/value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/customers/{id_or_alias}/budgets`: api path removed without deprecation
* **api:** `GET /api/v1/customers/{id_or_alias}/entitlements`: added `#/components/schemas/AppCountedEffectiveEntitlementValue, #/components/schemas/CreditBalanceEffectiveEntitlementValue, #/components/schemas/NotEntitledEffectiveEntitlementValue` to the `data/items/value` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/entitlements/{entitlement_id}`: added `#/components/schemas/ResetPeriod, subschema #2` to the `value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/features`: the response property `data/items/feature_type` became optional for the status `200`
* **api:** `GET /api/v1/features`: added `#/components/schemas/FeatureType, subschema #2` to the `data/items/feature_type` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/features`: added `#/components/schemas/ResetPeriod, subschema #2` to the `data/items/entitlement/oneOf[#/components/schemas/Entitlement]/value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/features/{id_or_code}`: the response property `feature_type` became optional for the status `200`
* **api:** `GET /api/v1/features/{id_or_code}`: added `#/components/schemas/FeatureType, subschema #2` to the `feature_type` response property `oneOf` list for the response status `200`
* **api:** 54 more breaking changes

### Features

* **api:** `GET /api/v1/addons/{addon_id}`: added `#/components/schemas/ResetPeriod, subschema [#2](https://github.com/meteroid-oss/meteroid-python/issues/2)` to the `entitlements/items/value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/addons`: added `#/components/schemas/ResetPeriod, subschema [#2](https://github.com/meteroid-oss/meteroid-python/issues/2)` to the `data/items/entitlements/items/value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/customers/{id_or_alias}/budgets`: api path removed without deprecation ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/customers/{id_or_alias}/entitlements`: added `#/components/schemas/AppCountedEffectiveEntitlementValue, #/components/schemas/CreditBalanceEffectiveEntitlementValue, #/components/schemas/NotEntitledEffectiveEntitlementValue` to the `data/items/value` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/entitlements/{entitlement_id}`: added `#/components/schemas/ResetPeriod, subschema [#2](https://github.com/meteroid-oss/meteroid-python/issues/2)` to the `value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/features/{id_or_code}`: added `#/components/schemas/FeatureType, subschema [#2](https://github.com/meteroid-oss/meteroid-python/issues/2)` to the `feature_type` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/features/{id_or_code}`: the response property `feature_type` became optional for the status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/features`: added `#/components/schemas/FeatureType, subschema [#2](https://github.com/meteroid-oss/meteroid-python/issues/2)` to the `data/items/feature_type` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/features`: added `#/components/schemas/ResetPeriod, subschema [#2](https://github.com/meteroid-oss/meteroid-python/issues/2)` to the `data/items/entitlement/oneOf[#/components/schemas/Entitlement]/value/oneOf[#/components/schemas/MeteredEntitlementValue]/reset_period` response property `oneOf` list for the response status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** `GET /api/v1/features`: the response property `data/items/feature_type` became optional for the status `200` ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** 54 more breaking changes ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** update `DELETE /api/v1/connected-accounts/{id}` and 6967 more ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))
* **api:** update SDKs to meteroid 0.1.0 ([#32](https://github.com/meteroid-oss/meteroid-python/issues/32)) ([6c4df04](https://github.com/meteroid-oss/meteroid-python/commit/6c4df048bb2b9d70e1bf4d338dc032da12616d54))

## [0.31.7](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.6...v0.31.7) (2026-11-25)


### Features

* **api:** update `GET /api/v1/licenses`, `GET /api/v1/licenses/{license_id}`, `POST /api/v1/licenses`, `POST /api/v1/licenses/{license_id}/revoke` ([9776c8e](https://github.com/meteroid-oss/meteroid-python/commit/9776c8ebed3408d2bc74357efe512eef30f8f5d9))
* **api:** update SDKs to meteroid 0.1.0 ([#29](https://github.com/meteroid-oss/meteroid-python/issues/29)) ([9776c8e](https://github.com/meteroid-oss/meteroid-python/commit/9776c8ebed3408d2bc74357efe512eef30f8f5d9))

## [0.31.6](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.5...v0.31.6) (2026-11-23)


### Features

* **api:** add `POST /api/v1/events/{event_id}/amend`, `POST /api/v1/events/{event_id}/void` ([eda5fa5](https://github.com/meteroid-oss/meteroid-python/commit/eda5fa5561b86ba559358d26f6f5e94c579ca2a5))
* **api:** update `GET /api/v1/invoices`, `GET /api/v1/invoices/{invoice_id}`, `PATCH /api/v1/invoices/{invoice_id}/custom-properties`, `POST /api/v1/invoices/{invoice_id}/refresh` ([eda5fa5](https://github.com/meteroid-oss/meteroid-python/commit/eda5fa5561b86ba559358d26f6f5e94c579ca2a5))
* **api:** update SDKs to meteroid 0.1.0 ([#27](https://github.com/meteroid-oss/meteroid-python/issues/27)) ([eda5fa5](https://github.com/meteroid-oss/meteroid-python/commit/eda5fa5561b86ba559358d26f6f5e94c579ca2a5))

## [0.31.5](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.4...v0.31.5) (2026-11-22)


### Features

* **api:** update `GET /api/v1/subscriptions/{subscription_id}`, `PATCH /api/v1/subscriptions/{subscription_id}`, `POST /api/v1/subscriptions`, `POST /api/v1/subscriptions/{subscription_id}/cancel` ([7d74328](https://github.com/meteroid-oss/meteroid-python/commit/7d743286cbe721d26aec3df2fb544faf66bf010b))
* **api:** update SDKs to meteroid 0.1.0 ([#25](https://github.com/meteroid-oss/meteroid-python/issues/25)) ([7d74328](https://github.com/meteroid-oss/meteroid-python/commit/7d743286cbe721d26aec3df2fb544faf66bf010b))

## [0.31.4](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.3...v0.31.4) (2026-11-22)


### Features

* **api:** add `POST /api/v1/invoices/{invoice_id}/mark-paid`, `POST /api/v1/invoices/{invoice_id}/mark-uncollectible`, `POST /api/v1/invoices/{invoice_id}/payments`, `POST /api/v1/invoices/{invoice_id}/payments/{transaction_id}/reverse` ([b990690](https://github.com/meteroid-oss/meteroid-python/commit/b9906907974c6c4d62a050722acba6dcd0bcd2eb))
* **api:** update `GET /api/v1/credit-notes`, `GET /api/v1/credit-notes/{credit_note_id}`, `GET /api/v1/invoices`, `GET /api/v1/invoices/{invoice_id}`, `GET /api/v1/metrics/{metric_id}` and 11 more ([b990690](https://github.com/meteroid-oss/meteroid-python/commit/b9906907974c6c4d62a050722acba6dcd0bcd2eb))
* **api:** update SDKs to meteroid 0.1.0 ([#23](https://github.com/meteroid-oss/meteroid-python/issues/23)) ([b990690](https://github.com/meteroid-oss/meteroid-python/commit/b9906907974c6c4d62a050722acba6dcd0bcd2eb))

## [0.31.3](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.2...v0.31.3) (2026-11-13)


### Features

* **api:** update `GET /api/v1/licenses`, `GET /api/v1/licenses/{license_id}`, `POST /api/v1/licenses`, `POST /api/v1/licenses/{license_id}/revoke` ([d8da5b9](https://github.com/meteroid-oss/meteroid-python/commit/d8da5b9fe219582233e8747191dcf5f3620b9e5d))
* **api:** update SDKs to meteroid 0.1.0 ([#21](https://github.com/meteroid-oss/meteroid-python/issues/21)) ([d8da5b9](https://github.com/meteroid-oss/meteroid-python/commit/d8da5b9fe219582233e8747191dcf5f3620b9e5d))

## [0.31.2](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.1...v0.31.2) (2026-11-06)


### Features

* **api:** update `GET /api/v1/usage/customer/{customer_id}/costs`, `GET /api/v1/usage/customer/{customer_id}/events`, `GET /api/v1/usage/subscription/{subscription_id}/costs`, `GET /api/v1/usage/subscription/{subscription_id}/events`, `POST webhook:payment.failed` and 5 more ([112944d](https://github.com/meteroid-oss/meteroid-python/commit/112944debd9336e74a1c0158e84c77125d2e170e))
* **api:** update SDKs to meteroid 0.1.0 ([#19](https://github.com/meteroid-oss/meteroid-python/issues/19)) ([112944d](https://github.com/meteroid-oss/meteroid-python/commit/112944debd9336e74a1c0158e84c77125d2e170e))

## [0.31.1](https://github.com/meteroid-oss/meteroid-python/compare/v0.31.0...v0.31.1) (2026-10-30)


### Features

* **api:** add `GET /api/v1/licenses`, `GET /api/v1/licenses/{license_id}`, `GET /api/v1/licenses/{license_id}/activation-code`, `GET /api/v1/licensing/signing-keys`, `POST /api/v1/licenses` and 2 more ([26f9407](https://github.com/meteroid-oss/meteroid-python/commit/26f9407099a3d6c6945347966cb3b4fc7e64da72))
* **api:** update `GET /api/v1/plans`, `GET /api/v1/plans/{plan_id}`, `PATCH /api/v1/plans/{plan_id}`, `POST /api/v1/custom-property-definitions`, `POST /api/v1/plans` and 3 more ([26f9407](https://github.com/meteroid-oss/meteroid-python/commit/26f9407099a3d6c6945347966cb3b4fc7e64da72))
* **api:** update SDKs to meteroid 0.1.0 ([#17](https://github.com/meteroid-oss/meteroid-python/issues/17)) ([26f9407](https://github.com/meteroid-oss/meteroid-python/commit/26f9407099a3d6c6945347966cb3b4fc7e64da72))

## [0.31.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.30.1...v0.31.0) (2026-10-28)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to meteroid 0.1.0 ([#15](https://github.com/meteroid-oss/meteroid-python/issues/15))
* **api:** `GET /api/v1/coupons`: added `#/components/schemas/CreditDiscount` to the `data/items/discount` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/coupons/{coupon_id}`: added `#/components/schemas/CreditDiscount` to the `discount` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/plans`: added `#/components/schemas/CreditPlanFee` to the `data/items/price_components/items/fee/oneOf[#/components/schemas/Fee]/` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/plans/{plan_id}`: added `#/components/schemas/CreditPlanFee` to the `price_components/items/fee/oneOf[#/components/schemas/Fee]/` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/products`: added `#/components/schemas/CreditFeeStructure` to the `data/items/fee_structure` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/products/{product_id}`: added `#/components/schemas/CreditFeeStructure` to the `fee_structure` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/subscriptions/{subscription_id}`: added `#/components/schemas/CreditDiscount` to the `applied_coupons/items/coupon/discount` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/subscriptions/{subscription_id}`: added `#/components/schemas/CreditFee` to the `add_ons/items/fee` response property `oneOf` list for the response status `200`
* **api:** `GET /api/v1/subscriptions/{subscription_id}`: added `#/components/schemas/CreditFee` to the `components/items/fee` response property `oneOf` list for the response status `200`
* **api:** `PATCH /api/v1/coupons/{coupon_id}`: added the new required request property `discount/oneOf[#/components/schemas/CouponDiscount]/oneOf[#/components/schemas/FixedDiscount]/type`
* **api:** 90 more breaking changes

### Features

* **api:** `GET /api/v1/coupons/{coupon_id}`: added `#/components/schemas/CreditDiscount` to the `discount` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/coupons`: added `#/components/schemas/CreditDiscount` to the `data/items/discount` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/plans/{plan_id}`: added `#/components/schemas/CreditPlanFee` to the `price_components/items/fee/oneOf[#/components/schemas/Fee]/` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/plans`: added `#/components/schemas/CreditPlanFee` to the `data/items/price_components/items/fee/oneOf[#/components/schemas/Fee]/` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/products/{product_id}`: added `#/components/schemas/CreditFeeStructure` to the `fee_structure` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/products`: added `#/components/schemas/CreditFeeStructure` to the `data/items/fee_structure` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/subscriptions/{subscription_id}`: added `#/components/schemas/CreditDiscount` to the `applied_coupons/items/coupon/discount` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/subscriptions/{subscription_id}`: added `#/components/schemas/CreditFee` to the `add_ons/items/fee` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `GET /api/v1/subscriptions/{subscription_id}`: added `#/components/schemas/CreditFee` to the `components/items/fee` response property `oneOf` list for the response status `200` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** `PATCH /api/v1/coupons/{coupon_id}`: added the new required request property `discount/oneOf[#/components/schemas/CouponDiscount]/oneOf[#/components/schemas/FixedDiscount]/type` ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** 90 more breaking changes ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** update SDKs to meteroid 0.1.0 ([#15](https://github.com/meteroid-oss/meteroid-python/issues/15)) ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))
* **api:** update the API definitions ([338794d](https://github.com/meteroid-oss/meteroid-python/commit/338794d71dd156584ae3e8880eeef7bac6eaf86c))

## [0.30.1](https://github.com/meteroid-oss/meteroid-python/compare/v0.30.0...v0.30.1) (2026-10-16)


### Bug Fixes

* **api:** update SDKs to meteroid 0.1.0 ([#13](https://github.com/meteroid-oss/meteroid-python/issues/13)) ([6d51785](https://github.com/meteroid-oss/meteroid-python/commit/6d51785f3244058ef028de4366dd440ceb37fced))

## [0.30.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.29.0...v0.30.0) (2026-10-09)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to meteroid 0.1.0 ([#11](https://github.com/meteroid-oss/meteroid-python/issues/11))
* **api:** `POST /api/v1/events/ingest`: the `events/items/timestamp` request property `type/format` changed from `string` to `string, null/date-time`

### Features

* **api:** `POST /api/v1/events/ingest`: the `events/items/timestamp` request property `type/format` changed from `string` to `string, null/date-time` ([39cacd4](https://github.com/meteroid-oss/meteroid-python/commit/39cacd4d911d35f9ee8b579007bea7be344b07ce))
* **api:** add `DELETE /api/v1/webhooks/endpoints/{endpoint_id}` ([39cacd4](https://github.com/meteroid-oss/meteroid-python/commit/39cacd4d911d35f9ee8b579007bea7be344b07ce))
* **api:** update `GET /api/v1/plans` and 1029 more ([39cacd4](https://github.com/meteroid-oss/meteroid-python/commit/39cacd4d911d35f9ee8b579007bea7be344b07ce))
* **api:** update SDKs to meteroid 0.1.0 ([#11](https://github.com/meteroid-oss/meteroid-python/issues/11)) ([39cacd4](https://github.com/meteroid-oss/meteroid-python/commit/39cacd4d911d35f9ee8b579007bea7be344b07ce))

## [0.29.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.28.0...v0.29.0) (2026-10-08)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to meteroid 0.1.0 ([#9](https://github.com/meteroid-oss/meteroid-python/issues/9))

### Features

* **api:** update SDKs to meteroid 0.1.0 ([#9](https://github.com/meteroid-oss/meteroid-python/issues/9)) ([080c5bc](https://github.com/meteroid-oss/meteroid-python/commit/080c5bce1b19845064da84396a6181fd1d0036f5))

## [0.28.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.27.1...v0.28.0) (2026-10-07)


### ⚠ BREAKING CHANGES

* **api:** update SDKs to meteroid 0.1.0 ([#8](https://github.com/meteroid-oss/meteroid-python/issues/8))

### Features

* **api:** update SDKs to meteroid 0.1.0 ([#8](https://github.com/meteroid-oss/meteroid-python/issues/8)) ([6263e19](https://github.com/meteroid-oss/meteroid-python/commit/6263e19f302acf0810964b4e07c9228719bfa6f5))


### Documentation

* describe the SDK and link to Meteroid ([#5](https://github.com/meteroid-oss/meteroid-python/issues/5)) ([3d31c15](https://github.com/meteroid-oss/meteroid-python/commit/3d31c159c5c8bb4920f18022374dbe40a578a373))
* document pagination and the default base URL ([#7](https://github.com/meteroid-oss/meteroid-python/issues/7)) ([bb3e257](https://github.com/meteroid-oss/meteroid-python/commit/bb3e2576c4cd3674f6b8008a5857c66c0af90641))

## [0.27.1](https://github.com/meteroid-oss/meteroid-python/compare/v0.27.0...v0.27.1) (2026-10-06)


### Bug Fixes

* **api:** update SDKs to meteroid 0.1.0 ([#3](https://github.com/meteroid-oss/meteroid-python/issues/3)) ([00121b9](https://github.com/meteroid-oss/meteroid-python/commit/00121b967f53b75036daa165fa13fff2f8f4bb22))

## [0.27.0](https://github.com/meteroid-oss/meteroid-python/compare/v0.1.0...v0.27.0) (2026-10-06)


### Features

* **api:** update SDKs to meteroid 0.1.0 ([#1](https://github.com/meteroid-oss/meteroid-python/issues/1)) ([5ae24a5](https://github.com/meteroid-oss/meteroid-python/commit/5ae24a5dd692a7f3ba1a162ab795bab088541122))
