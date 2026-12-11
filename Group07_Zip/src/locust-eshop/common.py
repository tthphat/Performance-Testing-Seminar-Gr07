"""Lớp dùng chung cho bộ kịch bản Locust EShop (FastHttpUser, preflight, chia tài khoản, luồng mua hàng)."""
import csv
import json
import logging
import math
import os
import random
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote_plus
from urllib.request import Request, urlopen

import gevent
from gevent.queue import Empty, Queue
from locust import FastHttpUser, between, events, task
from locust.exception import StopUser
from locust.runners import WorkerRunner
import measurement

measurement.install(events)

ROOT = Path(__file__).resolve().parent
logger = logging.getLogger("eshop.locust")

DEFAULT_KEYWORDS = [
    ("", 30),
    ("Product 0", 20),
    ("Stress", 10),
    ("Product 001", 10),
    ("Product 010", 10),
    ("iphone", 5),
    ("samsung", 5),
    ("macbook", 4),
    ("tai nghe", 3),
    ("xyz123notfound", 3),
]

SHARED_PRODUCTS = []
_KEYWORDS_CACHE = None


def valid_price(value):
    """Kiểm tra giá sản phẩm hợp lệ (chấp nhận cả chuỗi số cho các ID chẵn)."""
    if isinstance(value, bool):
        return False
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return False
    return math.isfinite(number) and number > 0


def load_keywords():
    global _KEYWORDS_CACHE
    if _KEYWORDS_CACHE is not None:
        return _KEYWORDS_CACHE
    path = ROOT / "keywords.csv"
    items = []
    if path.exists():
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                kw = row.get("keyword", "")
                try:
                    w = max(1, int(row.get("weight", 1)))
                except (TypeError, ValueError):
                    w = 1
                items.append((kw, w))
    if not items:
        items = list(DEFAULT_KEYWORDS)
    _KEYWORDS_CACHE = ([k for k, _ in items], [w for _, w in items])
    return _KEYWORDS_CACHE


def _random_catalog_keyword():
    """Chọn từ khóa tìm kiếm ngẫu nhiên theo 5 tầng từ danh sách sản phẩm hiện có."""
    roll = random.random()
    if roll < 0.30:
        return ""
    if roll >= 0.97:
        return f"nomatch_{random.randint(100000, 999999)}"

    product = random.choice(SHARED_PRODUCTS)
    name = str(product.get("name") or "").replace("'", "").strip()
    if not name:
        return ""

    if name.startswith("Stress Product "):
        code = name.split()[-1]  # e.g. '03482'
        if roll < 0.55:  # broad (25%): spans ~500-5000 rows randomly
            return random.choice(["Stress", "Product 0", f"Product {code[:2]}"])
        if roll < 0.80:  # medium (25%): spans ~100 rows randomly across full range
            return f"Product {code[:3]}"
        # narrow (17%): targets 1-10 specific products randomly across full range
        return random.choice([f"Product {code}", f"Product {code[:4]}", code])

    tokens = [t for t in name.split() if len(t) >= 2]
    if not tokens:
        return name
    if roll < 0.55:  # broad on base catalog (D0 / original 5 products)
        return random.choice(tokens)
    if roll < 0.80:  # medium
        return " ".join(tokens[:2]) if len(tokens) >= 2 else tokens[0]
    return name


def pick_keyword():
    if SHARED_PRODUCTS:
        return _random_catalog_keyword()
    keywords, weights = load_keywords()
    return random.choices(keywords, weights=weights, k=1)[0]


def read_accounts_csv():
    path = ROOT / "users.csv"
    if not path.exists():
        raise ValueError(
            "Missing users.csv. Start EShop backend (`node server.js`) then run: "
            "node seed_data.js --profile D1"
        )
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    unique = {}
    for row in rows:
        email = (row.get("email") or "").strip()
        password = (row.get("password") or "").strip()
        if email and password and email not in unique:
            unique[email] = {
                "email": email,
                "password": password,
                "id": int(row["id"]) if str(row.get("id", "")).isdigit() else None,
            }
    return list(unique.values())


