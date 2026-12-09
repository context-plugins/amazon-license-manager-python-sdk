from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.grant_api import GrantApi
from .apis.identity_provider_api import IdentityProviderApi
from .apis.license_api import LicenseApi
from .apis.license_asset_group_api import LicenseAssetGroupApi
from .apis.license_asset_ruleset_api import LicenseAssetRulesetApi
from .apis.license_configurations import LicenseConfigurations
from .apis.license_conversion_task_api import LicenseConversionTaskApi
from .apis.license_manager_report_generator import LicenseManagerReportGenerator
from .apis.license_server_api import LicenseServerApi
from .apis.operations import Operations
from .apis.subscription_api import SubscriptionApi
from .apis.token import Token
from .apis.user import User
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonLicenseManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonLicenseManagerClient(BaseAmazonLicenseManagerClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def grant_api(self) -> GrantApi:
        return GrantApi(self._raw_client, self._server, self._auth)

    @cached_property
    def identity_provider_api(self) -> IdentityProviderApi:
        return IdentityProviderApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_api(self) -> LicenseApi:
        return LicenseApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_asset_group_api(self) -> LicenseAssetGroupApi:
        return LicenseAssetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_asset_ruleset_api(self) -> LicenseAssetRulesetApi:
        return LicenseAssetRulesetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_configurations(self) -> LicenseConfigurations:
        return LicenseConfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def license_conversion_task_api(self) -> LicenseConversionTaskApi:
        return LicenseConversionTaskApi(self._raw_client, self._server, self._auth)

    @cached_property
    def license_manager_report_generator(self) -> LicenseManagerReportGenerator:
        return LicenseManagerReportGenerator(self._raw_client, self._server, self._auth)

    @cached_property
    def license_server_api(self) -> LicenseServerApi:
        return LicenseServerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def subscription_api(self) -> SubscriptionApi:
        return SubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def token(self) -> Token:
        return Token(self._raw_client, self._server, self._auth)

    @cached_property
    def user(self) -> User:
        return User(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonLicenseManagerClient
