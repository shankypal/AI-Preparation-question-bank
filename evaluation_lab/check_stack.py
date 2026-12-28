"""Check the local Grafana dashboard, six PromQL queries and two alerts."""
import json
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

def get(port,path):
    with urlopen(f"http://127.0.0.1:{port}"+path,timeout=4) as r:
        return json.load(r)

dashboard = json.loads(Path(__file__).with_name("dashboard.json").read_text(encoding="utf8"))
for attempt in range(36):
    try:
        view = get(13030,"/api/dashboards/uid/ai-eval-replay")["dashboard"]
        assert len(view["panels"]) == 6
        for panel in dashboard["panels"]:
            query = panel["targets"][0]["expr"]
            series = get(19090,"/api/v1/query?"+urlencode({"query":query}))["data"]["result"]
            assert len(series)==2 and all(x["value"][1]!="NaN" for x in series), panel["title"]
            if panel["id"]==1:
                actual = {x["metric"]["release"]:float(x["value"][1]) for x in series}
                assert abs(actual["candidate"]-0.625)<0.001 and abs(actual["baseline"]-0.875)<0.001
        alerts = get(19090,"/api/v1/alerts")["data"]["alerts"]
        fired = {a["labels"]["alertname"] for a in alerts if a["state"]=="firing"
                 and a["labels"].get("release")=="candidate"}
        assert {"TaskSuccessLow","ForbiddenOrDuplicateEffect"} <= fired, fired
        print("Dashboard, six paired queries and two candidate alerts passed")
        break
    except (AssertionError, OSError, KeyError) as err:
        if attempt == 35:
            raise
        time.sleep(3)