def account_pool(required):
    """Tạo hàng đợi tài khoản độc quyền cho từng VU (hỗ trợ chia shard nhiều worker)."""
    accounts = read_accounts_csv()
    worker_count = int(os.environ.get("LOCUST_WORKER_COUNT", "1"))
    worker_index = int(os.environ.get("LOCUST_WORKER_INDEX", "0"))

    if worker_count > 1:
        if not (0 <= worker_index < worker_count):
            raise ValueError(f"LOCUST_WORKER_INDEX ({worker_index}) out of range [0, {worker_count - 1}]")
        shard = accounts[worker_index::worker_count]
        min_needed = math.ceil(required / worker_count)
        if len(shard) < min_needed:
            raise ValueError(
                f"Worker {worker_index}/{worker_count} needs {min_needed} accounts, found {len(shard)}. "
                f"Run: node seed_data.js --users {required}"
            )
        selected = shard
    else:
        if len(accounts) < required:
            raise ValueError(
                f"Need {required} distinct test accounts; found {len(accounts)}. "
                f"Run: node seed_data.js --users {required}"
            )
        selected = accounts

    pool = Queue()
    for row in selected:
        pool.put(row)
    return pool


def _http_json(url, method="GET", payload=None, timeout=10):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if data is not None else {}
    req = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except HTTPError as err:
        body = err.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(body)
        except ValueError:
            parsed = {"raw": body}
        return err.code, parsed
    except URLError as err:
        raise RuntimeError(f"Cannot reach EShop backend at {url}: {err.reason}") from err


@events.test_start.add_listener
def run_preflight(environment, **_kwargs):
    """Kiểm tra nhanh backend, catalog, login mẫu và mã STRESS50K trước khi thả VU."""
    global SHARED_PRODUCTS
    if os.environ.get("LOCUST_SKIP_PREFLIGHT") == "1":
        return
    host = (environment.host or "").rstrip("/")
    if not host:
        return

    status, products = _http_json(f"{host}/api/products?search=")
    if status != 200 or not isinstance(products, list) or len(products) == 0:
        logger.error("[Preflight] FAILED: GET /api/products returned status=%s", status)
        if not isinstance(environment.runner, WorkerRunner):
            environment.runner.quit()
        return

    SHARED_PRODUCTS = [
        {"id": p["id"], "name": p["name"], "price": float(p["price"])}
        for p in products
        if isinstance(p, dict) and p.get("id") is not None and valid_price(p.get("price"))
    ]

    if isinstance(environment.runner, WorkerRunner):
        return

    logger.info("[Preflight] Catalog ready: %d products", len(SHARED_PRODUCTS))
    try:
        accounts = read_accounts_csv()
    except ValueError as err:
        logger.error("[Preflight] %s", err)
        environment.runner.quit()
        return

    if accounts:
        sample = accounts[0]
        login_status, login_body = _http_json(
            f"{host}/api/login",
            method="POST",
            payload={"email": sample["email"], "password": sample["password"]},
        )
        if login_status != 200 or not login_body.get("token"):
            logger.error(
                "[Preflight] FAILED: login for %s returned %s. Re-run `node seed_data.js`!",
                sample["email"],
                login_status,
            )
            environment.runner.quit()
            return

        uid = (login_body.get("user") or {}).get("id") or sample.get("id")
        c_status, c_body = _http_json(
            f"{host}/api/apply-coupon",
            method="POST",
            payload={"code": "STRESS50K", "total_amount": 600000, "user_id": uid},
        )
        if c_status != 200 or not c_body.get("coupon_id"):
            logger.warning("[Preflight] Coupon STRESS50K unavailable (status=%s).", c_status)
        else:
            logger.info("[Preflight] OK (login + STRESS50K verified on %s)", sample["email"])


