import json

import pytest

from pipelines.common import LEDGER, PUBLIC


@pytest.fixture(scope="session")
def art():
    cache = {}

    def get(name):
        if name not in cache:
            cache[name] = json.loads((PUBLIC / f"{name}.json").read_text())
        return cache[name]
    return get


@pytest.fixture(scope="session")
def ledger():
    return json.loads(LEDGER.read_text())


@pytest.fixture(scope="session")
def db():
    from analytics import data
    from pipelines.common import PROCESSED
    if not (PROCESSED / "retail.duckdb").exists():
        pytest.skip("data/processed/retail.duckdb is gitignored; build it with the pipeline to run this test")
    c = data.con()
    yield c
    c.close()
