### Benchmark: Redirect Endpoint (30s Constant Rate)

**Environment & Setup**

- **Machine:** Intel Core i5-10300H @ 2.50GHz, 16.0 GB DDR4
- **Date:** 2026-12-28
- **Server Config:** 1 Uvicorn worker
- **Execution Note:** Run k6 inside the Compose network and hit the container directly.

**Command Used**

```bash
docker run --rm -i --network peakrl_default \
  -e BASE=http://api:8000 \
  -e CODE=5 \
  -e RATE=200 \
  -e DURATION=30s \
  grafana/k6 run - < loadtest/redirect.js | grep -E "http_req_duration\.|dropped|vus_max"
```

**Results**

| Rate (req/s) | Cache |  Med   |   p95    |   p99    |   Max    | Max UVs | Errors | Dropped |
| :----------- | :---: | :----: | :------: | :------: | :------: | :-----: | :----: | :-----: |
| 200          |  On   | 1.61ms |  4.35ms  | 92.80ms  | 273.53ms |   51    |   0    |    1    |
| 200          |  Off  | 3.00ms | 136.93ms | 273.53ms | 384.27ms |         |   61   |   11    |
| 500          |  On   |   ..   |    ..    |    ..    |    ..    |   ..    |   ..   |   ..    |
| 1000         |  On   |   ..   |    ..    |    ..    |    ..    |   ..    |   ..   |   ..    |
