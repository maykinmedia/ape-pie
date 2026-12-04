from __future__ import annotations

from collections.abc import Callable
from http.cookiejar import CookieJar
from typing import (
    TYPE_CHECKING,
    Concatenate,
    ParamSpec,
    Protocol,
    TypeAlias,
    TypedDict,
    TypeVar,
    overload,
)

from requests.cookies import RequestsCookieJar

if TYPE_CHECKING:
    # requests ships its own type annotations since 2.34. The aliases live in the
    # private ``requests._types`` module, which is only available while type checking
    # (they're defined in an ``if TYPE_CHECKING`` block). They are what the public
    # ``requests.request`` and ``requests.Session.request`` signatures are annotated
    # with, so we depend on them rather than duplicating (and drifting from) them. As
    # these imports never happen at runtime, a change upstream can only break type
    # checking, never the library itself.
    from requests._types import (
        AuthType,
        CertType,
        DataType,
        FilesType,
        HeadersType,
        HooksInputType,
        JsonType,
        ParamsType,
        TimeoutType,
        VerifyType,
    )


class RequestKwargs(TypedDict, total=False):
    """
    Supposed to be ParamSpec.kwargs of `requests.request`.
    `"""

    # mirrors requests._types.BaseRequestKwargs
    headers: HeadersType
    cookies: RequestsCookieJar | CookieJar | dict[str, str]
    files: FilesType
    auth: AuthType
    timeout: TimeoutType
    allow_redirects: bool
    proxies: dict[str, str]
    hooks: HooksInputType
    stream: bool
    verify: VerifyType
    cert: CertType
    # mirrors requests._types.RequestKwargs, which subclasses BaseRequestKwargs
    params: ParamsType
    data: DataType
    json: JsonType
    # not taken directly by requests.request, but can be set on requests.Session,
    # see :attr:`requests.Session.__attrs__`
    trust_env: bool
    max_redirects: int


class ConfigAdapter(Protocol):
    def get_client_base_url(self) -> str:  # pragma: no cover
        """
        Return the API root/base URL to which relative URLs are made.
        """
        ...

    def get_client_session_kwargs(self) -> RequestKwargs:  # pragma: no cover
        """
        Return kwargs to feed to :class:`requests.Session` when using the client.

        Provide a dict of possible :class:`requests.Session` attributes which will
        (typically) be used as defaults for each request sent from the session, such as
        ``auth`` for authentication or ``cert`` and/or ``verify`` for mutual TLS
        purposes. Other examples would be a ``timeout`` that's service-specific (and
        potentially different from the global default).

        Note that many of these kwargs can still be overridden at call time, e.g.:

        .. code-block:: python

            with APIClient.configure_from(some_service) as client:
                response = client.get("some/relative/path", timeout=10)
        """
        ...


_P = ParamSpec("_P")
_T_co = TypeVar("_T_co", covariant=True)
_S_contra = TypeVar("_S_contra", contravariant=True)

URLPath: TypeAlias = str
"The url path :class:`ape_pie.endpoint` passes to the function it decorates."


class EndpointMethod(Protocol[_S_contra, _P, _T_co]):
    """
    A method decorated with :class:`ape_pie.endpoint`: on an instance of
    ``_S_contra`` it takes the parameters ``_P`` and returns ``_T_co``.
    """

    @overload
    def __get__(
        self, instance: None, owner: type[object] | None = None, /
    ) -> Callable[Concatenate[_S_contra, _P], _T_co]: ...
    @overload
    def __get__(
        self, instance: _S_contra, owner: type[object] | None = None, /
    ) -> Callable[_P, _T_co]: ...
