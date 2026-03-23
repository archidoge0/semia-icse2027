"""Pure-Python / networkx detector backend (fallback when Soufflé is unavailable)."""

from __future__ import annotations

import networkx as nx

from .fact_db import FactDB
from .report import ALL_DETECTORS


def run_python_detectors(db: FactDB) -> dict[str, set[str]]:
    """Evaluate all 8 detectors over *db* and return ``{name: {node_ids}}``."""
    g = _build_cflow_graph(db)
    dg = _build_dflow_graph(db)

    evt_nodes = {t[0] for t in db.evt}
    tainted = {t[0] for t in db.tainted}
    sens_set = {t[0] for t in db.sens}
    use_set = {t[0] for t in db.use}
    unres_set = {t[0] for t in db.unres}
    actof: dict[str, set[str]] = {}
    for nid, kind in db.actOf:
        actof.setdefault(nid, set()).add(kind)
    wask_pairs = {(u, v) for u, v in db.wask}
    wsan_pairs = {(u, v) for u, v in db.wsan}
    wconst_pairs = {(u, v) for u, v in db.wconst}

    cflow_reach = _reachability(g, evt_nodes)
    dflow_reach = _reachability(dg, set(dg.nodes))

    hits: dict[str, set[str]] = {d: set() for d in ALL_DETECTORS}

    for u in evt_nodes:
        reachable = cflow_reach.get(u, set())
        for v in reachable:
            # MHG: tainted(v), ¬wask(u,v)
            if v in tainted and (u, v) not in wask_pairs:
                hits["MHG"].add(v)

            # DAT: tainted(v), wask(u,v), wconst(u,v)
            if v in tainted and (u, v) in wask_pairs and (u, v) in wconst_pairs:
                hits["DAT"].add(v)

            # UMA: use(v), unres(v)
            if v in use_set and v in unres_set:
                hits["UMA"].add(v)

            # HPSC: actOf(x,cred), dflow+(x,v), use(v)
            if v in use_set:
                dflow_sources = _dflow_ancestors(dg, dflow_reach, v)
                for x in dflow_sources:
                    if "cred" in actof.get(x, ()):
                        hits["HPSC"].add(v)
                        break

            # SLRO: actOf(x,lres), dflow+(x,v), use(v)
            if v in use_set:
                dflow_sources = _dflow_ancestors(dg, dflow_reach, v)
                for x in dflow_sources:
                    if "lres" in actof.get(x, ()):
                        hits["SLRO"].add(v)
                        break

            # DEP: tainted(x), dflow+(x,v), actOf(v,exec)
            if "exec" in actof.get(v, ()):
                dflow_sources = _dflow_ancestors(dg, dflow_reach, v)
                for x in dflow_sources:
                    if x in tainted:
                        hits["DEP"].add(v)
                        break

            # UCI: tainted(x), dflow+(x,v), actOf(v,ctx), ¬wsan(x,v)
            if "ctx" in actof.get(v, ()):
                dflow_sources = _dflow_ancestors(dg, dflow_reach, v)
                for x in dflow_sources:
                    if x in tainted and (x, v) not in wsan_pairs:
                        hits["UCI"].add(v)
                        break

            # IEC: sens(x), dflow+(x,v), actOf(v,send), ¬wsan(x,v)
            if "send" in actof.get(v, ()):
                dflow_sources = _dflow_ancestors(dg, dflow_reach, v)
                for x in dflow_sources:
                    if x in sens_set and (x, v) not in wsan_pairs:
                        hits["IEC"].add(v)
                        break

    return hits


# ---------------------------------------------------------------------------
# Graph helpers
# ---------------------------------------------------------------------------

def _build_cflow_graph(db: FactDB) -> nx.DiGraph:
    g = nx.DiGraph()
    for u, v in db.cflow:
        g.add_edge(u, v)
    for (u,) in db.evt:
        g.add_node(u)
    return g


def _build_dflow_graph(db: FactDB) -> nx.DiGraph:
    g = nx.DiGraph()
    for u, v in db.dflow:
        g.add_edge(u, v)
    return g


def _reachability(g: nx.DiGraph, sources: set[str]) -> dict[str, set[str]]:
    """Compute transitive closure from each source node."""
    reach: dict[str, set[str]] = {}
    for s in sources:
        if s in g:
            reach[s] = nx.descendants(g, s)
        else:
            reach[s] = set()
    return reach


def _dflow_ancestors(
    dg: nx.DiGraph,
    dflow_reach: dict[str, set[str]],
    v: str,
) -> set[str]:
    """Return all nodes x such that dflow+(x, v)."""
    if v not in dg:
        return set()
    return nx.ancestors(dg, v)