class EShopUser(FastHttpUser):
    abstract = True
    wait_time = between(1.0, 3.0)
    network_timeout = 15.0
    connection_timeout = 10.0
    accounts = None
    stagger_login_max = 1.5
    checkout_step_pause = (0.3, 0.7)

    def on_start(self):
        self.account = None
        self.auth = {}
        self.user_id = None
        self.selected_product = None

        if self.accounts is not None:
            try:
                self.account = self.accounts.get_nowait()
            except Empty:
                raise StopUser()
            if self.stagger_login_max > 0:
                gevent.sleep(random.uniform(0, self.stagger_login_max))
            self.login()

    def on_stop(self):
        if self.account is not None and self.accounts is not None:
            self.accounts.put(self.account)
            self.account = None

    def checked(self, method, path, label, validator, expected_statuses=(200,), **kwargs):
        with self.client.request(method, path, name=label, catch_response=True, **kwargs) as response:
            if response.status_code not in expected_statuses:
                response.failure(f"HTTP {response.status_code}")
                return None, response.status_code
            try:
                data = response.json()
            except (ValueError, TypeError):
                response.failure("Invalid JSON")
                return None, response.status_code
            if not validator(data):
                response.failure(f"Checkpoint failed (HTTP {response.status_code})")
                return None, response.status_code
            response.success()
            return data, response.status_code

    def login(self):
        data, _ = self.checked(
            "POST",
            "/api/login",
            "POST /api/login",
            lambda d: isinstance(d, dict) and isinstance(d.get("token"), str) and bool(d["token"]),
            json={"email": self.account["email"], "password": self.account["password"]},
        )
        if data is None:
            raise StopUser()
        self.auth = {"Authorization": f"Bearer {data['token']}"}
        user_obj = data.get("user") if isinstance(data.get("user"), dict) else {}
        self.user_id = user_obj.get("id") or self.account.get("id")

    def _pick_product(self):
        if SHARED_PRODUCTS:
            return random.choice(SHARED_PRODUCTS)
        data, _ = self.checked(
            "GET",
            "/api/products?search=",
            "GET /api/products [list]",
            lambda d: isinstance(d, list) and len(d) > 0,
        )
        if data:
            for p in data:
                if isinstance(p, dict) and p.get("id") is not None and valid_price(p.get("price")):
                    SHARED_PRODUCTS.append({"id": p["id"], "name": p["name"], "price": float(p["price"])})
            if SHARED_PRODUCTS:
                return random.choice(SHARED_PRODUCTS)
        return None

    @task(70)
    def search(self):
        keyword = pick_keyword()
        label = "GET /api/products [list]" if keyword == "" else "GET /api/products?search"
        path = f"/api/products?search={quote_plus(keyword)}"
        products, _ = self.checked(
            "GET",
            path,
            label,
            lambda d: isinstance(d, list)
            and (len(d) == 0 or (isinstance(d[0], dict) and d[0].get("id") is not None)),
        )
        return products

    @task(25)
    def detail(self, product_id=None):
        if product_id is None:
            product = self._pick_product()
            if product is None:
                return None
            product_id = product["id"]
        data, _ = self.checked(
            "GET",
            f"/api/products/{product_id}",
            "GET /api/products/:id",
            lambda d: isinstance(d, dict)
            and d.get("id") == product_id
            and valid_price(d.get("price")),
        )
        if data:
            self.selected_product = {"id": data["id"], "name": data["name"], "price": float(data["price"])}
        return data

    def apply_valid_coupon(self, total_amount):
        amount = float(total_amount)
        # seed_data.js defines STRESS50K as a fixed 50,000 VND discount.
        expected_discount = 50000.0
        data, _ = self.checked(
            "POST",
            "/api/apply-coupon",
            "POST /api/apply-coupon [valid]",
            lambda d: isinstance(d, dict)
            and d.get("success") is True
            and isinstance(d.get("coupon_id"), int)
            and valid_price(d.get("discount_amount"))
            and math.isclose(float(d["discount_amount"]), expected_discount, rel_tol=0, abs_tol=0.01)
            and valid_price(d.get("final_amount"))
            and math.isclose(float(d["final_amount"]), amount - expected_discount, rel_tol=0, abs_tol=0.01),
            json={"code": "STRESS50K", "total_amount": amount, "user_id": self.user_id},
        )
        return data

    def apply_expired_coupon(self, total_amount):
        amount = float(total_amount)
        return self.checked(
            "POST",
            "/api/apply-coupon",
            "POST /api/apply-coupon [expired-400]",
            lambda d: isinstance(d, dict) and bool(d.get("error")),
            expected_statuses=(400,),
            json={"code": "EXPIRED", "total_amount": amount, "user_id": self.user_id},
        )

    @task(5)
    def checkout(self, force_coupon=None):
        product = self.selected_product or self._pick_product()
        if not product or not valid_price(product.get("price")):
            return None

        price = float(product["price"])
        quantity = 1 if price > 500000 else int(math.ceil(550000 / price))
        total_amount = price * quantity
        final_amount = total_amount
        coupon_id = None

        pause_lo, pause_hi = self.checkout_step_pause
        cart, _ = self.checked(
            "POST",
            "/api/cart",
            "POST /api/cart",
            lambda d: isinstance(d, dict) and d.get("message") == "Added to cart",
            headers=self.auth,
            json={"id": product["id"], "name": product["name"], "price": price, "quantity": quantity},
        )
        if cart is None:
            return None
        if pause_hi > 0:
            gevent.sleep(random.uniform(pause_lo, pause_hi))

        roll = random.random()

        if force_coupon == "valid" or (force_coupon is None and roll < 0.40):
            coupon = self.apply_valid_coupon(total_amount)
            if coupon is None:
                return None
            coupon_id = coupon["coupon_id"]
            final_amount = float(coupon["final_amount"])
            if pause_hi > 0:
                gevent.sleep(random.uniform(pause_lo, pause_hi))
        elif force_coupon == "expired" or (force_coupon is None and roll < 0.50):
            self.apply_expired_coupon(total_amount)
            if pause_hi > 0:
                gevent.sleep(random.uniform(pause_lo, pause_hi))

        order, _ = self.checked(
            "POST",
            "/api/checkout",
            "POST /api/checkout",
            lambda d: isinstance(d, dict) and isinstance(d.get("orderId"), int) and d["orderId"] > 0,
            headers=self.auth,
            json={"total_amount": final_amount, "shipping_address": "Locust EShop Performance Test"},
        )
        if not order:
            return None

        order_id = order["orderId"]
        if coupon_id is not None:
            self.checked(
                "POST",
                "/api/coupon-usage",
                "POST /api/coupon-usage",
                lambda d: isinstance(d, dict) and "message" in d,
                headers=self.auth,
                json={"coupon_id": coupon_id},
            )

        saved_orders, _ = self.checked(
            "GET",
            "/api/orders/my-orders",
            "GET /api/orders/my-orders",
            lambda d: isinstance(d, list) and any(
                isinstance(o, dict) and o.get("id") == order_id
                and valid_price(o.get("total_amount"))
                and math.isclose(float(o["total_amount"]), final_amount, rel_tol=0, abs_tol=0.01)
                for o in d
            ),
            headers=self.auth,
        )
        return order if saved_orders is not None else None

    def profile_and_orders(self):
        self.checked(
            "GET",
            "/api/users/me",
            "GET /api/users/me",
            lambda d: isinstance(d, dict) and d.get("id") == self.user_id,
            headers=self.auth,
        )
        self.checked(
            "GET",
            "/api/orders/my-orders",
            "GET /api/orders/my-orders",
            lambda d: isinstance(d, list),
            headers=self.auth,
        )
