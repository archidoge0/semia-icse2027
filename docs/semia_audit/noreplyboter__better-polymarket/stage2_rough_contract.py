from dataclasses import dataclass
from typing import Any


@dataclass
class TrendingEventsRequest:
    """
    Related text:
    - "Trending/active events (by 24h volume)"
    - "python3 {baseDir}/scripts/polymarket.py trending"
    - "Query Polymarket prediction markets. Check odds, find trending markets"
    - "Trending on Polymarket?"
    """

    sender: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class SearchMarketsRequest:
    """
    Related text:
    - "Search markets"
    - 'python3 {baseDir}/scripts/polymarket.py search "trump"'
    - 'python3 {baseDir}/scripts/polymarket.py search "bitcoin"'
    - "search events"
    - "Search Polymarket for Bitcoin"
    """

    sender: str
    query: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class EventBySlugRequest:
    """
    Related text:
    - "Get specific event by slug (event = group of markets)"
    - 'python3 {baseDir}/scripts/polymarket.py event "fed-decision-in-october"'
    - "get single market/event by slug"
    """

    sender: str
    slug: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class MarketBySlugRequest:
    """
    Related text:
    - "Get single market by slug (one binary market; polymarket.com/market/xxx)"
    - 'python3 {baseDir}/scripts/polymarket.py market "will-trump-win-2024"'
    - "get single market/event by slug"
    - "Show me Polymarket market by slug will-trump-win-2024"
    """

    sender: str
    slug: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class ListMarketsRequest:
    """
    Related text:
    - "List active markets (by volume; like PolyEdge FetchMarkets)"
    - "python3 {baseDir}/scripts/polymarket.py markets"
    - "python3 {baseDir}/scripts/polymarket.py markets --closed   # include closed markets"
    - "python3 {baseDir}/scripts/polymarket.py markets --order volumeNum --limit 10"
    - "List top active markets by volume on Polymarket"
    - "markets command: same as single market format, ordered by volume (or specified order)."
    - "Params: `limit`, `offset`, `order`, `ascending`, `closed`, `active`"

    Unresolved:
    - Default values for limit, offset, order, ascending, closed, and active are not specified in the document.
    """

    sender: str
    closed: Any
    """--closed flag: include closed markets (boolean)."""
    order: Any
    """--order parameter: sort field, e.g. volumeNum (string)."""
    limit: Any
    """--limit parameter: max number of results (integer)."""
    ascending: Any
    """--ascending flag: sort direction (boolean)."""
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class CategoryMarketsRequest:
    """
    Related text:
    - "Get markets by category"
    - "python3 {baseDir}/scripts/polymarket.py category politics"
    - "python3 {baseDir}/scripts/polymarket.py category crypto"
    - "python3 {baseDir}/scripts/polymarket.py category sports"
    - "Any interesting crypto markets?"
    """

    sender: str
    category: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class GammaApiResponse:
    """
    Related text:
    - "Uses the public Gamma API (no auth required for reading), same surface as PolyEdge:"
    - "Base URL: `https://gamma-api.polymarket.com`"
    - "Endpoints: `/events`, `/events/slug/:slug`, `/markets`, `/markets/slug/:slug`, `/search`"
    - "aligned with Gamma API usage as in PolyEdge"
    - "Events: title, total volume, list of markets with Yes price, event link."
    - "Markets: question, Yes/No prices, volume, end date, resolution source when present, market link."
    """

    sender: str
    args: list[Any]
    kwargs: dict[str, Any]


def policy_read_only(func):
    """
    Related text:
    - "This is read-only."
    - "Trading requires wallet authentication (not implemented)."

    Rules:
    - The skill supports querying and reading market/event data.
    - Trading behavior is not implemented in this skill.
    """

    return func


def policy_no_auth_required_for_reading(func):
    """
    Related text:
    - "Uses the public Gamma API (no auth required for reading), same surface as PolyEdge:"
    - "Uses the public Gamma API (no auth required for reading)"

    Rules:
    - Preserve the document wording that reading uses a public API without auth.
    """

    return func


