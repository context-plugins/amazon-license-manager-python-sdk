from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.grant_api import AsyncGrantApi
from .apis.identity_provider_api import AsyncIdentityProviderApi
from .apis.license_api import AsyncLicenseApi
from .apis.license_asset_group_api import AsyncLicenseAssetGroupApi
from .apis.license_asset_ruleset_api import AsyncLicenseAssetRulesetApi
from .apis.license_configurations import AsyncLicenseConfigurations
from .apis.license_conversion_task_api import AsyncLicenseConversionTaskApi
from .apis.license_manager_report_generator import AsyncLicenseManagerReportGenerator
from .apis.license_server_api import AsyncLicenseServerApi
from .apis.operations import AsyncOperations
from .apis.subscription_api import AsyncSubscriptionApi
from .apis.token import AsyncToken
from .apis.user import AsyncUser
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonLicenseManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonLicenseManagerClient(BaseAmazonLicenseManagerClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonLicenseManagerClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_LICENSE_MANAGER_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def grant_api(self) -> AsyncGrantApi:
        return AsyncGrantApi(self._raw_client, self._server, self._auth)

    @cached_property
    def identity_provider_api(self) -> AsyncIdentityProviderApi:
        return AsyncIdentityProviderApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_api(self) -> AsyncLicenseApi:
        return AsyncLicenseApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_asset_group_api(self) -> AsyncLicenseAssetGroupApi:
        return AsyncLicenseAssetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_asset_ruleset_api(self) -> AsyncLicenseAssetRulesetApi:
        return AsyncLicenseAssetRulesetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_configurations(self) -> AsyncLicenseConfigurations:
        return AsyncLicenseConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def license_conversion_task_api(self) -> AsyncLicenseConversionTaskApi:
        return AsyncLicenseConversionTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_manager_report_generator(self) -> AsyncLicenseManagerReportGenerator:
        return AsyncLicenseManagerReportGenerator(self._raw_client, self._server, self._auth)

    @cached_property
    def license_server_api(self) -> AsyncLicenseServerApi:
        return AsyncLicenseServerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_api(self) -> AsyncSubscriptionApi:
        return AsyncSubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def token(self) -> AsyncToken:
        return AsyncToken(self._raw_client, self._server, self._auth)

    @cached_property
    def user(self) -> AsyncUser:
        return AsyncUser(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonLicenseManagerClient
