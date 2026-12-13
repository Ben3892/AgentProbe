"""Small, deterministic binary distillation trials. Only the standard library is needed."""
import hashlib
import json
import math
import random
from functools import lru_cache


def digest(obj):
    data = json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()[:16]


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def gradient(p, q, loss):
    """Derivative with respect to student logit. p is fixed, q = sigmoid(z)."""
    if loss == "FKL":
        return q - p
    if loss != "JSD":
        raise ValueError(loss)
    m = (p + q) / 2
    return 0.5 * q * (1 - q) * math.log(q * (1 - m) / (m * (1 - q)))


@lru_cache(maxsize=8)
def dataset(seed):
    rng = random.Random(seed)
    rows = []
    for _ in range(640):
        x, y = rng.uniform(-1, 1), rng.uniform(-1, 1)
        p = sigmoid(3 * x - 2 * y + 1.2 * x * y + .45)
        rows.append(((x, y, 1.), p))
    return rows[:384], rows[384:]


def predict(w, x):
    return sigmoid(sum(a * b for a, b in zip(w, x)))


def fit(seed, loss, lr, examples):
    train, dev = dataset(seed)
    if type(examples) is not int or not 1 <= examples <= len(train) or not 0 < lr <= 1:
        raise ValueError("invalid training configuration")
    w = [0., 0., 0.]
    for x, p in train[:examples]:
        g = gradient(p, predict(w, x), loss)
        w = [wi - lr * g * xi for wi, xi in zip(w, x)]
    scores = [(p, predict(w, x)) for x, p in dev]
    kl = sum(p * math.log(p/q) + (1-p) * math.log((1-p)/(1-q))
             for p, q in scores) / len(dev)
    hits = sum((p >= .5) == (q >= .5) for p, q in scores)
    return dict(loss=loss, lr=lr, examples=examples, seed=seed,
                dev_kl=round(kl, 9), agreement=hits / len(dev),
                weights=[round(a, 10) for a in w])