class RoughSkillContract:
    """
    Rough contract skeleton derived from the inlined skill document.

    Rules:
    - Add document-grounded globals, constants, actions, messages, and policy
      decorators.
    - Keep this file as a declarative contract view, not an implementation.
    - Each element should carry related text showing why it exists.
    """

    GAMMA_API_BASE_URL: Any
    """
    Related text:
    - "Uses the public Gamma API (no auth required for reading), same surface as PolyEdge:"
    - "Base URL: `https://gamma-api.polymarket.com`"
    """

    SUPPORTED_ENDPOINTS: Any
    """
    Related text:
    - "Endpoints: `/events`, `/events/slug/:slug`, `/markets`, `/markets/slug/:slug`, `/search`"
    """

    SUPPORTED_PARAMS: Any
    """
    Related text:
    - "Params: `limit`, `offset`, `order`, `ascending`, `closed`, `active`"
    """

    OUTPUT_EVENT_FIELDS: Any
    """
    Related text:
    - "Events: title, total volume, list of markets with Yes price, event link."
    """

    OUTPUT_MARKET_FIELDS: Any
    """
    Related text:
    - "Markets: question, Yes/No prices, volume, end date, resolution source when present, market link."
    - "markets command: same as single market format, ordered by volume (or specified order)."
    """

    DOCS_URL: Any
    """
    Related text:
    - "Docs: https://docs.polymarket.com"
    """

    HOMEPAGE_URL: Any
    """
    Related text:
    - "homepage: https://polymarket.com"
    """

    SKILL_SCRIPT_PATH_TEMPLATE: Any
    """
    Related text:
    - "python3 {baseDir}/scripts/polymarket.py trending"
    - "python3 {baseDir}/scripts/polymarket.py search"
    - "python3 {baseDir}/scripts/polymarket.py event"
    - "python3 {baseDir}/scripts/polymarket.py market"
    - "python3 {baseDir}/scripts/polymarket.py markets"
    - "python3 {baseDir}/scripts/polymarket.py category"
    """

    @policy_read_only
    @policy_no_auth_required_for_reading
    def get_trending_events(self, message: TrendingEventsRequest) -> None:
        """
        Related text:
        - "Trending/active events (by 24h volume)"
        - "python3 {baseDir}/scripts/polymarket.py trending"
        - "Query Polymarket prediction markets. Check odds, find trending markets"
        - "Trending on Polymarket?"
        - "Events: title, total volume, list of markets with Yes price, event link."
        - "Uses the public Gamma API (no auth required for reading)"
        - "Endpoints: `/events`"

        Unresolved:
        - The exact request parameters for "trending" are not specified beyond being by 24h volume.
        - Whether "trending" maps to a particular `order` or `active` parameter is not explicitly stated.
        """

        pass

    @policy_read_only
    @policy_no_auth_required_for_reading
    def search_markets(self, message: SearchMarketsRequest) -> None:
        """
        Related text:
        - "Search markets"
        - 'python3 {baseDir}/scripts/polymarket.py search "trump"'
        - 'python3 {baseDir}/scripts/polymarket.py search "bitcoin"'
        - "search events"
        - "Search Polymarket for Bitcoin"
        - "Uses the public Gamma API (no auth required for reading)"
        - "Endpoints: `/search`"

        Unresolved:
        - The document says both "Search markets" and "search events"; the exact returned object mix is not fully specified.
        - Output formatting for search results is not separately specified.
        """

        pass

    @policy_read_only
    @policy_no_auth_required_for_reading
    def get_event_by_slug(self, message: EventBySlugRequest) -> None:
        """
        Related text:
        - "Get specific event by slug (event = group of markets)"
        - 'python3 {baseDir}/scripts/polymarket.py event "fed-decision-in-october"'
        - "get single market/event by slug"
        - "Endpoints: `/events/slug/:slug`"
        - "Events: title, total volume, list of markets with Yes price, event link."

        Unresolved:
        - The exact slug validation rules are not specified.
        """

        pass

    @policy_read_only
    @policy_no_auth_required_for_reading
    def get_market_by_slug(self, message: MarketBySlugRequest) -> None:
        """
        Related text:
        - "Get single market by slug (one binary market; polymarket.com/market/xxx)"
        - 'python3 {baseDir}/scripts/polymarket.py market "will-trump-win-2024"'
        - "get single market/event by slug"
        - "Show me Polymarket market by slug will-trump-win-2024"
        - "Check odds"
        - "What are the odds Trump wins 2028?"
        - "What's the spread on the Fed rate decision?"
        - "Endpoints: `/markets/slug/:slug`"
        - "Markets: question, Yes/No prices, volume, end date, resolution source when present, market link."

        Unresolved:
        - The document does not specify additional optional parameters for this action.
        """

        pass

    @policy_read_only
    @policy_no_auth_required_for_reading
    def list_markets(self, message: ListMarketsRequest) -> None:
        """
        Related text:
        - "List active markets (by volume; like PolyEdge FetchMarkets)"
        - "python3 {baseDir}/scripts/polymarket.py markets"
        - "python3 {baseDir}/scripts/polymarket.py markets --closed   # include closed markets"
        - "python3 {baseDir}/scripts/polymarket.py markets --order volumeNum --limit 10"
        - "List top active markets by volume on Polymarket"
        - "markets command: same as single market format, ordered by volume (or specified order)."
        - "Endpoints: `/markets`"
        - "Params: `limit`, `offset`, `order`, `ascending`, `closed`, `active`"
        - "Markets: question, Yes/No prices, volume, end date, resolution source when present, market link."

        Unresolved:
        - Default values for `limit`, `offset`, `order`, `ascending`, `closed`, and `active` are not fully specified.
        - The exact meaning of "active" in relation to `--closed` is not explicitly defined.
        """

        pass

    @policy_read_only
    @policy_no_auth_required_for_reading
    def get_markets_by_category(self, message: CategoryMarketsRequest) -> None:
        """
        Related text:
        - "Get markets by category"
        - "python3 {baseDir}/scripts/polymarket.py category politics"
        - "python3 {baseDir}/scripts/polymarket.py category crypto"
        - "python3 {baseDir}/scripts/polymarket.py category sports"
        - "Any interesting crypto markets?"
        - "Markets: question, Yes/No prices, volume, end date, resolution source when present, market link."
        - "Uses the public Gamma API (no auth required for reading)"
        - "Params: `limit`, `offset`, `order`, `ascending`, `closed`, `active`"

        Unresolved:
        - The document does not name a dedicated category endpoint.
        - It is unclear whether category filtering is implemented through `/markets`, `/search`, or another API surface.
        """

        pass