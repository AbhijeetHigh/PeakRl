import http from "k6/http";
import { check } from "k6";

export const options = {
  scenarios: {
    redirects: {
      executor: "constant-arrival-rate",
      rate: Number(__ENV.RATE || 200),
      timeUnit: "1s",
      duration: __ENV.DURATION || "30s",
      preAllocatedVUs: 50,
      maxVUs: 400,
    },
  },
  summaryTrendStats: ["avg", "med", "p(90)", "p(95)", "p(99)", "max"],
  threasholds: {
    http_req_failed: ["rate<0.01"],
    http_req_duration: ["p(95)<200"],
  },
};

const BASE = __ENV.BASE || "http://host.docker.internal:8000";
const CODE = __ENV.CODE || "5";

export default function () {
  const r = http.get(`${BASE}/${CODE}`, { redirects: 0 });
  check(r, { "status is 307": (x) => x.status === 307 });
}
