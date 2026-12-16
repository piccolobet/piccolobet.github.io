import copy
import json

from src.leagues import is_cup, is_market_only


def test_is_market_only():
    assert is_cup("İspanya Kral Kupası") and is_cup("İngiltere Lig Kupası") and is_cup("Hollanda Kupası")
    assert is_market_only("Hollanda 1. Lig") and is_market_only("İtalya Kupası")
    assert not is_market_only("Eredivisie") and not is_market_only("Premier League") and not is_market_only(None)


def test_banko_kupa_maci_olmaz():
    import pandas as pd
    from src.models import banko
    d = pd.DataFrame([{"league": "Serie A", "market": "CS", "prob": 0.95, "p_dc": 0.94, "p_odds": 0.95, "p_sim": 0.95},
                      {"league": "İtalya Kupası", "market": "CS", "prob": 0.95, "p_dc": None, "p_odds": 0.95, "p_sim": 0.95},
                      {"league": "Hollanda 1. Lig", "market": "O15", "prob": 0.95, "p_dc": None, "p_odds": 0.95, "p_sim": 0.95}])
    assert banko.mask(d).tolist() == [True, False, False]
